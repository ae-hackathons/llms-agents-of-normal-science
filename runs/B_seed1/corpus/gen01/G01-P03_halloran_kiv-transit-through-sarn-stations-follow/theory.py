B, P = 0.02978, 0.7045

def T(x):
    return (1.0 + B * x) ** (-P) if x > 0 else 1.0

def predict(experiment):
    sarn = {}
    for d in experiment.get("sarn", []):
        if "station" in d:
            sarn[d["station"]] = sarn.get(d["station"], 0) + d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                sarn[s] = sarn.get(s, 0) + d["amount"]
    events = []
    for kid, k in enumerate(experiment.get("kivs", [])):
        s0, dr = k["station"], k["direction"]
        for g in experiment.get("gates", []):
            if dr == 1 and g >= s0:
                t = sum(T(sarn.get(i, 0)) for i in range(s0, g + 1))
                events.append([round(t, 5), kid, g, 1])
            if dr == -1 and g < s0:
                t = sum(T(sarn.get(j, 0)) for j in range(g + 1, s0 + 1))
                events.append([round(t, 5), kid, g, -1])
    events.sort()
    return {"gate_events": events}
