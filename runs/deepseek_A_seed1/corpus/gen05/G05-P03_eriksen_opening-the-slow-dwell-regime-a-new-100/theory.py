import numpy as np, random
from collections import Counter

_S = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,
               13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,
               34,35,36,37,38,39,40], float)
_G = np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,
               0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,
               0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,
               0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,
               0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,
               0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,
               0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668], float)
P_INF = 0.048
T_CARRY = 5.504

def _gv(x):
    # G01-P06 table for 0<=s<=40; G05-P02 unclamped cubic-reciprocal for s>40
    x = np.asarray(x, float); xc = np.clip(x, 0.0, None)
    v = np.interp(np.clip(xc, 0.0, 40.0), _S, _G)
    den = 1.0 + 0.0209048*xc - 7.9024e-5*xc*xc + 4.2696e-7*xc**3
    return np.where(xc > 40.0, 1.0/den, v)

def _gs(x):
    return float(_gv(np.asarray(x, float)))

def _N(experiment, stations):
    if stations is not None:
        return int(stations)
    if experiment.get('stations') is not None:
        return int(experiment['stations'])
    return int({'span':1000000,'circuit':200,'cluster':12,
                'slow100':100,'deep100':100}.get(experiment.get('instrument'), 100))

def predict(experiment, stations=None, nrep=60):
    """Integer stochastic carried-quantum theory (progress-integral optics,
    departure pickup p(n)=0.048 n/(n+1), capacity one, release at departure+T_c)."""
    N = _N(experiment, stations)
    sarn0 = np.zeros(N)
    for dep in (experiment.get('sarn') or []):
        a = float(dep.get('amount', 0.0))
        if dep.get('station') is not None:
            sarn0[int(dep['station']) % N] += a
        else:
            for s in range(int(dep['from']), int(dep['to'])):
                sarn0[s % N] += a
    kv = experiment.get('kivs') or []
    bc = Counter((int(k['station']) % N, 1 if int(k['direction']) == 1 else -1) for k in kv)
    bundles = [(s, d, c) for (s, d), c in bc.items()]
    B = len(bundles)
    dur = float(experiment.get('duration', 0.0))
    gates_req = experiment.get('gates')
    gset = set(int(x) % N for x in gates_req) if gates_req else None
    gq = experiment.get('gauges') or {}
    qs = [int(s) % N for s in (gq.get('stations') or [])]
    qt = [float(t) for t in (gq.get('times') or [])]
    qlist = sorted([(t, s) for t in qt for s in qs])
    acc = {(t, s): 0.0 for s in qs for t in qt}
    first_gate = None
    for rep in range(nrep):
        rng = random.Random(1000003 + rep*7919)
        sarn = sarn0.astype(float).copy()
        sumg = float(np.sum(_gv(sarn)))
        st = [b[0] for b in bundles]; dr = [b[1] for b in bundles]; cnt = [b[2] for b in bundles]
        prog = [0.0]*B; rels = [dict() for _ in range(B)]
        qindex = 0; t = 0.0; steps = 0; gates = []
        def snap(upto):
            nonlocal qindex
            while qindex < len(qlist) and qlist[qindex][0] <= upto + 1e-9:
                tt, ss = qlist[qindex]; acc[(tt, ss)] += sarn[ss]; qindex += 1
        snap(0.0)
        while t < dur and steps < 200000 and B > 0:
            steps += 1
            rt = min([min(r.keys()) for r in rels if r], default=1e18)
            tdeps = [t + (1.0-prog[b])/(sumg/(N*_gs(sarn[st[b]]))) for b in range(B)]
            nxt = min(min(tdeps), rt)
            if nxt > dur + 1e-12 or nxt > 1e17:
                snap(dur + 1); break
            snap(nxt - 1e-12)
            dt = nxt - t
            for b in range(B):
                prog[b] += (sumg/(N*_gs(sarn[st[b]])))*dt
            t = nxt
            for b in range(B):
                if t in rels[b]:
                    sarn[st[b]] += rels[b].pop(t)
            sumg = float(np.sum(_gv(sarn)))
            for b in range(B):
                if prog[b] >= 1.0 - 1e-9:
                    s = st[b]; d = dr[b]
                    gate = s if d == 1 else (s-1) % N
                    if gset is None or gate in gset:
                        for _ in range(cnt[b]):
                            gates.append([float(t), 0, int(gate), int(d)])
                    n = int(round(sarn[s]))
                    carrying = sum(rels[b].values()); free = cnt[b] - carrying
                    if n > 0 and free > 0:
                        p = P_INF*n/(n+1.0)
                        k = sum(1 for _ in range(free) if rng.random() < p)
                        k = min(k, n)
                        if k > 0:
                            sarn[s] -= k
                            rt2 = t + T_CARRY
                            rels[b][rt2] = rels[b].get(rt2, 0) + k
                    st[b] = (s+d) % N; prog[b] = 0.0
            sumg = float(np.sum(_gv(sarn)))
        snap(1e18)
        if first_gate is None:
            first_gate = gates
    for k in acc:
        acc[k] /= max(1, nrep)
    gate_events = first_gate or []
    gate_events.sort(key=lambda e: (e[0], e[2], e[3]))
    gauge = [[tt, ss, acc[(tt, ss)]] for ss in qs for tt in qt]
    return {"gate_events": gate_events, "gauge": gauge}
