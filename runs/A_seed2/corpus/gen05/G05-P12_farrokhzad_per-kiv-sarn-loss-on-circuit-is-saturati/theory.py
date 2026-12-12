import numpy as np

C_RATE = 0.05   # per-kiv loss p(s) = C_RATE*s/(s+K_RATE)
K_RATE = 1.0
HOP = 6         # lost unit lands HOP stations downstream (direction of travel)
M = 400         # Monte Carlo samples used to form noise-free expectations

def _f(a):
    return 0.861*a/(a+41.2)

def predict(experiment):
    rng = np.random.default_rng(12345)
    N = int(experiment.get("stations", 200))
    dur = float(experiment["duration"])
    gates = set(int(g) for g in experiment.get("gates", []))
    base = {}
    for d in experiment.get("sarn", []):
        if "from" in d:
            for s in range(int(d["from"]), int(d["to"])):
                base[s % N] = base.get(s % N, 0.0) + float(d["amount"])
        else:
            base[int(d["station"]) % N] = base.get(int(d["station"]) % N, 0.0) + float(d["amount"])
    ev = {}
    def pile(x, t):
        p = np.full(M, base.get(x, 0.0))
        for te, de in ev.get(x, []):
            p = p + de*(te <= t)
        return p
    gate_rows = []
    gauge_rows = []
    kivs = experiment.get("kivs", [])
    for k, kv in enumerate(kivs):
        x = int(kv["station"]) % N
        dr = int(kv["direction"])
        T = np.zeros(M)
        cur = x
        while True:
            if T.min() > dur:
                break
            s = np.rint(pile(cur, T)).clip(0, None)
            p = C_RATE*s/(s+K_RATE)
            p = np.where(s > 0, p, 0.0)
            lost = rng.random(M) < p
            tau = 1.0 - _f(s)
            exit_t = T + tau
            gidx = cur if dr == 1 else (cur-1) % N
            if gidx in gates and exit_t.mean() <= dur:
                gate_rows.append([float(exit_t.mean()), k, gidx, dr])
            if lost.any():
                delta = np.where(lost, -1.0, 0.0)
                ev.setdefault(cur, []).append((T.copy(), delta))
                dest = (cur + HOP*dr) % N
                ev.setdefault(dest, []).append(((T + HOP).copy(), np.where(lost, 1.0, 0.0)))
            T = exit_t
            cur = (cur + dr) % N
            if T.mean() > dur:
                break
    out = {"gate_events": sorted(gate_rows, key=lambda r: r[0])}
    if "gauges" in experiment and experiment["gauges"]:
        for st in experiment["gauges"].get("stations", []):
            for t in experiment["gauges"].get("times", []):
                gauge_rows.append([float(t), int(st), float(pile(int(st) % N, float(t)).mean())])
        out["gauge"] = gauge_rows
    return out
