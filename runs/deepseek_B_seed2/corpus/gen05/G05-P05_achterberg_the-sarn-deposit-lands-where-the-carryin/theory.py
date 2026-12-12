import bisect, collections

_A = [0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M = [1.,0.97935,0.95988,0.94135,0.92370,0.90628,0.89019,0.87471,0.85991,0.84572,
      0.83204,0.81888,0.80627,0.79411,0.77064,0.71950,0.637998,0.575776,0.526500,0.486338]
TAU = 5.4


def mfun(a):
    a = float(a)
    if a <= 0.0:
        return 1.0
    if a > 60.0:
        return _M[-1] * ((1.0 + 3.0*a/100.0) / 2.8) ** (-0.7)
    i = bisect.bisect_right(_A, a) - 1
    if i >= len(_A) - 1:
        return _M[-1]
    x0, x1 = _A[i], _A[i+1]
    y0, y1 = _M[i], _M[i+1]
    return y0 + (y1 - y0) * (a - x0) / (x1 - x0)


def pfun(a):
    a = max(float(a), 0.0)
    return 0.0493 * a / (a + 1.05)


def predict(experiment):
    """Fixed-time carry model.

    Kiv motion uses the corpus circuit-mean hop law: a hop out of station s
    takes m(sigma_s)/M beats, M = (1/N) sum over all N stations of m(sigma).
    At the moment a kiv departs station s, each of the nk kivs transfers one
    unit with probability p(sigma_s) (expected count nk*p).  The unit is
    carried off-station for TAU = 5.4 beats and then deposited on whatever
    station the carrying kiv occupies at that instant.  Units in transit are
    invisible to station gauges.  Gate events are returned for every kiv.
    """
    N = int(experiment.get("stations", 1000))
    sig = collections.defaultdict(float)
    touched = set()
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % N
            sig[s] += float(dep["amount"]); touched.add(s)
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                ss = s % N; sig[ss] += float(dep["amount"]); touched.add(ss)
    M = (sum(mfun(v) for v in sig.values()) + (N - len(touched))) / float(N)

    kivs = experiment.get("kivs", []) or []
    nk = len(kivs) if kivs else 1
    d = 1 if (kivs and int(kivs[0]["direction"]) == 1) else -1
    s0 = int(kivs[0]["station"]) % N if kivs else 0
    dur = float(experiment.get("duration", 0.0) or 0.0)
    gates = set(int(g) % N for g in (experiment.get("gates", []) or []))

    entries = []          # (arrival time, station) of the representative kiv
    events = []           # gate crossings, for all kivs
    s = s0; t = 0.0
    while t <= dur + 1e-12:
        entries.append((t, s))
        hop = mfun(sig.get(s, 0.0)) / M
        tdep = t + hop
        if tdep <= dur + 1e-12:
            g = s % N if d > 0 else (s - 1) % N
            if g in gates:
                for k in range(nk):
                    events.append([tdep, k, g, d])
        t = tdep
        s = (s + d) % N

    def pos(tt):
        best = entries[0][1]
        for ti, si in entries:
            if ti <= tt + 1e-12:
                best = si
            else:
                break
        return best

    steps = []
    for (tarr, st) in entries:
        hop = mfun(sig.get(st, 0.0)) / M
        tdep = tarr + hop
        if tdep > dur + 1e-12:
            continue
        a = sig.get(st, 0.0)
        if a <= 0:
            continue
        amt = min(nk * pfun(a), a)
        steps.append((tdep, st, -amt))
        steps.append((tdep + TAU, pos(tdep + TAU), amt))

    gq = experiment.get("gauges", {}) or {}
    sts = [int(x) % N for x in (gq.get("stations", []) or [])]
    tss = [float(x) for x in (gq.get("times", []) or [])]
    gout = []
    for tt in tss:
        for st in sts:
            v = sig.get(st, 0.0)
            for (t2, s2, dd) in steps:
                if s2 == st and t2 <= tt + 1e-12:
                    v += dd
            gout.append([tt, st, v])
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": events, "gauge": gout}
