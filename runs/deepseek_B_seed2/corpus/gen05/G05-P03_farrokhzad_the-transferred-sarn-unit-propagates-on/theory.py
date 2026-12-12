import bisect, collections

_TAB_A = [0.0, 2.0, 2.5, 4.0, 7.0, 7.5, 10.0, 13.0, 16.0, 20.0, 25.0, 30.0]
_TAB_M = [1.0, 0.95991, 0.95053, 0.92370, 0.87474, 0.86721, 0.83212,
          0.79411, 0.75988, 0.71959, 0.67576, 0.63810]
_A, _P = 33.0388, 0.69538
CARRY = 0.83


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
    """Mean-field theory with a finite sarn-transfer latency.

    Kiv motion is the G01-P03 circuit-mean hop law. At each departure from
    station s a fraction p(sigma_s) of a unit leaves s and is re-deposited at
    (s+6d) mod N after a transit time
        T = CARRY * sum_{j=0..5} 1 / m(sigma_{(s+d*j) mod N}),
    i.e. the carried unit is slowed by dense sarn along the traversed arc.
    Units in transit are not on any station. Gauges return expected station
    sarn. Validated for isolated sources; provisional in loaded regions.
    """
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
    M = (sum(_mfun(v) for v in sig.values()) + (N - len(touched))) / float(N)

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    dur = float(experiment.get("duration", 0.0) or 0.0)
    events = []
    steps = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) == 1 else -1
        t = 0.0
        while True:
            t += _mfun(sig.get(s, 0.0)) / M
            if t > dur + 1e-12:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, k, g, d])
            pr = _pfun(sig.get(s, 0.0))
            if pr > 0.0:
                transit = CARRY * sum(1.0 / _mfun(sig.get((s + d * j) % N, 0.0))
                                      for j in range(6))
                steps.append((t, s, -pr))
                steps.append((t + transit, (s + d * 6) % N, pr))
            s = (s + d) % N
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
                if ss == st and t <= tt:
                    val += dd
            gout.append([tt, st, val])
    return {"gate_events": events, "gauge": gout}
