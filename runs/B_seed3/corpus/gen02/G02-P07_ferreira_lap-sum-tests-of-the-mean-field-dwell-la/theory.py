import numpy as np
def predict(experiment):
    N = int(experiment["stations"])
    c, p = 0.03016, 0.6975
    n = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d:
            n[d["station"]] += d["amount"]
        else:
            n[d["from"]:d["to"]] += d["amount"]
    tl = (1 + c*n)**(-p)
    tau = tl / tl.mean()
    gates = set(experiment.get("gates", []))
    T = float(experiment["duration"])
    rows = []
    for k, kv in enumerate(experiment.get("kivs", [])):
        s = kv["station"] % N; dr = kv["direction"]; t = 0.0
        while t < T:
            t_leave = t + tau[s]
            if dr == 1:
                g = s; s_next = (s + 1) % N
            else:
                g = (s - 1) % N; s_next = (s - 1) % N
            if t_leave > T: break
            if g in gates:
                rows.append([round(float(t_leave), 6), k, int(g), dr])
            t = t_leave; s = s_next
    rows.sort(key=lambda r: r[0])
    return {"gate_events": rows}
