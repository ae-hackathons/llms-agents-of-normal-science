def predict(experiment):
    n = int(experiment['stations'])
    cells = {}
    for item in experiment.get('sarn', []):
        amount = float(item['amount'])
        if 'station' in item:
            s = int(item['station']) % n
            cells[s] = cells.get(s, 0.0) + amount
        else:
            a, b = int(item['from']), int(item['to'])
            for s in range(a, b):
                s %= n
                cells[s] = cells.get(s, 0.0) + amount
    allowed = set(int(g) % n for g in experiment.get('gates', []))
    duration = float(experiment.get('duration', 0.0))
    events = []
    for kidx, kiv in enumerate(experiment.get('kivs', [])):
        pos = int(kiv['station']) % n
        direction = int(kiv['direction'])
        t = 0.0
        for _ in range(1000000):
            sarn_here = cells.get(pos, 0.0)
            base = max(1e-12, 1.0 + 0.03 * sarn_here)
            t += base ** (-0.7)
            if t > duration + 1e-12:
                break
            gate = pos if direction == 1 else (pos - 1) % n
            if gate in allowed:
                events.append([round(t, 9), kidx, gate, direction])
            pos = (pos + direction) % n
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    result = {'gate_events': events}
    gauge_request = experiment.get('gauges', {})
    if isinstance(gauge_request, dict):
        readings = []
        for time in gauge_request.get('times', []):
            for station in gauge_request.get('stations', []):
                s = int(station) % n
                readings.append([float(time), int(station), cells.get(s, 0.0)])
        if readings:
            result['gauge'] = readings
    return result
