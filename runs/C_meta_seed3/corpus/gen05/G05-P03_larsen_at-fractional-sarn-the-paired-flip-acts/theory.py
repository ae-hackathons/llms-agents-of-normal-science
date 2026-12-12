import math

def _tau0(s):
    return (1.0 + 0.03 * s) ** -0.7

def _bar_tau0(s):
    fl = math.floor(s)
    f = s - fl
    if f == 0:
        return _tau0(s)
    return (1 - f) * _tau0(fl) + f * _tau0(fl + 1)

def predict(experiment):
    # Repeat-averaged law: tau = bar_tau0(s_source) / mean_over_all_N(bar_tau0).
    # Paired post-passage flips move one unit of the rounded field R from
    # station i to i+L (conserving sum R), at integer and fractional s alike,
    # so the per-repeat mean is unchanged.
    N = experiment.get("stations") or 2000
    dep = {}
    for e in experiment.get("sarn", []) or []:
        if "station" in e:
            dep[e["station"]] = dep.get(e["station"], 0.0) + e["amount"]
        else:
            for s in range(e["from"], e["to"]):
                dep[s] = dep.get(str(s) if False else s, 0.0) + e["amount"]
    total = (N - len(dep)) * 1.0 + sum(_bar_tau0(v) for v in dep.values())
    mean = total / N
    gate_events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        x = kiv["station"]
        d = kiv["direction"]
        t = 0.0
        gates = set(experiment.get("gates", []) or [])
        for _ in range(100000):
            s = dep.get(x, 0.0)
            t += _bar_tau0(s) / mean
            if d == 1:
                g = x
                x = x + 1
            else:
                g = x - 1
                x = x - 1
            if g in gates:
                gate_events.append([t, k, g, d])
            if t > experiment.get("duration", 4000):
                break
    gate_events.sort(key=lambda r: (r[0], r[1]))
    return {"gate_events": gate_events}
