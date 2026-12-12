import numpy as np

DELTA = 0.045
S0 = 1.0
A = 33.5
P = 0.704


def _w(x):
    if x <= 0:
        return 1.0
    return (1.0 + x / A) ** (-P)


def predict(experiment):
    N = int(experiment["stations"])
    sig = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep["amount"])
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sig[s % N] += amt
        else:
            sig[int(dep["station"]) % N] += amt

    kivs = []
    for i, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) >= 0 else -1
        kivs.append({"s": s, "d": d, "i": i, "next": None})

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    dur = float(experiment.get("duration", 0.0))
    gg = experiment.get("gauges", {}) or {}
    gst = [int(s) for s in (gg.get("stations", []) or [])]
    gtm = sorted(float(t) for t in (gg.get("times", []) or []))

    sig = np.array(sig, dtype=float)

    def tau(s):
        Z = sum(_w(x) for x in sig) / N
        if Z <= 0:
            Z = 1.0
        return _w(sig[s]) / Z

    for k in kivs:
        k["next"] = tau(k["s"])

    def flux(s):
        return DELTA * s / (s + S0)

    def advance(t0, t1):
        if t1 <= t0:
            return
        n = max(1, int(np.ceil((t1 - t0) / 0.5)))
        dt = (t1 - t0) / n
        np1 = sum(1 for k in kivs if k["d"] == 1)
        nm1 = sum(1 for k in kivs if k["d"] == -1)
        for _ in range(n):
            g = flux(sig)
            rate = np.zeros(N)
            if np1:
                rate += np1 * (np.roll(g, 6) - g) / N
            if nm1:
                rate += nm1 * (np.roll(g, -6) - g) / N
            sig[:] = np.maximum(sig + rate * dt, 0.0)

    events = []
    gout = []
    t = 0.0
    gi = 0
    while gi < len(gtm) and gtm[gi] <= 1e-9:
        for s in gst:
            gout.append([0.0, s, float(sig[s])])
        gi += 1

    while t < dur - 1e-12:
        tng = gtm[gi] if gi < len(gtm) else float("inf")
        tnk = min([k["next"] for k in kivs], default=float("inf"))
        tnext = min(tng, tnk, dur)
        if tnext <= t + 1e-12:
            tnext = min(t + 1e-9, dur)
        advance(t, tnext)
        t = tnext
        while gi < len(gtm) and gtm[gi] <= t + 1e-9:
            for s in gst:
                gout.append([float(gtm[gi]), s, float(sig[s])])
            gi += 1
        for k in kivs:
            while k["next"] <= t + 1e-9 and k["next"] <= dur + 1e-9:
                s = k["s"]
                d = k["d"]
                g = s if d == 1 else (s - 1) % N
                if g in gates:
                    events.append([k["next"], k["i"], g, d])
                k["s"] = (s + d) % N
                k["next"] = t + tau(k["s"])
                break

    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    if gst and gtm:
        out["gauge"] = gout
    return out
