import numpy as np
C_LOC = 0.03016
P_LOC = 0.6975

def predict(experiment):
    N = int(experiment.get("stations", 2000))
    n = np.zeros(N)
    for s in experiment.get("sarn", []):
        if "from" in s:
            n[int(s["from"]):int(s["to"])] += float(s["amount"])
        else:
            n[int(s["station"])] += float(s["amount"])
    tl = (1.0 + C_LOC * n) ** (-P_LOC)
    ts = tl / tl.mean()
    T = float(experiment["duration"])
    gates = set(experiment.get("gates", []))
    ev = []
    for i, kv in enumerate(experiment.get("kivs", [])):
        s0, d = int(kv["station"]), int(kv["direction"])
        t = 0.0; pos = s0
        for _ in range(int(T) + 5):
            t += ts[pos]
            if t > T: break
            g = pos if d == 1 else pos - 1
            if d == 1 and pos == N - 1: break
            if 0 <= g < N and g in gates:
                ev.append([round(float(t), 5), i, g, d])
            pos = pos + d
            if pos < 0 or pos >= N: break
    ev.sort(key=lambda r: r[0])
    return {"gate_events": ev}
