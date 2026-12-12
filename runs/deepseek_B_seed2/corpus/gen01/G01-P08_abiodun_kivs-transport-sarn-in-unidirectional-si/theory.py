import bisect, collections

# Local retardation ratio r(a) = m(a)/m(0): G01-P03 table (0<=a<=30), power-law tail.
_TABA = [0.0, 2.0, 2.5, 4.0, 7.0, 7.5, 10.0, 13.0, 16.0, 20.0, 25.0, 30.0]
_TABM = [1.0, 0.95991, 0.95053, 0.92370, 0.87474, 0.86721, 0.83212, 0.79411,
         0.75988, 0.71959, 0.67576, 0.63810]
_A, _P = 33.04, 0.6954


def mfun(a):
    """Bare retardation ratio r(a) with r(0)=1; table on 0..30, power-law tail."""
    if a <= 0.0:
        return 1.0
    if a >= 30.0:
        return (1.0 + a / _A) ** (-_P)
    i = bisect.bisect_right(_TABA, a) - 1
    x0, x1, y0, y1 = _TABA[i], _TABA[i + 1], _TABM[i], _TABM[i + 1]
    return y0 + (y1 - y0) * (a - x0) / (x1 - x0)


def predict(experiment):
    """Circuit-mean hop law: a kiv leaving station s waits r(sigma_s)/M beats, with
    M = (1/N) * sum over ALL N stations of r(sigma).  Sarn is static (no transport):
    valid for runs shorter than ~100 beats, or for N >> 6 instruments."""
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float)
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            sig[int(dep["station"]) % N] += float(dep["amount"])
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                sig[s % N] += float(dep["amount"])
    M = (sum(mfun(v) for v in sig.values()) + (N - len(sig))) / float(N)

    gates = set(int(g) for g in (experiment.get("gates") or []))
    dur = float(experiment.get("duration") or 0.0)
    events = []
    for k, kv in enumerate(experiment.get("kivs") or []):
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

    gq = experiment.get("gauges") or {}
    gst = [int(s) % N for s in (gq.get("stations") or [])]
    gts = [float(t) for t in (gq.get("times") or [])]
    gauge = [[tt, s, sig.get(s, 0.0)] for tt in gts for s in gst]
    return {"gate_events": events, "gauge": gauge}
