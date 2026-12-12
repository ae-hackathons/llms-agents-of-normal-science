"""Carried-quantum sarn transport with DEPARTURE-EVALUATED pickup (G04-P04).

Optics: departure-only t_j = N g(s_j)/sum_k g(s_k), corpus g(s) table.
Pickup: when a kiv LEAVES a station, if it is not already carrying, it takes one
        quantum with probability p(n)=P_INF*n/(n+1), n = sarn at that departure.
        A station empty at arrival but occupied at departure is therefore
        eligible, so a kiv can re-pick the quantum it has just released.
Cargo:  capacity one.
Release: T_CARRY=5.504 beats after the departure at which the quantum was picked
        up, at the station the kiv occupies then (mid-dwell).
Sarn is integer and conserved.  predict() returns mean gauge occupations
(Monte-Carlo, 160 realizations) and the gate records of one realization.
"""
import heapq, random
import numpy as np

_S = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40], float)
_G = np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668], float)

P_INF = 0.048
T_CARRY = 5.504

def _g(s):
    return float(np.interp(max(0.0, min(40.0, float(s))), _S, _G))

def _size(experiment, stations):
    if stations is not None:
        return int(stations)
    if experiment.get('stations') is not None:
        return int(experiment['stations'])
    return {'span': 1000000, 'circuit': 200, 'cluster': 12, 'slow100': 100}.get(experiment.get('instrument'), 100)

def _sarn_map(experiment, N):
    d = {}
    for dep in experiment.get('sarn') or []:
        a = float(dep.get('amount', 0.0))
        if dep.get('station') is not None:
            s = int(dep['station']) % N; d[s] = d.get(s, 0.0) + a
        else:
            for s in range(int(dep['from']), int(dep['to'])):
                s %= N; d[s] = d.get(s, 0.0) + a
    return d

def predict(experiment, stations=None):
    N = _size(experiment, stations)
    base = _sarn_map(experiment, N)
    kivs = [(int(k['station']) % N, 1 if int(k['direction']) == 1 else -1)
            for k in experiment.get('kivs') or []]
    gates = experiment.get('gates')
    gset = set(int(x) % N for x in gates) if gates else None
    gq = experiment.get('gauges') or {}
    qs = [int(s) % N for s in (gq.get('stations') or [])]
    qt = [float(t) for t in (gq.get('times') or [])]
    dur = float(experiment.get('duration', 0.0))
    qlist = sorted([(tt, st) for st in qs for tt in qt])
    acc = {(tt, st): 0.0 for tt in qt for st in qs}
    R = 160
    gsamp = None
    for rep in range(R):
        rng = random.Random(1000003 * rep + 7)
        sarn = dict(base)
        tot = [N * _g(0.0) + sum(_g(v) - _g(0.0) for v in sarn.values())]
        def dwell(s):
            return N * _g(sarn.get(s, 0.0)) / tot[0]
        heap = []; seq = [0]
        def push(t, kind, pay):
            heapq.heappush(heap, (t, seq[0], kind, pay)); seq[0] += 1
        for k, (s, d) in enumerate(kivs):
            push(0.0, 'arrive', (k, s, d, False, None))
        for tt, st in qlist:
            push(tt, 'gauge', (st, tt))
        ge = []; gv = {}; steps = 0
        while heap:
            t, _, kind, py = heapq.heappop(heap)
            if kind == 'gauge':
                st, tt = py
                if tt <= dur + 1e-12:
                    gv[(tt, st)] = sarn.get(st, 0)
                continue
            if t > dur + 1e-12:
                continue
            if kind == 'deposit':
                s = py; old = sarn.get(s, 0)
                sarn[s] = old + 1; tot[0] += _g(old + 1) - _g(old)
                continue
            if kind == 'arrive':
                k, s, d, carried, rt = py
                dd = dwell(s); td = t + dd
                if carried and rt is not None and rt < td - 1e-12:
                    push(max(rt, t), 'deposit', s); carried = False; rt = None
                push(td, 'depart', (k, s, d, carried, rt))
                continue
            k, s, d, carried, rt = py
            gate = s if d == 1 else (s - 1) % N
            if gset is None or gate in gset:
                ge.append([t, k, gate, d])
            if not carried:
                n = sarn.get(s, 0)
                if n > 0 and rng.random() < P_INF * n / (n + 1.0):
                    sarn[s] = n - 1; tot[0] += _g(n - 1) - _g(n)
                    carried = True; rt = t + T_CARRY
            push(t, 'arrive', (k, (s + d) % N, d, carried, rt))
            steps += 1
            if steps > 800000:
                break
        for key in acc:
            acc[key] += gv.get(key, sarn.get(key[1], 0))
        if gsamp is None:
            gsamp = ge
    gate_events = sorted(gsamp, key=lambda e: (e[0], e[1], e[2]))
    gauge = [[tt, st, acc[(tt, st)] / R] for tt in qt for st in qs]
    return {"gate_events": gate_events, "gauge": gauge}
