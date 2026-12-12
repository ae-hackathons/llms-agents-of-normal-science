import bisect
import collections

# Measured hop times m(a); a = 0,2,5,10,20,30,40,50,60
_AMTS = [0.0, 2.0, 5.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0]
_MS = [1.00000, 0.959938, 0.90640, 0.83214, 0.719648,
       0.638075, 0.575837, 0.526550, 0.486380]


def _m(a):
    if a <= 0.0:
        return 1.0
    if a >= _AMTS[-1]:
        # continue the high-sarn power behaviour, anchored at a=60
        return _MS[-1] * ((1.0 + 3.0 * a / 100.0) /
                          (1.0 + 3.0 * 60.0 / 100.0)) ** (-0.7)
    i = bisect.bisect_right(_AMTS, a) - 1
    x0, x1 = _AMTS[i], _AMTS[i + 1]
    y0, y1 = _MS[i], _MS[i + 1]
    return y0 + (y1 - y0) * (a - x0) / (x1 - x0)


def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sig[int(dep["station"]) % N] += float(dep["amount"])
        else:
            a = int(dep["from"])
            b = int(dep["to"])
            for s in range(a, b):
                sig[s % N] += float(dep["amount"])
    gates = set(int(g) for g in experiment.get("gates", []))
    dur = float(experiment.get("duration", 0.0))
    events = []
    for k, kv in enumerate(experiment.get("kivs", [])):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) == 1 else -1
        t = 0.0
        while True:
            t += _m(sig.get(s, 0.0))
            if t > dur:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, k, g, d])
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauges = experiment.get("gauges", {}) or {}
    gst = gauges.get("stations", []) or []
    gts = gauges.get("times", []) or []
    gout = []
    for tt in gts:
        for st in gst:
            ss = int(st) % N
            gout.append([tt, ss, sig.get(ss, 0.0)])
    return {"gate_events": events, "gauge": gout}
