"""Carried-quantum sarn transport with a CUMULATIVE-TIME carry.

Facts used: departure-only optics t_j=(N/<g>) g(s_j) with the corpus g(s) table;
one-quantum-per-passage hazard p(n)=P_INF*n/(n+1), dwell-independent; at most one
quantum carried per kiv, invisibly, then deposited.

Carry law (new): a picked-up quantum is carried until the *accumulated actual dwell*
of the stations traversed AFTER the pickup station reaches T_CARRY beats, and is then
deposited at that station:
    d = min{ k>=1 : sum_{j=1..k} dwell(s+j) >= T_CARRY }.
The pickup station's own dwell is NOT counted.  On an empty circuit (dwell~1) this is
the corpus's "+6 stations"; on a slowed (stretched) circuit it is +5 and on a fast
(high-sarn) path it is +8 or more.  Mean-field / expected-value implementation.
"""
import heapq
import numpy as np

_S = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40], float)
_G = np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668], float)

P_INF = 0.048
T_CARRY = 5.45

def _g(s):
    s = max(0.0, float(s))
    if s >= _S[-1]:
        return float(_G[-1])
    return float(np.interp(s, _S, _G))

def _size(experiment, stations):
    if stations is not None:
        return int(stations)
    N = experiment.get('stations')
    if N is not None:
        return int(N)
    return {'span': 1000000, 'circuit': 200, 'cluster': 12}.get(experiment.get('instrument'), 12)

def _sarn_map(sarn, N):
    d = {}
    for dep in sarn or []:
        amt = float(dep.get('amount', 0.0))
        if dep.get('station') is not None:
            s = int(dep['station']) % N
            d[s] = d.get(s, 0.0) + amt
        else:
            for s in range(int(dep['from']), int(dep['to'])):
                d[s % N] = d.get(s % N, 0.0) + amt
    return d

def predict(experiment, stations=None):
    N = _size(experiment, stations)
    sarn = {s: v for s, v in _sarn_map(experiment.get('sarn', []), N).items() if v != 0.0}
    g0 = _g(0.0)
    tot = [N * g0]
    for s, v in sarn.items():
        tot[0] += _g(v) - g0
    def set_sarn(s, val):
        old = sarn.get(s, 0.0)
        tot[0] += _g(val) - _g(old)
        if abs(val) < 1e-12:
            sarn.pop(s, None)
        else:
            sarn[s] = val
    def dwell(s):
        return (N / tot[0]) * _g(sarn.get(s, 0.0))

    dur = float(experiment.get('duration', 0.0))
    gates = experiment.get('gates')
    gset = set(int(g) % N for g in gates) if gates else None
    gq = experiment.get('gauges') or {}
    qstations = [int(s) % N for s in (gq.get('stations') or [])]
    qtimes = [float(t) for t in (gq.get('times') or [])]

    heap = []; seq = [0]
    def push(t, kind, payload):
        heapq.heappush(heap, (t, seq[0], kind, payload)); seq[0] += 1

    for k, kiv in enumerate(experiment.get('kivs', []) or []):
        s0 = int(kiv['station']) % N
        dr = 1 if int(kiv['direction']) == 1 else -1
        push(0.0, 'arrive', (k, s0, dr, None, 0.0))
    for st in qstations:
        for tt in qtimes:
            push(tt, 'gauge', (st, tt))

    gate_events = []; gauge_rows = {}; steps = 0
    while heap:
        t, _, kind, pay = heapq.heappop(heap)
        if kind == 'gauge':
            st, tt = pay
            if tt <= dur + 1e-12:
                gauge_rows[(tt, st)] = sarn.get(st, 0.0)
            continue
        if t > dur + 1e-12:
            continue
        k, s, dr, carried, cum = pay
        d = dwell(s)
        if carried is not None:
            cum += d
            if cum >= T_CARRY - 1e-9:
                set_sarn(s, sarn.get(s, 0.0) + carried)
                carried = None; cum = 0.0
        td = t + d
        if td > dur + 1e-12:
            continue
        gate = s if dr == 1 else (s - 1) % N
        if gset is None or gate in gset:
            gate_events.append([td, k, gate, dr])
        if carried is None:
            amt = sarn.get(s, 0.0)
            if amt > 0.0:
                c = P_INF * amt / (amt + 1.0) * min(1.0, amt)
                if c > 0.0:
                    set_sarn(s, amt - c); carried = c; cum = 0.0
        steps += 1
        if steps > 4000000:
            break
        push(td, 'arrive', (k, (s + dr) % N, dr, carried, cum))

    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    out_g = []
    for st in qstations:
        for tt in qtimes:
            out_g.append([tt, st, gauge_rows.get((tt, st), sarn.get(st, 0.0))])
    return {"gate_events": gate_events, "gauge": out_g}
