def predict(experiment):
    n = experiment.get('stations', 1000000)
    if isinstance(n, dict):
        n = n.get('stations', 1000000)
    n = int(n)
    cells = {}
    for item in experiment.get('sarn', []):
        amount = float(item.get('amount', 0.0))
        if 'station' in item:
            s = int(item['station']) % n
            cells[s] = cells.get(s, 0.0) + amount
        elif 'from' in item and 'to' in item:
            for s in range(int(item['from']), int(item['to'])):
                s %= n
                cells[s] = cells.get(s, 0.0) + amount
    allowed = set(int(g) % n for g in experiment.get('gates', []))
    duration = float(experiment.get('duration', 0.0))
    events = []
    for k, kiv in enumerate(experiment.get('kivs', [])):
        pos = int(kiv['station']) % n
        direction = int(kiv['direction'])
        t = 0.0
        for _ in range(1000000):
            t += (1.0 + 0.03 * cells.get(pos, 0.0)) ** (-0.7)
            if t > duration + 1e-12:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in allowed:
                events.append([round(t, 9), k, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda x: (x[0], x[1], x[2]))
    result = {'gate_events': events}
    req = experiment.get('gauges', {}) or {}
    readings = []
    for time in req.get('times', []):
        for station in req.get('stations', []):
            s = int(station)
            readings.append([float(time), s, cells.get(s % n, 0.0)])
    if readings:
        result['gauge'] = readings
    return result
