import math

K = 0.030349
P = 0.693972

def tau(a):
    # beats to cross one station carrying local sarn amount a
    return (1.0 + K * a) ** (-P)

def predict(experiment):
    stations = experiment.get("stations", 1000000)
    amt = {}
    for d in experiment.get("sarn", []):
        if "from" in d:
            for s in range(int(d["from"]), int(d["to"])):
                amt[s] = amt.get(s, 0.0) + float(d["amount"])
        else:
            s = int(d["station"])
            amt[s] = amt.get(s, 0.0) + float(d["amount"])
    gates = set(int(g) for g in experiment.get("gates", []))
    T = float(experiment.get("duration", 0))
    events = []
    for kid, kv in enumerate(experiment.get("kivs", [])):
        s0 = int(kv["station"]); d = int(kv["direction"])
        if d == 1:
            t = 0.0
            for g in range(s0, stations):
                t += tau(amt.get(g, 0.0))
                if t > T: break
                if g in gates: events.append([round(t, 5), kid, g, 1])
        else:
            t = 0.0
            for g in range(s0 - 1, -1, -1):
                t += tau(amt.get(g + 1, 0.0))
                if t > T: break
                if g in gates: events.append([round(t, 5), kid, g, -1])
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
