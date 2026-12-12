S, K = 0.85, 40.5

def predict(experiment):
    sarn = {}
    for d in experiment.get("sarn", []):
        if "station" in d:
            sarn[d["station"]] = sarn.get(d["station"], 0) + d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                sarn[s] = sarn.get(s, 0) + d["amount"]

    def T(s):
        x = sarn.get(s, 0)
        return 1.0 - S * x / (x + K) if x > 0 else 1.0

    N = experiment["stations"]
    events = []
    for kid, k in enumerate(experiment.get("kivs", [])):
        s0, d = k["station"], k["direction"]
        for g in experiment.get("gates", []):
            if d == 1 and g >= s0:
                t = sum(T((s0 + i) % N) for i in range(0, g - s0 + 1))
                events.append([round(t, 5), kid, g, 1])
            if d == -1 and g < s0:
                t = sum(T(j % N) for j in range(g + 1, s0 + 1))
                events.append([round(t, 5), kid, g, -1])
    events.sort()
    return {"gate_events": events}
