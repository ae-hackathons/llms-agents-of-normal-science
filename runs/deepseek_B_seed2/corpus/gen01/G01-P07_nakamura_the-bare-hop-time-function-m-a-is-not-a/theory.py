import bisect, collections

_A = [0.0,1.0,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0,12.0,13.0,15.0,20.0,30.0,40.0,50.0,60.0]
_M = [1.0,0.97935,0.95988,0.94135,0.92370,0.90628,0.89019,0.87471,0.85991,
      0.84572,0.83204,0.81888,0.80627,0.79411,0.77064,0.71950,0.637998,
      0.575776,0.526500,0.486338]

def mfun(a):
    if a <= 0.0:
        return 1.0
    if a >= _A[-1]:
        return _M[-1] * ((1.0 + 3.0*a/100.0)/(1.0 + 3.0*60.0/100.0))**(-0.7)
    i = bisect.bisect_right(_A, a) - 1
    x0, x1 = _A[i], _A[i+1]
    y0, y1 = _M[i], _M[i+1]
    return y0 + (y1-y0)*(a-x0)/(x1-x0)

def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float)
    touched = set()
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % N
            sig[s] += float(dep["amount"]); touched.add(s)
        else:
            a0 = int(dep["from"]); b = int(dep["to"]); amt = float(dep["amount"])
            for s in range(a0, b):
                ss = s % N; sig[ss] += amt; touched.add(ss)
    M = (sum(mfun(v) for v in sig.values()) + (N - len(touched)))/float(N)
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    dur = float(experiment.get("duration", 0.0) or 0.0)
    events = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) == 1 else -1
        t = 0.0
        while True:
            t += mfun(sig.get(s, 0.0))/M
            if t > dur + 1e-12:
                break
            g = s if d == 1 else (s-1) % N
            if g in gates:
                events.append([t, k, g, d])
            s = (s+d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gq = experiment.get("gauges", {}) or {}
    st = gq.get("stations", []) or []
    ts = gq.get("times", []) or []
    gout = [[tt, int(s) % N, sig.get(int(s) % N, 0.0)] for tt in ts for s in st]
    return {"gate_events": events, "gauge": gout}
