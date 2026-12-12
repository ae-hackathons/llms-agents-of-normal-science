import math

GAMMA = 0.0145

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

def _size(experiment):
    N = experiment.get('stations')
    if N is not None:
        return int(N)
    return {'span': 1000000, 'circuit': 200, 'cluster': 12}.get(experiment.get('instrument'), 12)

def predict(experiment):
    N = _size(experiment)
    sarn = _sarn_map(experiment.get('sarn', []), N)
    dur = float(experiment.get('duration', 0.0))
    events = []
    for k, kiv in enumerate(experiment.get('kivs', []) or []):
        s = int(kiv['station']) % N
        dr = 1 if int(kiv['direction']) == 1 else -1
        t = 0.0
        steps = 0
        while True:
            nxt = (s + dr) % N
            d = 1.0 - GAMMA * max(0.0, sarn.get(s, 0.0) - sarn.get(nxt, 0.0))
            if d < 1e-6:
                d = 1e-6
            t += d
            if t > dur + 1e-12:
                break
            gate = s if dr == 1 else (s - 1) % N
            events.append([t, k, gate, dr])
            s = nxt
            steps += 1
            if steps > 2000000:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauges = experiment.get('gauges') or {}
    g = []
    for st in gauges.get('stations', []) or []:
        for tt in gauges.get('times', []) or []:
            g.append([float(tt), int(st) % N, sarn.get(int(st) % N, 0.0)])
    return {"gate_events": events, "gauge": g}
