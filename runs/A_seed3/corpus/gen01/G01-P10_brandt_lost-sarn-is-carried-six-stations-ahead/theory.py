import numpy as np, heapq
K, P, PLOSS, DIST = 0.0355, 0.62, 0.046, 6
def predict(experiment):
    N = int(experiment["stations"])
    a = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d: a[d["station"]] += d["amount"]
        else: a[d["from"]:d["to"]] += d["amount"]
    gates = set(experiment.get("gates", [])); dur = float(experiment["duration"])
    kivs = experiment.get("kivs", [])
    g_spec = experiment.get("gauges", None)
    if g_spec:
        gst = list(g_spec["stations"]); gtimes = sorted(float(t) for t in g_spec["times"])
    else:
        gst, gtimes = [], []
    cur = [k["station"] for k in kivs]; dr = [k["direction"] for k in kivs]
    h = [(0.0, i) for i in range(len(kivs))]; heapq.heapify(h)
    rows = []
    gauge_rows = []
    def snapshot(T):
        for s in gst: gauge_rows.append([T, s, float(a[s])])
    gi = 0
    while h or gi < len(gtimes):
        t_next = h[0][0] if h else float("inf")
        if gi < len(gtimes) and gtimes[gi] <= t_next and gtimes[gi] <= dur:
            snapshot(gtimes[gi]); gi += 1; continue
        if not h: break
        t, i = heapq.heappop(h)
        if t > dur: break
        c = cur[i]; dd = dr[i]
        tau = (1.0 + K*a)**(-P); dwell = tau/tau.mean()
        t_out = t + dwell[c]
        g = c if dd == 1 else (c-1) % N
        if t_out <= dur and g in gates: rows.append([round(float(t_out), 6), i, g, dd])
        # expected transport: with prob PLOSS one unit moves from c to c+DIST*dd
        if a[c] > 0:
            m = PLOSS*min(1.0, a[c])
            a[c] -= m; a[(c + DIST*dd) % N] += m
        cur[i] = (c + dd) % N
        if t_out <= dur: heapq.heappush(h, (t_out, i))
    rows.sort(key=lambda r: r[0])
    out = {"gate_events": rows}
    if g_spec: out["gauge"] = gauge_rows
    return out
