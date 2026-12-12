import bisect
_VS = [(0,1.00000),(1,1.02040),(2,1.04213),(3,1.06207),(4,1.08265),(5,1.10267),
(6,1.12376),(7,1.14233),(8,1.16225),(9,1.18246),(10,1.20206),(11,1.22058),
(12,1.23996),(13,1.25954),(14,1.27862),(15,1.29698),(16,1.31591),(17,1.33527),
(18,1.35419),(19,1.37061),(20,1.38956),(21,1.40809),(22,1.42571),(23,1.44319),
(24,1.46252),(25,1.48025),(26,1.49649),(27,1.51530),(28,1.53183),(29,1.54917),
(30,1.56736)]
_XS=[p[0] for p in _VS]; _YS=[p[1] for p in _VS]

def speed(s):
    if s <= 0: return 1.0
    if s >= 30: return _VS[-1][1]
    i = bisect.bisect_right(_XS, s) - 1
    x0,y0=_VS[i]; x1,y1=_VS[i+1]
    return y0 + (y1-y0)*(s-x0)/(x1-x0)

def predict(experiment):
    sarn = experiment.get("sarn") or []
    kivs = experiment.get("kivs") or []
    gates = list(experiment.get("gates") or [])
    duration = float(experiment.get("duration", 0) or 0)
    sig = {}
    for d in sarn:
        if "station" in d:
            sig[d["station"]] = sig.get(d["station"],0.0) + d["amount"]
        else:
            a,b = d["from"], d["to"]
            for s in range(a,b):
                sig[s] = sig.get(s,0.0) + d["amount"]
    def hop(s): return 1.0/speed(sig.get(s,0.0))
    events = []
    for i,k in enumerate(kivs):
        S = int(k["station"]); dr = int(k["direction"])
        for g in gates:
            g=int(g)
            if dr > 0:
                if g < S: continue
                t = sum(hop(s) for s in range(S, g+1))
            else:
                if g > S-1: continue
                t = sum(hop(s) for s in range(g+1, S+1))
            if t <= duration + 1e-9:
                events.append([t, i, g, dr])
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gq = experiment.get("gauges") or {}
    st = gq.get("stations") or []; ts = gq.get("times") or []
    gauge = [[t, s, sig.get(s,0.0)] for t in ts for s in st]
    return {"gate_events": events, "gauge": gauge}
