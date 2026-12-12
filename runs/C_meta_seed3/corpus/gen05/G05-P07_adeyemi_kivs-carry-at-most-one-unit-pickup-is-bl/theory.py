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
    # Post-passage pairs are +/-1 transfers conserving sum R over a carry
    # cycle (single-carry refractory of L-1 stations, drop-station re-pickup
    # included), so this expectation is unchanged.
    N = experiment.get("stations") or 2000
    dep = {}
    for e in experiment.get("sarn", []) or []:
        if "station" in e:
            dep[e["station"]] = dep.get(e["station"], 0.0) + e["amount"]
        else:
            for s in range(e["from"], e["to"]):
                dep[s] = dep.get(s, 0.0) + e["amount"]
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
