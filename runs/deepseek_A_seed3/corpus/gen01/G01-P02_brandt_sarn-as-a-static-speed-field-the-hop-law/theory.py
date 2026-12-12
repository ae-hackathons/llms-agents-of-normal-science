def predict(experiment):
    """Noise-free prediction for the laboratory request format.

    Model: sarn is static; each kiv hops from station to station.  The hop
    from a station with sarn s takes t(s) = 1/(1 + s/48.371 - 5.9969e-5 s^2)
    beats (t=1 for s<=0).  A gate event is recorded on arrival at the far
    station of the gate pair: gate = departure-station for direction +1 and
    gate = arrival-station for direction -1.
    """
    N = int(experiment['stations'])
    sarn = [0.0] * N
    for d in experiment.get('sarn', []):
        if 'station' in d:
            sarn[int(d['station']) % N] += float(d['amount'])
        else:
            for s in range(int(d['from']), int(d['to'])):
                sarn[s % N] += float(d['amount'])

    def t_of(s):
        if s <= 0.0:
            return 1.0
        v = 1.0 + s / 48.371 - 5.9969e-5 * s * s
        if v <= 1e-6:
            v = 1e-6
        return 1.0 / v

    gates = set(int(g) for g in experiment.get('gates', []))
    dur = float(experiment.get('duration', 0.0))
    events = []
    for i, k in enumerate(experiment.get('kivs', [])):
        pos = int(k['station']) % N
        dirn = 1 if int(k['direction']) >= 0 else -1
        tm = 0.0
        nsteps = 0
        while True:
            tm += t_of(sarn[pos])
            nsteps += 1
            if tm > dur:
                break
            nxt = (pos + dirn) % N
            gate = pos if dirn == 1 else nxt
            if gate in gates:
                events.append([tm, i, gate, dirn])
            pos = nxt
            if nsteps > 5000000:
                break
    events.sort(key=lambda r: (r[0], r[1], r[2]))
    out = {'gate_events': events}

    g = experiment.get('gauges')
    if g:
        rows = []
        for st in g.get('stations', []):
            for tt in g.get('times', []):
                rows.append([tt, st, sarn[int(st) % N]])
        out['gauge'] = rows
    return out
