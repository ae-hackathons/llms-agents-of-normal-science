import numpy as np
K, P = 0.0355, 0.62
def tau(a):
    return (1.0 + K*np.asarray(a, float))**(-P)
def predict(experiment):
    N = int(experiment["stations"])
    a = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d:
            a[d["station"]] += d["amount"]
        else:
            a[d["from"]:d["to"]] += d["amount"]
    t_all = tau(a); mean = t_all.mean()
    dwell = t_all / mean
    gates = set(experiment.get("gates", []))
    dur = float(experiment["duration"])
    rows = []
    for k, kv in enumerate(experiment.get("kivs", [])):
        cur = kv["station"]; dr = kv["direction"]; t = 0.0
        while True:
            t += dwell[cur]
            if t > dur: break
            g = cur if dr == 1 else (cur - 1) % N
            if g in gates: rows.append([round(t, 6), k, g, dr])
            cur = (cur + dr) % N
    rows.sort(key=lambda r: r[0])
    return {"gate_events": rows}
