import bisect, collections

_TAB_A = [0.0, 2.0, 2.5, 4.0, 7.0, 7.5, 10.0, 13.0, 16.0, 20.0, 25.0, 30.0]
_TAB_M = [1.0, 0.95991, 0.95053, 0.92370, 0.87474, 0.86721, 0.83212,
          0.79411, 0.75988, 0.71959, 0.67576, 0.63810]
_A, _P = 33.0388, 0.69538
TAU = 5.50


def _mfun(a):
    if a <= 0:
        return 1.0
    if a >= 30.0:
        return (1.0 + a / _A) ** (-_P)
    i = bisect.bisect_right(_TAB_A, a) - 1
    if i < 0:
        return _TAB_M[0]
    if i >= len(_TAB_A) - 1:
        return _TAB_M[-1]
    x0, x1 = _TAB_A[i], _TAB_A[i + 1]
    y0, y1 = _TAB_M[i], _TAB_M[i + 1]
    return y0 + (y1 - y0) * (a - x0) / (x1 - x0)


def _pfun(a):
    return 0.0493 * a / (a + 1.05)


def predict(experiment):
    """Fixed-time carry with a moving destination."""
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float)
    touched = set()
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % N
            sig[s] += float(dep["amount"])
            touched.add(s)
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                ss = s % N
                sig[ss] += float(dep["amount"])
                touched.add(ss)
    M = (sum(_mfun(v) for v in sig.values()) + (N - len(touched))) / float(N)

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    dur = float(experiment.get("duration", 0.0) or 0.0)
    events = []
    steps = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        s0 = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) == 1 else -1
        hops = []
        s = s0
        t = 0.0
        while t < dur + 2:
            t += _mfun(sig.get(s, 0.0)) / M
            s2 = (s + d) % N
            hops.append((t, s2, s))
            g = s if d == 1 else (s - 1) % N
            if t <= dur + 1e-12 and g in gates:
                events.append([t, k, g, d])
            s = s2
            if t > dur + 2:
                break
        for idx, (t, s2, s) in enumerate(hops):
            if t > dur + 1e-12:
                continue
            pr = _pfun(sig.get(s, 0.0))
            if pr <= 0:
                continue
            td = t + TAU
            cur = s2
            j = idx + 1
            while j < len(hops) and hops[j][0] <= td:
                cur = hops[j][1]
                j += 1
            steps.append((t, s, -pr))
            steps.append((td, cur, pr))
    events.sort(key=lambda e: (e[0], e[1], e[2]))

    gauges = experiment.get("gauges", {}) or {}
    gst = gauges.get("stations", []) or []
    gts = gauges.get("times", []) or []
    gout = []
    for tt in gts:
        for st in gst:
            st = int(st) % N
            val = sig.get(st, 0.0)
            for (t, ss, dd) in steps:
                if ss == tt or (ss == st and t <= tt):
                    pass
            for (t, ss, dd) in steps:
                if ss == st and t <= tt:
                    val += dd
            gout.append([tt, st, val])
    return {"gate_events": events, "gauge": gout}
