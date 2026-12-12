def predict(experiment):
    # Provisional empirical model, calibrated for per-station sarn 0..30.
    N = experiment.get('stations', 1000000)
    if isinstance(N, dict):
        N = N.get('stations', 1000000)
    N = int(N)
    sarn = [0.0] * N
    for item in experiment.get('sarn', []):
        amount = float(item.get('amount', 0.0))
        if 'station' in item:
            s = int(item['station']) % N
            sarn[s] += amount
        elif 'from' in item and 'to' in item:
            a, b = int(item['from']), int(item['to'])
            for s in range(a, b):
                if 0 <= s < N:
                    sarn[s] += amount
    # Empirical mean transit times in beats for the occupied station.
    xs = [0.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0]
    ys = [1.0, 0.906483, 0.832490, 0.769809, 0.719429, 0.675812, 0.638399]
    def dt(q):
        q = min(30.0, max(0.0, q))
        for i in range(len(xs) - 1):
            if q <= xs[i + 1]:
                f = (q - xs[i]) / (xs[i + 1] - xs[i])
                return ys[i] + f * (ys[i + 1] - ys[i])
        return ys[-1]
    gates = set(int(g) for g in experiment.get('gates', []))
    duration = float(experiment.get('duration', 0.0))
    events = []
    for k, kiv in enumerate(experiment.get('kivs', [])):
        pos = int(kiv['station']) % N
        direction = int(kiv['direction'])
        t = 0.0
        while True:
            step = dt(sarn[pos])
            t += step
            gate = pos if direction == 1 else (pos - 1) % N
            if t > duration + 1e-12:
                break
            if gate in gates:
                events.append([t, k, gate, direction])
            pos = (pos + direction) % N
    events.sort(key=lambda row: (row[0], row[1], row[2]))
    result = {'gate_events': events}
    gauge_request = experiment.get('gauges', {}) or {}
    gauge_rows = []
    for t in gauge_request.get('times', []):
        for station in gauge_request.get('stations', []):
            s = int(station)
            gauge_rows.append([float(t), s, sarn[s] if 0 <= s < N else 0.0])
    if gauge_rows:
        result['gauge'] = gauge_rows
    return result
