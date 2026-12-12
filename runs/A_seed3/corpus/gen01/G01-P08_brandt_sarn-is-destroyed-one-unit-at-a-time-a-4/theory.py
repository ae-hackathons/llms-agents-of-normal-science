import numpy as np, heapq
K, P, LOSS = 0.0355, 0.62, 0.045
def predict(experiment):
    N = int(experiment["stations"])
    a = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d: a[d["station"]] += d["amount"]
        else: a[d["from"]:d["to"]] += d["amount"]
    gates = set(experiment.get("gates", [])); dur = float(experiment["duration"])
    kivs = experiment.get("kivs", [])
    states = [dict(cur=k["station"], dr=k["direction"]) for k in kivs]
    h = [(0.0, i) for i in range(len(kivs))]; heapq.heapify(h)
    rows = []
    while h:
        t, i = heapq.heappop(h)
        s = states[i]; cur = s["cur"]; dr = s["dr"]
        tau = (1.0 + K*a)**(-P); dwell = tau/tau.mean()
        t_out = t + dwell[cur]
        if t_out > dur: continue
        g = cur if dr == 1 else (cur-1) % N
        if g in gates: rows.append([round(float(t_out), 6), i, g, dr])
        a[cur] = max(0.0, a[cur] - LOSS)
        s["cur"] = (cur+dr) % N
        heapq.heappush(h, (t_out, i))
    rows.sort(key=lambda r: r[0])
    return {"gate_events": rows}
