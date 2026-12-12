import math

def f(a):
    """Noise-free dwell time at a station carrying sarn amount a."""
    if a <= 0:
        return 1.0
    return (1.0 + 0.03 * a) ** (-0.70)


def predict(experiment):
    """Predict noise-free gate events and gauge readings.

    Accepts a laboratory request dict plus a 'stations' field giving the
    instrument size (number of stations N).  Stations wrap modulo N.
    """
    N = int(experiment.get('stations', 1000000))

    # build the static sarn background
    sarn = {}
    for dep in experiment.get('sarn', []):
        amt = dep['amount']
        if 'station' in dep:
            stations = [dep['station']]
        else:
            stations = list(range(dep['from'], dep['to']))
        for s in stations:
            sarn[s % N] = sarn.get(s % N, 0.0) + amt

    gateset = set(experiment.get('gates', []))
    duration = float(experiment.get('duration', 0.0))

    events = []
    for ki, kiv in enumerate(experiment.get('kivs', [])):
        s0 = int(kiv['station'])
        d = 1 if kiv['direction'] == 1 else -1
        t = 0.0
        s = s0
        while t <= duration:
            t += f(sarn.get(s % N, 0.0))
            g = s if d == 1 else s - 1
            if g in gateset and t <= duration:
                events.append([t, ki, g, d])
            s += d
            if t > duration:
                break

    events.sort(key=lambda e: (e[0], e[1], e[2]))

    gauge = []
    gt = experiment.get('gauges', {}) or {}
    for tt in gt.get('times', []):
        for st in gt.get('stations', []):
            gauge.append([tt, st, sarn.get(st % N, 0.0)])

    return {"gate_events": events, "gauge": gauge}
