import math

def _tau(s):
    if s <= 0:
        return 1.0
    return (1.0 + 0.030245 * s) ** (-0.6965)

def _tau_exp(x):
    # expected transit time under stochastic quantisation: floor + Bernoulli(frac)
    if x <= 0:
        return 1.0
    lo = math.floor(x)
    f = x - lo
    if f == 0:
        return _tau(float(lo))
    return (1.0 - f) * _tau(float(lo)) + f * _tau(float(lo + 1))

def predict(experiment):
    exp = experiment or {}
    N = int(exp.get("stations") or 1000000)
    if N <= 0:
        N = 1000000
    sarn = {}
    for e in exp.get("sarn") or []:
        amt = float(e.get("amount", 0.0))
        if "station" in e:
            s = int(e["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in e and "to" in e:
            a = int(e["from"]); b = int(e["to"])
            if b > a:
                rng = range(a, b)
            else:
                rng = list(range(a, N)) + list(range(0, b))
            for s in rng:
                s = s % N
                sarn[s] = sarn.get(s, 0.0) + amt
    # mean local transit time over ALL N stations of the ring (empty stations contribute 1)
    tau_by_station = {}
    total = 0.0
    for s, x in sarn.items():
        t = _tau_exp(x)
        tau_by_station[s] = t
        total += t
    mean_tau = ((N - len(tau_by_station)) * 1.0 + total) / N
    if mean_tau <= 0:
        mean_tau = 1.0
    gates = set(int(g) % N for g in (exp.get("gates") or []))
    duration = float(exp.get("duration") or 0.0)
    events = []
    for ki, k in enumerate(exp.get("kivs") or []):
        cur = int(k["station"]) % N
        d = int(k["direction"])
        t = 0.0
        for _ in range(2000000):
            t += tau_by_station.get(cur, 1.0) / mean_tau
            if t > duration + 1e-9:
                break
            gate = cur if d == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t, ki, gate, d])
            cur = (cur + d) % N
    events.sort(key=lambda r: (r[0], r[1]))
    gauge = []
    g = exp.get("gauges") or {}
    for tm in g.get("times") or []:
        for st in g.get("stations") or []:
            gauge.append([float(tm), int(st), float(sarn.get(int(st) % N, 0.0))])
    return {"gate_events": events, "gauge": gauge}
