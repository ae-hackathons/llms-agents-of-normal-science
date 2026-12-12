def predict(experiment):
    n = int(experiment.get('stations', 0))
    sarn = [0.0] * n
    for d in experiment.get('sarn', []):
        if 'station' in d:
            sarn[int(d['station']) % n] += float(d['amount'])
        else:
            for i in range(int(d['from']), int(d['to'])):
                sarn[i % n] += float(d['amount'])
    selected = set(int(g) for g in experiment.get('gates', []))
    duration = float(experiment.get('duration', 0))
    events = []
    for ki, release in enumerate(experiment.get('kivs', [])):
        pos = int(release['station']) % n
        direction = int(release['direction'])
        t = 0.0
        for _ in range(int(duration * 3) + 10):
            dt = 1.0 / (1.0 + 0.019 * sarn[pos])
            t += dt
            if t > duration:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in selected:
                events.append([t, ki, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: row[0])
    gauges = experiment.get('gauges', {}) or {}
    gauge_rows = []
    for time in gauges.get('times', []):
        for station in gauges.get('stations', []):
            gauge_rows.append([float(time), int(station), sarn[int(station) % n]])
    return {'gate_events': events, 'gauge': gauge_rows}
