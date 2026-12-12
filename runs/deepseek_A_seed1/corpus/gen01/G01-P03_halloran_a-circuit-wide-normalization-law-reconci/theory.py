def _size(experiment):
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

def _g(s):
    # g(s) = 1/v(s), empirical local speed law
    v = 1.0 + 0.020538*s - 5.270e-5*s*s
    if v < 1e-6:
        v = 1e-6
    return 1.0/v

def predict(experiment, stations=None):
    N = int(stations) if stations is not None else _size(experiment)
    sarn = _sarn_map(experiment.get('sarn', []), N)
    # circuit-wide normalization so that the closed-circuit period is exactly N
    total = float(N)
    for s, amt in sarn.items():
        total += _g(amt) - 1.0
    c = N / total
    t_of = {s: c * _g(amt) for s, amt in sarn.items()}
    default = c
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
            t += t_of.get(s, default)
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
    g_rows = []
    for st in gauges.get('stations', []) or []:
        for tt in gauges.get('times', []) or []:
            g_rows.append([float(tt), int(st) % N, sarn.get(int(st) % N, 0.0)])
    return {"gate_events": events, "gauge": g_rows}
