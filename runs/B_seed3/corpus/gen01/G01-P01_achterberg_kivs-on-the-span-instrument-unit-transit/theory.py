def predict(experiment):
    import math
    K, P = 0.034, 0.635
    sarn = {}
    for d in experiment.get("sarn", []):
        if "station" in d:
            sarn[d["station"]] = sarn.get(d["station"], 0) + d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                sarn[s] = sarn.get(s, 0) + d["amount"]
    def tau(s):
        return (1 + K * sarn.get(s, 0)) ** (-P)
    events = []
    gates = set(experiment.get("gates", []))
    for i, kv in enumerate(experiment.get("kivs", [])):
        s0, d = kv["station"], kv["direction"]
        if d == 1:
            t = 0.0
            for g in range(s0, s0 + 400):
                t += tau(g)
                if g in gates and t <= experiment["duration"]:
                    events.append([t, i, g, 1])
        else:
            t = 0.0
            for g in range(s0 - 1, s0 - 400, -1):
                t += tau(g + 1)
                if g in gates and t <= experiment["duration"]:
                    events.append([t, i, g, -1])
    events.sort()
    return {"gate_events": events}
