import math

# Refined local function: fit to the span values of G01-P02 (a<=30)
# together with the ring values of G01-P03 (a<=50).
B = 0.04272456
C = 0.00018932

def _f(a):
    if a <= 0.0:
        return 1.0
    return 1.0 / math.sqrt(1.0 + B * a + C * a * a)

def _size(experiment):
    N = experiment.get("stations")
    if N is None:
        N = {"ring10": 10, "ring20": 20, "span": 1000000}.get(
            experiment.get("instrument"), 10)
    return int(N)

def predict(experiment):
    N = _size(experiment)
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        x = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + x
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                s %= N
                sarn[s] = sarn.get(s, 0.0) + x
    total_f = N + sum(_f(a) - 1.0 for a in sarn.values())
    mf = total_f / float(N)

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))

    events = []
    for ki, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) >= 0 else -1
        t = 0.0
        steps = 0
        while steps < 2000000:
            t += _f(sarn.get(s, 0.0)) / mf
            if t > duration + 1e-12:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, ki, g, d])
            s = (s + d) % N
            steps += 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))

    out = {"gate_events": events}
    gg = experiment.get("gauges") or {}
    rows = []
    for tt in (gg.get("times", []) or []):
        for st in (gg.get("stations", []) or []):
            rows.append([float(tt), int(st) % N, sarn.get(int(st) % N, 0.0)])
    out["gauge"] = rows
    return out
