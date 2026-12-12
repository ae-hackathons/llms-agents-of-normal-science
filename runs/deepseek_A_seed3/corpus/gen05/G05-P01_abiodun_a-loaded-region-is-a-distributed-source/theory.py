import numpy as np, heapq

A_PAR = 33.5
P_PAR = 0.704
DELTA = 0.0495
CARRY = 5.5


def _w(s):
    return 1.0 if s <= 0 else (1.0 + s / A_PAR) ** (-P_PAR)


def predict(experiment):
    """Mean-field event-driven model for synchronised kivs.

    Hop from station s: tau_s = w(sigma_s)/Z, Z = N^-1 sum_all w(sigma).
    At each departure-gate crossing a fraction of the free carriers picks up the
    serial amount q=(K-C)*delta*sigma/(sigma+1) (capped by sigma and K-C); the
    packet is deposited CARRY=5.5 beats later at the station the bunch occupies
    then, determined from the current field.  Carrier cap C<=K.
    """
    N = int(experiment.get("stations") or 24)
    sig = np.zeros(N)
    for d in experiment.get("sarn", []) or []:
        amt = float(d["amount"])
        if "station" in d:
            sig[int(d["station"]) % N] += amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                sig[s % N] += amt
    kivs = experiment.get("kivs", []) or []
    K = len(kivs)
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))
    gg = experiment.get("gauges", {}) or {}
    gst = list(gg.get("stations", []) or [])
    gtm = sorted(set(float(x) for x in (gg.get("times", []) or [])))
    if K:
        start = int(kivs[0]["station"]) % N
        d = 1 if int(kivs[0]["direction"]) >= 0 else -1
    else:
        start, d = 0, 1

    def getZ():
        return sum(_w(x) for x in sig) / N

    ge = []
    gauge_rows = []
    gidx = 0
    C = 0.0
    pos = start
    t = 0.0
    pend = []          # (dep_time, target_station, amount)

    def emit_due(tnow):
        nonlocal C
        while pend and pend[0][0] <= tnow + 1e-12:
            dt, st, amt = heapq.heappop(pend)
            sig[st % N] += amt
            C -= amt

    def target_station(tstart, dep_time):
        cur = (pos + d) % N
        tc = tstart
        guard = 0
        while True:
            Z = getZ()
            tt = _w(sig[cur % N]) / Z if Z > 1e-12 else 1.0
            if tc + tt > dep_time + 1e-12:
                break
            tc += tt
            cur = (cur + d) % N
            guard += 1
            if guard > 10000:
                break
        return cur % N

    guard = 0
    while t < duration - 1e-12 and guard < 2000000:
        guard += 1
        Z = getZ()
        tt = _w(sig[pos % N]) / Z if Z > 1e-12 else 1.0
        t2 = t + tt
        emit_due(t2)
        while gidx < len(gtm) and gtm[gidx] <= t2 + 1e-12:
            gtime = gtm[gidx]
            for s in gst:
                gauge_rows.append([gtime, int(s), float(sig[int(s) % N])])
            gidx += 1
        if t2 > duration + 1e-12:
            break
        g = pos if d == 1 else (pos - 1) % N
        if g in gates:
            for i in range(K):
                ge.append([t2, i, g, d])
        q = (K - C) * DELTA * sig[pos % N] / (sig[pos % N] + 1.0)
        q = min(q, sig[pos % N], K - C)
        if q > 1e-12:
            sig[pos % N] -= q
            C += q
            dep = t2 + CARRY
            st = target_station(t2, dep)
            heapq.heappush(pend, (dep, st, q))
        pos = (pos + d) % N
        t = t2
    while gidx < len(gtm):
        gtime = gtm[gidx]
        emit_due(gtime)
        for s in gst:
            gauge_rows.append([gtime, int(s), float(sig[int(s) % N])])
        gidx += 1
    ge.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": ge}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
