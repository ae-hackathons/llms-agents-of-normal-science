import numpy as np

# Measured local transit-time function g(s)=t(s)/t(0), 0<=s<=40 (G01-P06).
_S = np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40], float)
_G = np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668], float)

def _g(s):
    s = float(s)
    if s <= 0.0:
        return 1.0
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
            a = int(dep['from']); b = int(dep['to'])
            for s in range(a, b):
                d[s % N] = d.get(s % N, 0.0) + amt
    return d

def predict(experiment, stations=None):
    N = _size(experiment, stations)
    sarn = _sarn_map(experiment.get('sarn', []), N)
    # departure-only law with circuit-wide normalisation: sum_j t_j = N
    total = float(N)
    for s, amt in sarn.items():
        total += _g(amt) - 1.0
    c = float(N) / total if total else 1.0
    def dwell(s):
        return c * _g(sarn.get(s, 0.0))
    gates_req = experiment.get('gates')
    gset = set(int(g) % N for g in gates_req) if gates_req else None
    dur = float(experiment.get('duration', 0.0))
    events = []
    for k, kiv in enumerate(experiment.get('kivs', []) or []):
        s = int(kiv['station']) % N
        dr = 1 if int(kiv['direction']) == 1 else -1
        t = 0.0; steps = 0
        while True:
            t += dwell(s)
            if t > dur + 1e-12:
                break
            gate = s if dr == 1 else (s - 1) % N
            if gset is None or gate in gset:
                events.append([t, k, gate, dr])
            s = (s + dr) % N
            steps += 1
            if steps > 5000000:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauges = experiment.get('gauges') or {}
    grows = []
    for st in gauges.get('stations', []) or []:
        for tt in gauges.get('times', []) or []:
            grows.append([float(tt), int(st) % N, float(sarn.get(int(st) % N, 0.0))])
    return {"gate_events": events, "gauge": grows}
