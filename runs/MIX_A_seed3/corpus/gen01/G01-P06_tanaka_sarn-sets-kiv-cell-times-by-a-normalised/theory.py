import math
def predict(experiment):
    N = experiment["stations"]
    C, Q = 0.02833, 0.725
    s = [0.0]*N
    for d in experiment.get("sarn", []):
        if "station" in d:
            s[d["station"]] += d["amount"]
        else:
            for i in range(d["from"], d["to"]):
                s[i] += d["amount"]
    g = [(1+C*x)**(-Q) for x in s]
    gbar = sum(g)/N
    tau = [gi/gbar for gi in g]
    dur = experiment["duration"]
    gates = set(experiment.get("gates", []))
    events = []
    for k, kv in enumerate(experiment.get("kivs", [])):
        p = kv["station"]; d = kv["direction"]; t = 0.0
        while True:
            t += tau[p]
            if t > dur: break
            if d == 1:
                gate = p; p = (p+1) % N
            else:
                p = (p-1) % N; gate = p
            if gate in gates:
                events.append([round(t,5), k, gate, d])
    gauge = []
    for st in experiment.get("gauges", {}).get("stations", []):
        for tm in experiment.get("gauges", {}).get("times", []):
            gauge.append([tm, st, s[st]])
    return {"gate_events": events, "gauge": gauge}
