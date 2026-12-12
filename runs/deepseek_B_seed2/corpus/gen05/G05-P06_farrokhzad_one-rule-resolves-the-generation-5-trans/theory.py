import random, heapq

_A = [0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M = [1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,0.859927,0.84572,
      0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,0.637998,0.575776,0.526500,0.486338]
TAU = 5.5


def _mfun(a):
    a = float(a)
    if a <= 0:
        return 1.0
    if a >= 60:
        return _M[-1] * ((1 + 3 * a / 100) / 1.8) ** (-0.7)
    i = 0
    while i + 1 < len(_A) and _A[i + 1] <= a:
        i += 1
    x0, x1 = _A[i], _A[i + 1]
    y0, y1 = _M[i], _M[i + 1]
    return y0 + (y1 - y0) * (a - x0) / (x1 - x0)


def _pfun(s):
    s = max(float(s), 0.0)
    return 0.0475 * s / (s + 0.88)


def _sim(N, sarn, kivs, dur, gst, seed=0):
    rng = random.Random(seed)
    sig = dict(sarn)
    cur = {}
    heap = []

    def Atot():
        return sum(_mfun(v) - 1.0 for v in sig.values())

    for k, kv in enumerate(kivs):
        s, d = kv
        cur[k] = s
        heapq.heappush(heap, (_mfun(sig.get(s, 0.0)) / (1.0 + Atot() / N), 0, k, s, d))
    hist = {s: [(0.0, sig.get(s, 0.0))] for s in gst}
    gev = []
    while heap:
        t, typ, k, s, d = heapq.heappop(heap)
        if t > dur + 1e-9:
            continue
        if typ == 1:
            st = cur[k] % N
            sig[st] = sig.get(st, 0.0) + 1.0
            if st in hist:
                hist[st].append((t, sig[st]))
            continue
        g = s % N if d > 0 else (s - 1) % N
        gev.append((t, k, g, d))
        old = sig.get(s, 0.0)
        if old > 0 and rng.random() < _pfun(old):
            sig[s] = old - 1.0
            if sig[s] < 1e-12:
                sig.pop(s, None)
            if s in hist:
                hist[s].append((t, sig.get(s, 0.0)))
            heapq.heappush(heap, (t + TAU, 1, k, s, d))
        s2 = (s + d) % N
        cur[k] = s2
        heapq.heappush(heap, (t + _mfun(sig.get(s2, 0.0)) / (1.0 + Atot() / N), 0, k, s2, d))
    return hist, gev


def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        else:
            for x in range(int(dep["from"]), int(dep["to"])):
                s = x % N
                sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
    kivs = [(int(kv["station"]) % N, 1 if int(kv["direction"]) == 1 else -1)
            for kv in (experiment.get("kivs", []) or [])]
    dur = float(experiment.get("duration", 0) or 0)
    gq = experiment.get("gauges", {}) or {}
    gst = [int(s) % N for s in (gq.get("stations", []) or [])]
    times = [float(x) for x in (gq.get("times", []) or [])]
    nrep = int(max(60, min(200, 3e5 / max(dur * (len(kivs) + 0.5), 1.0))))
    acc = {}
    fe = None
    for i in range(nrep):
        h, gev = _sim(N, sarn, kivs, dur, set(gst), seed=101 + i)
        if fe is None:
            fe = gev
        for st in set(gst):
            for tt in times:
                val = 0.0
                for (tc, v) in h[st]:
                    if tc <= tt + 1e-9:
                        val = v
                    else:
                        break
                acc[(tt, st)] = acc.get((tt, st), 0.0) + val
    gauge = [[tt, st, acc[(tt, st)] / nrep] for tt in times for st in sorted(set(gst))]
    gate_events = [[float(t), int(k), int(g), int(d)]
                   for (t, k, g, d) in sorted(fe, key=lambda e: (e[0], e[1], e[2]))] if fe else []
    return {"gate_events": gate_events, "gauge": gauge}
