K = 0.030132
P = 0.69857

def _p(a):
    return 0.056 * a / (a + 5.0) if a > 0 else 0.0

def predict(experiment):
    n = int(experiment['stations'])
    a = [0.0] * n
    for dep in experiment.get('sarn', []) or []:
        if 'station' in dep:
            a[int(dep['station']) % n] += float(dep['amount'])
        else:
            lo, hi = int(dep['from']), int(dep['to'])
            for s in range(lo, hi):
                a[s % n] += float(dep['amount'])
    phi = [(1.0 + K * x) ** (-P) for x in a]
    mean = sum(phi) / n
    gates = set(int(g) for g in (experiment.get('gates', []) or []))
    duration = float(experiment.get('duration', 0) or 0)
    kivs = experiment.get('kivs', []) or []
    # co-located pack size: kivs sharing start station and direction
    groups = {}
    for kiv in kivs:
        key = (int(kiv['station']) % n, int(kiv['direction']))
        groups[key] = groups.get(key, 0) + 1
    events = []
    for ki, kiv in enumerate(kivs):
        s = int(kiv['station']) % n
        d = int(kiv['direction'])
        m_other = groups[(s, d)] - 1
        t = 0.0
        while True:
            a_eff = a[s] + 0.45 * m_other * _p(a[s]) if m_other > 0 else a[s]
            phi_eff = (1.0 + K * a_eff) ** (-P)
            t += phi_eff / mean
            if t > duration:
                break
            gate = s if d == 1 else (s - 1) % n
            if gate in gates:
                events.append([t, ki, gate, d])
            s = (s + d) % n
    events.sort(key=lambda e: (e[0], e[1]))
    return {'gate_events': events}
