import numpy as np

# Empirical local transit-time function g(s)=t(s)/t(0), 0<=s<=40.
_COEF = [6.0e-8, -7.53e-6, 4.6464e-4, -2.07427e-2, 9.99822e-1]

def _g(s):
    s = max(0.0, float(s))
    v = np.polyval(_COEF, s)
    return float(v) if v > 1e-6 else 1e-6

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
    g0 = _g(0.0)
    total = float(N) * g0
    for s, amt in sarn.items():
        total += _g(amt) - g0
    c = (N * g0) / total if total != 0 else 1.0
    t_at = {s: c * _g(amt) for s, amt in sarn.items()}
    default = c * g0
    gates_req = experiment.get('gates')
    gates_set = set(int(g) % N for g in gates_req) if gates_req else None
    dur = float(experiment.get('duration', 0.0))
    events = []
    for k, kiv in enumerate(experiment.get('kivs', []) or []):
        s = int(kiv['station']) % N
        dr = 1 if int(kiv['direction']) == 1 else -1
        t = 0.0
        steps = 0
        while True:
            t += t_at.get(s, default)
            if t > dur + 1e-12:
                break
            gate = s if dr == 1 else (s - 1) % N
            if gates_set is None or gate in gates_set:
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
            grows.append([float(tt), int(st) % N, sarn.get(int(st) % N, 0.0)])
    return {"gate_events": events, "gauge": grows}
