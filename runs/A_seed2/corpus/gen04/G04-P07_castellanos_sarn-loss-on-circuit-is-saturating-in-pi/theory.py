import numpy as np
C_RATE=0.045; K_HALF=1.0; LAG=6
def predict(experiment, n_mc=200):
    N = int(experiment.get("stations", 200))
    dur = float(experiment["duration"])
    deposits = []
    for d in experiment.get("sarn", []):
        if "from" in d:
            for s in range(int(d["from"]), int(d["to"])):
                deposits.append((s % N, float(d["amount"])))
        else:
            deposits.append((int(d["station"]) % N, float(d["amount"])))
    kivs = [(int(k["station"]) % N, int(k["direction"])) for k in experiment.get("kivs", [])]
    gauges = experiment.get("gauges", {"stations": [], "times": []})
    gst = gauges.get("stations", []); gtm = gauges.get("times", [])
    gates = experiment.get("gates", [])
    rng = np.random.default_rng(12345)
    acc = np.zeros((len(gtm), len(gst)))
    gate_rows = []
    for r in range(n_mc):
        sarn = np.zeros(N); log = []
        for s, a in deposits:
            sarn[s] += a; log.append((0.0, s, a))
        cur = [s for s, d in kivs]; dirs = [d for s, d in kivs]
        nxt = [1.0] * len(kivs); pend = []; cross = []
        while kivs:
            i = int(np.argmin(nxt)); t = nxt[i]
            if t > dur: break
            pend.sort()
            while pend and pend[0][0] <= t:
                pt, st, amt = pend.pop(0); sarn[st] += amt; log.append((pt, st, amt))
            new = (cur[i] + dirs[i]) % N; cur[i] = new
            cross.append((t, i, new, dirs[i]))
            x = sarn[new]
            p = C_RATE * x / (x + K_HALF) if x >= 1 else 0.0
            if rng.random() < p:
                sarn[new] -= 1; log.append((t, new, -1.0))
                pend.append((t + LAG, (new + LAG * dirs[i]) % N, 1.0))
            nxt[i] = t + 1.0
        if r == 0:
            for (t, i, st, dr) in cross:
                g = (st - 1) % N if dr == 1 else st
                if g in gates:
                    gate_rows.append([round(t, 3), i, g, dr])
        for a_, tt in enumerate(gtm):
            for b_, s in enumerate(gst):
                acc[a_, b_] += sum(dv for tm, ss, dv in log if ss == s and tm <= tt)
    acc /= n_mc
    gauge_rows = [[float(tt), int(s), round(float(acc[a_, b_]), 3)]
                  for a_, tt in enumerate(gtm) for b_, s in enumerate(gst)]
    return {"gate_events": gate_rows, "gauge": gauge_rows}
