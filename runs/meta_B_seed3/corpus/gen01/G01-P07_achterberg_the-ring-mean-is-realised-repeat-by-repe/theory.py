import math

C = 0.03021
P = 0.6971

def _phi(n):
    return (1.0 + C * float(n)) ** (-P)

def _ephi_var(x):
    # returns E[Phi(N)], Var[Phi(N)] for N = floor(x)+Bernoulli(frac)
    if x <= 0:
        return 1.0, 0.0
    lo = int(math.floor(x)); f = x - lo
    if f == 0:
        return _phi(lo), 0.0
    a = _phi(lo); b = _phi(lo + 1)
    mean = (1.0 - f) * a + f * b
    var = f * (1.0 - f) * (a - b) ** 2
    return mean, var

def predict(experiment):
    exp = experiment or {}
    N = int(exp.get("stations") or 1000000)
    if N <= 0:
        N = 1000000
    sarn = {}
    for e in exp.get("sarn") or []:
        amt = float(e.get("amount", 0))
        if "station" in e:
            s = int(e["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + amt
        elif "from" in e:
            a = int(e["from"]); b = int(e["to"])
            rng = range(a, b) if b > a else list(range(a, N)) + list(range(0, b))
            for s in rng:
                s = s % N
                sarn[s] = sarn.get(s, 0.0) + amt
    ephi = {}; varphi = {}
    total = 0.0; var_total = 0.0
    for s, x in sarn.items():
        m, v = _ephi_var(x)
        ephi[s] = m; varphi[s] = v; total += m; var_total += v
    mean_phi = ((N - len(ephi)) * 1.0 + total) / float(N)
    var_mean = var_total / float(N * N)
    if mean_phi <= 0:
        mean_phi = 1.0
    # Repeat-averaged tau for station s: E[Phi(N_s)/mean_j Phi(N_j)]
    # to second order in the fluctuations of the realised ring mean.
    def tau(st):
        m = ephi.get(st, 1.0)
        cov = varphi.get(st, 0.0) / float(N)  # Cov(Phi_s, mean Phi)
        corr = 1.0 + var_mean / (mean_phi ** 2)
        if cov:
            corr -= cov / (m * mean_phi)
        return (m / mean_phi) * corr
    gates = set(int(g) % N for g in (exp.get("gates") or []))
    duration = float(exp.get("duration") or 0)
    events = []
    for ki, k in enumerate(exp.get("kivs") or []):
        cur = int(k["station"]) % N; d = int(k["direction"]); t = 0.0
        for _ in range(2000000):
            t += tau(cur)
            if t > duration + 1e-9:
                break
            gate = (cur if d == 1 else cur - 1) % N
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
