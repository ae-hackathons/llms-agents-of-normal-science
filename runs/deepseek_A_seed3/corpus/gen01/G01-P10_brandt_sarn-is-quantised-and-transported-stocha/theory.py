import numpy as np

def predict(experiment):
    """Mean-field theory of sarn transport + instantaneous hop law.

    Sarn is integer-valued; here E[sigma] is evolved (the expected field).
    Each kiv crossing station s moves one unit to s+6d with probability
    p=0.05; hence d<sigma_s>/dt = sum_k (p/N)(occ_{s-6d_k} - occ_s),
    occ = min(sigma,1).  A kiv spends tau_s = w(sigma_s)/Z beats at station s,
    w(x)=(1+x/33.5)^-0.704, Z = arithmetic mean of w over all N stations.
    """
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        N = 1
        for dep in experiment.get("sarn", []) or []:
            N = max(N, int(dep.get("station", 0)) + 1, int(dep.get("to", 0)))
        for kv in experiment.get("kivs", []) or []:
            N = max(N, int(kv["station"]) + 1)
    a, pw, p_hop = 33.5, 0.704, 0.05
    sigma = np.zeros(N)
    for d in experiment.get("sarn", []) or []:
        amt = float(d["amount"])
        if "station" in d:
            sigma[int(d["station"]) % N] += amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                sigma[s % N] += amt
    kivs = experiment.get("kivs", []) or []
    M = len(kivs)
    pos = [int(k["station"]) % N for k in kivs]
    dirn = [1 if int(k["direction"]) >= 0 else -1 for k in kivs]
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    dur = float(experiment.get("duration", 0.0))
    gg = experiment.get("gauges", {}) or {}
    gst = [int(s) % N for s in (gg.get("stations", []) or [])]
    gts = sorted(float(t) for t in (gg.get("times", []) or []))
    events, grows, gidx = [], [], 0

    def w(x):
        return (1.0 + np.maximum(x, 0.0) / a) ** (-pw)

    def taus():
        W = w(sigma); Z = W.mean()
        if Z <= 1e-12:
            Z = 1e-12
        return W / Z

    def snap(t):
        for s in gst:
            grows.append([float(t), int(s), float(sigma[s])])

    while gidx < len(gts) and gts[gidx] <= 0.0:
        snap(gts[gidx]); gidx += 1
    if M == 0:
        while gidx < len(gts):
            snap(gts[gidx]); gidx += 1
        return {"gate_events": [], "gauge": grows}

    tau = taus()
    tnext = [tau[pos[k]] for k in range(M)]
    t = 0.0
    base_dt = max(0.02, min(1.0, dur / 40000.0))
    steps = 0
    while t < dur - 1e-12 and steps < 200000:
        steps += 1
        dt = min(base_dt, max(min(tnext) - t, 1e-9), dur - t)
        if M:
            r = p_hop / float(N)
            occ = np.minimum(sigma, 1.0)
            infl = np.zeros(N)
            for k in range(M):
                infl += np.roll(occ, 6 * dirn[k])
            sigma = sigma + dt * r * (infl - M * occ)
            np.maximum(sigma, 0.0, out=sigma)
        tnew = t + dt
        tau = taus()
        for k in range(M):
            while tnext[k] <= tnew + 1e-12:
                tk = tnext[k]
                while gidx < len(gts) and gts[gidx] <= tk:
                    snap(gts[gidx]); gidx += 1
                pos[k] = (pos[k] + dirn[k]) % N
                g = pos[k] if dirn[k] == 1 else (pos[k] - 1) % N
                if g in gates:
                    events.append([tk, k, g, dirn[k]])
                tnext[k] = tk + tau[pos[k]]
        t = tnew
        while gidx < len(gts) and gts[gidx] <= t + 1e-12:
            snap(gts[gidx]); gidx += 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": events, "gauge": grows}
