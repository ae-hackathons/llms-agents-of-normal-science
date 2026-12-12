import math

C_COEF = 0.03006
P_EXP = 0.69919

def tau(A):
    # beats for a kiv to leave a station carrying sarn A
    return (1.0 + C_COEF * A) ** (-P_EXP)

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
