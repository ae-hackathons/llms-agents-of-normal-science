import numpy as np, heapq

A_PAR = 33.5
P_PAR = 0.704
DELTA = 0.0495
CARRY = 5.5

def _w(s):
    return 1.0 if s <= 0 else (1.0 + s / A_PAR) ** (-P_PAR)

def predict(experiment):
    """Mean-field event-driven theory for an arbitrary set of kivs.

    Hop time out of station s is tau_s = w(sigma_s)/Z with
    Z = N^{-1} sum_j w(sigma_j), w(sigma) = (1+sigma/33.5)^(-0.704).
    A kiv not already carrying picks up one quantum with probability
    delta*sigma/(sigma+1) on crossing a departure gate (delta=0.0495),
    carries it 5.5 beats, and deposits it at the station it is then
    traversing.  At most one quantum per kiv, enforced through Q_g (the
    expected number of carrying kivs in group g).  Kivs are superposed:
    each distinct (station, direction) group is integrated independently
    against the shared field.
    """
    N = int(experiment.get("stations") or 24)
    sig = np.zeros(N)
    for d in (experiment.get("sarn", []) or []):
        amt = float(d["amount"])
        if "station" in d:
            sig[int(d["station"]) % N] += amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                sig[s % N] += amt
    kivs = experiment.get("kivs", []) or []
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))
    gg = experiment.get("gauges", {}) or {}
    gst = list(gg.get("stations", []) or [])
    gtm = sorted(set(float(x) for x in (gg.get("times", []) or [])))

    groups = []; gmap = {}
    for i, k in enumerate(kivs):
        key = (int(k["station"]) % N, 1 if int(k["direction"]) >= 0 else -1)
        if key not in gmap:
            gmap[key] = len(groups)
            groups.append({"p0": key[0], "d": key[1], "K": 0, "idx": []})
        groups[gmap[key]]["K"] += 1
        groups[gmap[key]]["idx"].append(i)
    G = len(groups)

    def tauf(s):
        Z = sum(_w(x) for x in sig) / N
        return _w(sig[s % N]) / Z if Z > 0 else 1.0

    pos = [g["p0"] for g in groups]
    Q = [0.0] * G
    ge = []; gauge_rows = []; heap = []; seq = 0
    PRI = {"deposit": 0, "gauge": 1, "gate": 2}

    def push(t, typ, a):
        nonlocal seq
        heapq.heappush(heap, (t, PRI[typ], seq, typ, a)); seq += 1

    for gi in range(G):
        push(tauf(pos[gi]), "gate", gi)
    for t in gtm:
        push(t, "gauge", None)

    while heap:
        t, pr, sq, typ, a = heapq.heappop(heap)
        if typ == "deposit":
            gi, amt = a
            sig[pos[gi] % N] += amt
            Q[gi] -= amt
        elif typ == "gauge":
            if t <= duration + 1e-9:
                for s in gst:
                    gauge_rows.append([t, int(s), float(sig[int(s) % N])])
        else:
            gi = a
            if t > duration + 1e-9:
                continue
            tau = tauf(pos[gi])
            g = pos[gi] if groups[gi]["d"] == 1 else (pos[gi] - 1) % N
            if g in gates:
                for idx in groups[gi]["idx"]:
                    ge.append([t, idx, g, groups[gi]["d"]])
            Kg = groups[gi]["K"]
            q = (Kg - Q[gi]) * DELTA * sig[pos[gi]] / (sig[pos[gi]] + 1.0)
            q = min(q, sig[pos[gi]], Kg - Q[gi])
            if q > 1e-15:
                sig[pos[gi]] -= q
                Q[gi] += q
                push(t + CARRY, "deposit", (gi, q))
            pos[gi] = (pos[gi] + groups[gi]["d"]) % N
            push(t + tau, "gate", gi)

    ge.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": ge}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
