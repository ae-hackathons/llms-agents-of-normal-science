def _speed(s):
    return (1.0 + 0.030 * s) ** 0.70

def predict(experiment):
    n = int(experiment.get("stations", 2000))
    sarn = {}
    for d in experiment.get("sarn", []) or []:
        if "station" in d:
            sarn[d["station"]] = sarn.get(d["station"], 0.0) + float(d["amount"])
        else:
            for s in range(int(d["from"]), int(d["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(d["amount"])
    gates = set(experiment.get("gates", []) or [])
    dur = float(experiment.get("duration", 0))
    events = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kv["station"]); dirn = int(kv["direction"]); t = 0.0
        while 0 <= pos < n and t < dur:
            nxt = pos + dirn
            if nxt < 0 or nxt >= n:
                break
            t += 1.0 / _speed(sarn.get(nxt, 0.0))
            g = pos if dirn == 1 else nxt
            if g in gates and t <= dur:
                events.append([t, k, g, dirn])
            pos = nxt
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
