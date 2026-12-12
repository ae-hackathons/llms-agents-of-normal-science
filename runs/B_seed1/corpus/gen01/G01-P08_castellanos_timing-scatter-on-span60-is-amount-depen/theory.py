def predict(experiment):
    N = experiment.get("stations", 1000000)
    sarn = {}
    for d in experiment.get("sarn", []):
        if "station" in d:
            sarn[d["station"]] = sarn.get(d["station"], 0) + d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                sarn[s] = sarn.get(s, 0) + d["amount"]
    def tau(s):
        return (1 + 0.03 * sarn.get(s % N, 0.0)) ** (-0.7)
    gates = set(experiment.get("gates", []))
    events = []
    for k, kiv in enumerate(experiment.get("kivs", [])):
        s0, dr = kiv["station"], kiv["direction"]
        t = 0.0
        if dr == 1:
            j = s0
            for _ in range(3000):
                t += tau(j)
                g = j % N
                if g in gates:
                    events.append([round(t, 6), k, g, 1])
                j += 1
                if j - s0 > 3000:
                    break
        else:
            j = s0
            for _ in range(3000):
                t += tau(j)
                g = (j - 1) % N
                if g in gates:
                    events.append([round(t, 6), k, g, -1])
                j -= 1
                if s0 - j > 3000:
                    break
    events.sort()
    return {"gate_events": events}
