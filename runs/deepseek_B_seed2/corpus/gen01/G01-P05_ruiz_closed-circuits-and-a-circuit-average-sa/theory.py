import collections

A = 33.1
P = 0.696

def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float)
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sig[int(dep["station"]) % N] += float(dep["amount"])
        else:
            a = int(dep["from"]); b = int(dep["to"])
            for s in range(a, b):
                sig[s % N] += float(dep["amount"])
    total = sum(sig.values())
    mu = total / float(N)
    denom_mu = A + mu

    def hop(s):
        return (denom_mu / (A + sig.get(s, 0.0))) ** P

    gates = set(int(g) for g in (experiment.get("gates") or []))
    dur = float(experiment.get("duration", 0.0))
    events = []
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) == 1 else -1
        t = 0.0
        while True:
            t += hop(s)
            if t > dur:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, k, g, d])
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gq = experiment.get("gauges") or {}
    st = gq.get("stations", []) or []
    ts = gq.get("times", []) or []
    gauge = [[tt, int(s) % N, sig.get(int(s) % N, 0.0)] for tt in ts for s in st]
    return {"gate_events": events, "gauge": gauge}
