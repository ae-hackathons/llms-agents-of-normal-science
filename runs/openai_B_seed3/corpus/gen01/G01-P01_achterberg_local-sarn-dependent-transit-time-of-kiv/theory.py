def predict(experiment):
    n = int(experiment['stations'])
    duration = float(experiment.get('duration', 0))
    selected = set(int(g) % n for g in experiment.get('gates', []))
    sarn = [0.0] * n
    for d in experiment.get('sarn', []):
        if 'station' in d:
            sarn[int(d['station']) % n] += float(d['amount'])
        else:
            a, b, x = int(d['from']), int(d['to']), float(d['amount'])
            for j in range(a, b):
                sarn[j % n] += x
    events = []
    for ki, kiv in enumerate(experiment.get('kivs', [])):
        pos = int(kiv['station']) % n
        direction = int(kiv['direction'])
        t = 0.0
        while True:
            tau = 50.0 / (50.0 + sarn[pos])
            t += tau
            if t > duration + 1e-12:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in selected:
                events.append([t, ki, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    return {'gate_events': events}
