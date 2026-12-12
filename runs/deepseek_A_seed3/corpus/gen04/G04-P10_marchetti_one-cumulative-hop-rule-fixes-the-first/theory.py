import numpy as np, heapq

A_PAR = 33.5
P_PAR = 0.704
DELTA = 0.0495
CARRY = 5.5


def _w(s):
    return 1.0 if s <= 0 else (1.0 + s / A_PAR) ** (-P_PAR)


def predict(experiment):
    """Mean-field executable theory.

    A kiv hop out of station s takes tau_s = w(sigma_s)/Z, with
    Z = N^{-1} sum over all N stations and w(sigma) = (1+sigma/33.5)^(-0.704).
    A kiv that is not already carrying picks up delta*sigma/(sigma+1) quanta
    when it crosses a departure gate (leaving a station), carries them for
    exactly 5.5 beats, and deposits them at the station it is traversing at
    that instant (delta = 0.0495, serial depletion).  The number of carrying
    kivs equals the number of quanta in transit, enforcing at most one quantum
    per kiv.  Sarn is updated self-consistently, so gate timing, transport and
    gauges are all predicted.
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
        pos = int(kivs[0]["station"]) % N
        d = 1 if int(kivs[0]["direction"]) >= 0 else -1
    else:
        pos, d = 0, 1

    def tauf(s):
        Z = sum(_w(x) for x in sig) / N
        return _w(sig[s % N]) / Z if Z > 0 else 1.0

    ge = []
    gauge_rows = []
    gidx = 0
    C = 0.0                 # expected number of carrying kivs = quanta in transit
    t = 0.0
    pend = []               # (deposit_time, amount)

    while t < duration - 1e-12:
        t2 = t + tauf(pos)
        while gidx < len(gtm) and gtm[gidx] <= t2 + 1e-12:
            g = gtm[gidx]
            while pend and pend[0][0] <= g + 1e-12:
                dt, amt = heapq.heappop(pend)
                sig[pos] += amt
                C -= amt
            for s in gst:
                gauge_rows.append([g, int(s), float(sig[int(s) % N])])
            gidx += 1
        while pend and pend[0][0] <= t2 + 1e-12:
            dt, amt = heapq.heappop(pend)
            sig[pos] += amt
            C -= amt
        if t2 > duration + 1e-12:
            break
        g = pos if d == 1 else (pos - 1) % N
        if g in gates:
            for i in range(K):
                ge.append([t2, i, g, d])
        q = (K - C) * DELTA * sig[pos] / (sig[pos] + 1.0)
        q = min(q, sig[pos], K - C)
        if q > 1e-15:
            sig[pos] -= q
            C += q
            heapq.heappush(pend, (t2 + CARRY, q))
        pos = (pos + d) % N
        t = t2
    while gidx < len(gtm):
        g = gtm[gidx]
        while pend and pend[0][0] <= g + 1e-12:
            dt, amt = heapq.heappop(pend)
            sig[pos] += amt
            C -= amt
        for s in gst:
            gauge_rows.append([g, int(s), float(sig[int(s) % N])])
        gidx += 1
    ge.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": ge}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
