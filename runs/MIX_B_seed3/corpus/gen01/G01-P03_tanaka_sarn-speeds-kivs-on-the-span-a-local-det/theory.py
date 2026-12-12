import math

A_COEF = 0.020946
B_COEF = 0.003655

def tau(A):
    # beats to cross one station carrying sarn A
    return 1.0 / (1.0 + A_COEF * A / (1.0 + B_COEF * A))

def predict(experiment):
    stations = experiment.get("stations", 2000)
    sarn = [0.0] * stations
    for d in experiment.get("sarn", []):
        if "station" in d:
            sarn[d["station"]] += d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                sarn[s] += d["amount"]
    events = []
    for k, kiv in enumerate(experiment.get("kivs", [])):
        s0 = kiv["station"]; dr = kiv["direction"]
        for g in experiment.get("gates", []):
            if dr == 1:
                if g < s0:
                    continue
                t = sum(tau(sarn[s]) for s in range(s0, g + 1))
                events.append([t, k, g, 1])
            else:
                if g + 1 > s0:
                    continue
                t = sum(tau(sarn[s]) for s in range(g + 1, s0 + 1))
                events.append([t, k, g, -1])
    events.sort()
    return {"gate_events": events}
