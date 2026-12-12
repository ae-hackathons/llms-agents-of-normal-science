import numpy as np, heapq
K, P, DIST, C_RATE, K_SAT = 0.0355, 0.62, 6, 0.05, 1.0
def predict(experiment, n_mc=50, seed=1):
    N = int(experiment["stations"])
    a0 = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d: a0[d["station"]] += d["amount"]
        else: a0[d["from"]:d["to"]] += d["amount"]
    gates = set(experiment.get("gates", [])); dur = float(experiment["duration"])
    kivs = experiment.get("kivs", [])
    g_spec = experiment.get("gauges", None)
    gst = list(g_spec["stations"]) if g_spec else []
    gtimes = sorted(float(t) for t in g_spec["times"]) if g_spec else []
    rng = np.random.default_rng(seed)
    gauge_acc = np.zeros((len(gtimes), len(gst)))
    gate_rows = []
    for mc in range(n_mc):
        a = a0.copy()
        cur = [k["station"] for k in kivs]; dr = [k["direction"] for k in kivs]
        h = [(0.0, i) for i in range(len(kivs))]; heapq.heapify(h)
        rows = []; gi = 0
        def snap():
            nonlocal gi
            while gi < len(gtimes) and (not h or gtimes[gi] <= h[0][0]) and gtimes[gi] <= dur:
                for j, s in enumerate(gst): gauge_acc[gi, j] += a[s]
                gi += 1
        while h:
            snap()
            t, i = heapq.heappop(h)
            if t > dur: break
            c = cur[i]; dd = dr[i]
            tau = (1.0 + K*a)**(-P); dwell = tau/tau.mean()
            t_out = t + dwell[c]
            g = c if dd == 1 else (c-1) % N
            if t_out <= dur and g in gates: rows.append([round(float(t_out),6), i, g, dd])
            if a[c] >= 1 and rng.random() < C_RATE*a[c]/(a[c]+K_SAT):
                a[c] -= 1; a[(c+DIST*dd) % N] += 1
            cur[i] = (c+dd) % N
            if t_out <= dur: heapq.heappush(h, (t_out, i))
        while gi < len(gtimes):
            for j, s in enumerate(gst): gauge_acc[gi, j] += a[s]
            gi += 1
        if mc == 0: gate_rows = rows
    out = {"gate_events": gate_rows}
    if g_spec:
        out["gauge"] = [[gtimes[i], gst[j], float(gauge_acc[i, j]/n_mc)] for i in range(len(gtimes)) for j in range(len(gst))]
    return out
