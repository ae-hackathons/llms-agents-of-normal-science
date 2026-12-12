import heapq

A_PAR = 33.5
P_PAR = 0.704
DELTA = 0.0495
CARRY = 5.5


def _w(s):
    return 1.0 if s <= 0 else (1.0 + s / A_PAR) ** (-P_PAR)


def predict(experiment):
    """Mean-field synchronised-bunch model.
    hop from station s: tau_s = w(sigma_s)/Z, Z=N^-1 sum_all w(sigma);
    at each departure-gate crossing the free carriers pick the serial amount
    q=(K-C)*delta*sigma/(sigma+1) (capped by sigma and K-C); each packet is
    deposited CARRY=5.5 beats later at the station the bunch then occupies.
    """
    N = int(experiment.get("stations") or 24)
    sig = [0.0] * N
    for d in (experiment.get("sarn") or []):
        amt = float(d["amount"])
        if "station" in d:
            sig[int(d["station"]) % N] += amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                sig[s % N] += amt
    kivs = experiment.get("kivs") or []
    K = len(kivs)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    gg = experiment.get("gauges") or {}
    gst = list(gg.get("stations") or [])
    gtm = sorted(set(float(x) for x in (gg.get("times") or [])))
    if K:
        start = int(kivs[0]["station"]) % N
        direc = 1 if int(kivs[0]["direction"]) >= 0 else -1
    else:
        start, direc = 0, 1

    def Z():
        return sum(_w(x) for x in sig) / N

    pend = []
    C = 0.0

    def emit(tnow):
        nonlocal C
        while pend and pend[0][0] <= tnow + 1e-12:
            _, st, amt = heapq.heappop(pend)
            sig[st % N] += amt
            C -= amt

    pos = start
    t = 0.0
    ge = []
    gauge_rows = []
    gi = 0

    def target(tstart, dep):
        cur = (pos + direc) % N
        tc = tstart
        guard = 0
        while True:
            zz = Z()
            tt = _w(sig[cur]) / zz if zz > 1e-12 else 1.0
            if tc + tt > dep + 1e-12:
                break
            tc += tt
            cur = (cur + direc) % N
            guard += 1
            if guard > 100000:
                break
        return cur % N

    guard = 0
    while t < duration - 1e-12 and guard < 5000000:
        guard += 1
        zz = Z()
        tt = _w(sig[pos]) / zz if zz > 1e-12 else 1.0
        t2 = t + tt
        emit(t2)
        while gi < len(gtm) and gtm[gi] <= t2 + 1e-12:
            for s in gst:
                gauge_rows.append([gtm[gi], int(s), float(sig[int(s) % N])])
            gi += 1
        if t2 > duration + 1e-12:
            break
        g = pos if direc == 1 else (pos - 1) % N
        if g in gates:
            for i in range(K):
                ge.append([t2, i, g, direc])
        q = (K - C) * DELTA * sig[pos] / (sig[pos] + 1.0)
        q = min(q, sig[pos], K - C)
        if q > 1e-12:
            sig[pos] -= q
            C += q
            dep = t2 + CARRY
            st = target(t2, dep)
            heapq.heappush(pend, (dep, st, q))
        pos = (pos + direc) % N
        t = t2
    while gi < len(gtm):
        emit(gtm[gi])
        for s in gst:
            gauge_rows.append([gtm[gi], int(s), float(sig[int(s) % N])])
        gi += 1
    ge.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": ge}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
