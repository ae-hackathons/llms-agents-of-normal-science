import heapq, collections

_TAB_A = [0.0, 2.0, 2.5, 4.0, 7.0, 7.5, 10.0, 13.0, 16.0, 20.0, 25.0, 30.0]
_TAB_M = [1.0, 0.95991, 0.95053, 0.92370, 0.87474, 0.86721, 0.83212,
          0.79411, 0.75988, 0.71959, 0.67576, 0.63810]
_A = 33.0388
_P = 0.69538
_TAU = 5.50


def _m(a):
    if a <= 0.0:
        return 1.0
    if a >= 30.0:
        return (1.0 + a / _A) ** (-_P)
    import bisect
    i = bisect.bisect_right(_TAB_A, a) - 1
    if i < 0:
        return _TAB_M[0]
    if i >= len(_TAB_A) - 1:
        return _TAB_M[-1]
    x0, x1 = _TAB_A[i], _TAB_A[i + 1]
    y0, y1 = _TAB_M[i], _TAB_M[i + 1]
    return y0 + (y1 - y0) * (a - x0) / (x1 - x0)


def _p(sig):
    """Per-departure transfer *attempt* probability."""
    if sig <= 0:
        return 0.0
    return 0.0493 * sig / (sig + 1.16)


def predict(experiment):
    """Global hop law (G01-P03) plus a mean-field capacity-one carry.

    A kiv may hold at most one unit; the expected carried amount is released
    tau=5.50 beats after a successful departure at the station the kiv then
    occupies.  Gate events are exact; gauges are the expected station sarn.
    """
    N = int(experiment.get("stations", 1000000))
    dur = float(experiment.get("duration", 0.0) or 0.0)
    sig = collections.defaultdict(float)
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sig[int(dep["station"]) % N] += float(dep["amount"])
        else:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep["amount"])
            for s in range(a, b):
                sig[s % N] += amt
    S = N + sum(_m(v) - 1.0 for v in sig.values())   # sum of m over all N stations
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    kivs = experiment.get("kivs", []) or []
    events = []
    hist = []
    heap = []
    state = []
    for k, v in enumerate(kivs):
        s = int(v["station"]) % N
        st = {"s": s, "d": 1 if int(v["direction"]) == 1 else -1, "c": 0.0}
        state.append(st)
        heapq.heappush(heap, (0.0, 0, k))
    cur = [0.0]

    def set_sig(s, val):
        old = sig.get(s, 0.0)
        sig[s] = val
        hist.append((cur[0], s, val))
        return _m(val) - _m(old)

    while heap:
        tup = heapq.heappop(heap)
        t, typ, k = tup[0], tup[1], tup[2]
        cur[0] = t
        if t > dur + 1e-12:
            break
        st = state[k]
        if typ == 0:
            s = st["s"]
            M = S / float(N)
            if M <= 0:
                M = 1.0
            h = _m(sig.get(s, 0.0)) / M
            if t < dur:
                free = 1.0 - st["c"]
                if free > 0:
                    amt = _p(sig.get(s, 0.0)) * free
                    if amt > 1e-12:
                        S += set_sig(s, sig.get(s, 0.0) - amt)
                        st["c"] += amt
                        heapq.heappush(heap, (t + _TAU, 1, k, amt))
            g = s if st["d"] == 1 else (s - 1) % N
            if g in gates:
                events.append([t, k, g, st["d"]])
            st["s"] = (s + st["d"]) % N
            heapq.heappush(heap, (t + h, 0, k))
        else:
            amt = tup[3]
            st["c"] = max(0.0, st["c"] - amt)
            if amt > 1e-12:
                s = st["s"]
                S += set_sig(s, sig.get(s, 0.0) + amt)
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauges = experiment.get("gauges", {}) or {}
    gst = [int(x) % N for x in (gauges.get("stations", []) or [])]
    gts = [float(x) for x in (gauges.get("times", []) or [])]
    hist.sort()
    gout = []
    hi = 0
    field = collections.defaultdict(float)
    for t in gts:
        while hi < len(hist) and hist[hi][0] <= t + 1e-12:
            _, s, v = hist[hi]
            field[s] = v
            hi += 1
        for s in gst:
            gout.append([t, s, field.get(s, 0.0)])
    return {"gate_events": events, "gauge": gout}
