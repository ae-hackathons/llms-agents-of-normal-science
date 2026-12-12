import math
def _phi(n):
    return (1.0 + 0.03021 * float(n)) ** (-0.6971)
def _ephi(x):
    if x <= 0:
        return 1.0
    lo = int(math.floor(x)); f = x - lo
    if f == 0:
        return _phi(lo)
    return (1.0 - f) * _phi(lo) + f * _phi(lo + 1)
def predict(experiment):
    exp = experiment or {}
    N = int(exp.get('stations') or 1000000)
    if N <= 0:
        N = 1000000
    sarn = {}
    for e in exp.get('sarn') or []:
        amt = float(e.get('amount', 0))
        if 'station' in e:
            s = int(e['station']) % N
            sarn[s] = sarn.get(s, 0.0) + amt
        elif 'from' in e:
            a = int(e['from']); b = int(e['to'])
            rng = range(a, b) if b > a else list(range(a, N)) + list(range(0, b))
            for s in rng:
                s = s % N
                sarn[s] = sarn.get(s, 0.0) + amt
    ephi = {s: _ephi(x) for s, x in sarn.items()}
    mean_phi = (sum(ephi.values()) + (N - len(ephi)) * 1.0) / float(N) if N else 1.0
    if mean_phi == 0:
        mean_phi = 1.0
    def tau(st):
        return ephi.get(st, 1.0) / mean_phi
    gates = set(int(g) % N for g in (exp.get('gates') or []))
    duration = float(exp.get('duration') or 0)
    events = []
    for ki, k in enumerate(exp.get('kivs') or []):
        cur = int(k['station']) % N; d = int(k['direction']); t = 0.0
        for _ in range(2000000):
            t += tau(cur)
            if t > duration + 1e-9:
                break
            gate = (cur if d == 1 else cur - 1) % N
            if gate in gates:
                events.append([t, ki, gate, d])
            cur = (cur + d) % N
    events.sort(key=lambda r: (r[0], r[1]))
    gauge = []
    g = exp.get('gauges') or {}
    for tm in g.get('times') or []:
        for st in g.get('stations') or []:
            gauge.append([float(tm), int(st), float(sarn.get(int(st) % N, 0.0))])
    return {'gate_events': events, 'gauge': gauge}
