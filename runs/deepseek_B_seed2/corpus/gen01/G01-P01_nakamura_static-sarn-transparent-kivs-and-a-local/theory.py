import collections

_A = 32.08
_P = 0.6813


def _m(c):
    if c <= 0.0:
        return 1.0
    return (1.0 + c / _A) ** (-_P)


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
