import numpy as np, random

_S = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40], float)
_G = np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668], float)
P_INF = 0.0510
S0 = 1.00
T_CARRY = 5.504

def _g(x):
    x = float(x)
    if x <= 0: return 1.0
    if x >= 40:
        return 1.0/(1.0+0.0209048*x-7.9024e-5*x*x+4.2696e-7*x**3)
    return float(np.interp(x, _S, _G))

def _N(experiment, stations):
    if stations is not None: return int(stations)
    if experiment.get('stations') is not None: return int(experiment['stations'])
    return {'span':1000000,'circuit':200,'cluster':12,'slow100':100,'deep100':100}.get(experiment.get('instrument'),200)

def _one(experiment, N, rng, gates_set, qt, qs):
    sarn = np.zeros(N, float)
    for dep in experiment.get('sarn') or []:
        a = float(dep.get('amount', 0.0))
        if dep.get('station') is not None:
            sarn[int(dep['station']) % N] += a
        else:
            for st in range(int(dep['from']), int(dep['to'])):
                sarn[st % N] += a
    kivs = [(int(k['station']) % N, 1 if int(k['direction']) == 1 else -1)
            for k in experiment.get('kivs') or []]
    K = len(kivs)
    s = np.array([k[0] for k in kivs], int)
    dr = np.array([k[1] for k in kivs], int)
    Ssum = float(np.sum([_g(v) for v in sarn]))
    prog = np.zeros(K); carried = np.zeros(K); rt = np.full(K, np.inf)
    dur = float(experiment.get('duration', 0.0)); t = 0.0
    qlist = sorted([(tt, ss) for tt in qt for ss in qs]); qi = 0; ge = []; rd = {}
    while qi < len(qlist) and qlist[qi][0] <= 1e-12:
        rd[qlist[qi]] = sarn[qlist[qi][1]]; qi += 1
    for _ in range(400000):
        gg = np.array([_g(sarn[si]) for si in s])
        rates = Ssum/(N*gg)
        cand = float(np.min(t+(1.0-prog)/rates))
        if np.any(np.isfinite(rt)): cand = min(cand, float(np.min(rt)))
        if qi < len(qlist): cand = min(cand, qlist[qi][0])
        if cand > dur+1e-12:
            dt = dur-t
            if dt > 0: prog = prog+rates*dt; t = dur
            break
        dt = cand-t
        if dt > 0: prog = prog+rates*dt; t = cand
        while qi < len(qlist) and qlist[qi][0] <= t+1e-12:
            rd[qlist[qi]] = sarn[qlist[qi][1]]; qi += 1
        for i in np.nonzero(np.isfinite(rt) & (rt <= t+1e-12))[0]:
            si = s[i]; old = sarn[si]
            sarn[si] = old+carried[i]
            Ssum += _g(old+carried[i])-_g(old)
            carried[i] = 0.0; rt[i] = np.inf
        grp = list(np.nonzero(prog >= 1.0-1e-9)[0])
        rng.shuffle(grp)
        for i in grp:
            si = s[i]; d = dr[i]
            gate = si if d == 1 else (si-1) % N
            if gates_set is None or gate in gates_set:
                ge.append([float(t), int(i), int(gate), int(d)])
            if not carried[i]:
                n = sarn[si]
                if n > 1e-12 and rng.random() < P_INF*n/(n+S0):
                    sarn[si] = n-1
                    Ssum += _g(n-1)-_g(n)
                    carried[i] = 1.0; rt[i] = t+T_CARRY
            s[i] = (si+d) % N; prog[i] = 0.0
    while qi < len(qlist):
        rd[qlist[qi]] = sarn[qlist[qi][1]]; qi += 1
    return rd, ge

def predict(experiment, stations=None, R=20):
    N = _N(experiment, stations)
    gates = experiment.get('gates')
    gates_set = set(int(x) % N for x in gates) if gates else None
    gq = experiment.get('gauges') or {}
    qs = [int(x) % N for x in (gq.get('stations') or [])]
    qt = [float(x) for x in (gq.get('times') or [])]
    acc = {(tt, ss): 0.0 for tt in qt for ss in qs}; first = None
    for rep in range(R):
        rng = random.Random(100003+rep*7919)
        rd, ge = _one(experiment, N, rng, gates_set, qt, qs)
        if first is None: first = ge
        for key in acc: acc[key] += rd.get(key, 0.0)
    gauge = [[float(tt), int(ss), float(acc[(tt, ss)]/R)] for ss in qs for tt in qt]
    return {"gate_events": first or [], "gauge": gauge}
