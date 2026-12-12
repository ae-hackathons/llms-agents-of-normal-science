import collections

_TAB_A = [0.0, 2.0, 2.5, 4.0, 7.0, 7.5, 10.0, 13.0, 16.0, 20.0, 25.0, 30.0]
_TAB_M = [1.0, 0.95991, 0.95053, 0.92370, 0.87474, 0.86721, 0.83212,
          0.79411, 0.75988, 0.71959, 0.67576, 0.63810]
_A = 33.0388
_P = 0.69538


def _interp(x, xs, ys):
    import bisect
    i = bisect.bisect_right(xs, x) - 1
    if i < 0:
        return ys[0]
    if i >= len(xs) - 1:
        return ys[-1]
    x0, x1 = xs[i], xs[i + 1]
    y0, y1 = ys[i], ys[i + 1]
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)


def mfun(a):
    """Bare retardation m(a), with m(0)=1, tabulated on 0..30 and power-law tail."""
    if a <= 0.0:
        return 1.0
    if a >= 30.0:
        return (1.0 + a / _A) ** (-_P)
    return _interp(a, _TAB_A, _TAB_M)


def predict(experiment):
    """Global-sarn theory: hop time out of station s is m(sigma_s)/M, where
    M is the mean of m over ALL N stations of the circuit (including stations
    outside the usable window).  `stations` gives N."""
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float)
    touched = set()
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % N
            sig[s] += float(dep["amount"])
            touched.add(s)
        else:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep["amount"])
            for s in range(a, b):
                ss = s % N
                sig[ss] += amt
                touched.add(ss)
    M = (sum(mfun(v) for v in sig.values()) + (N - len(touched))) / float(N)

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    dur = float(experiment.get("duration", 0.0) or 0.0)
    events = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) == 1 else -1
        t = 0.0
        while True:
            t += mfun(sig.get(s, 0.0)) / M
            if t > dur + 1e-12:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, k, g, d])
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))

    gauges = experiment.get("gauges", {}) or {}
    gst = gauges.get("stations", []) or []
    gts = gauges.get("times", []) or []
    gout = [[tt, int(st) % N, sig.get(int(st) % N, 0.0)] for tt in gts for st in gst]
    return {"gate_events": events, "gauge": gout}
