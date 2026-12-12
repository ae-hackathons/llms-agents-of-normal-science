import numpy as np

def _tau(a):
    return (1.0 + 0.029 * a) ** -0.72

def _pick(a):
    return 0.052 * a / (a + 1.1)

def _run(init, nk, T, gauge_t, rng, dt=0.01, carryT=5.5, N=200):
    amt = np.zeros(N)
    for s, v in init.items():
        amt[s] += v
    st = np.zeros(nk, int)
    dep = np.zeros(nk)
    carry = [[] for _ in range(nk)]
    def dwell(s):
        return _tau(amt[s]) / np.mean(_tau(amt))
    for k in range(nk):
        dep[k] = dwell(0)
    rec = {}
    steps = int(round(T / dt))
    gt = {int(round(g / dt)): g for g in gauge_t}
    for i in range(1, steps + 1):
        t = i * dt
        for k in range(nk):
            while carry[k] and carry[k][0] <= t + 1e-9:
                carry[k].pop(0)
                amt[st[k]] += 1
        for k in range(nk):
            if t >= dep[k] - 1e-9:
                s = st[k]
                if amt[s] > 0 and rng.random() < _pick(amt[s]):
                    amt[s] -= 1
                    carry[k].append(dep[k] + carryT)
                st[k] = (s + 1) % N
                dep[k] = dep[k] + dwell(st[k])
        if i in gt:
            rec[gt[i]] = amt.copy()
    return rec

def predict(experiment, n_mc=200):
    N = experiment.get("stations", 200)
    init = {}
    for d in experiment.get("sarn", []):
        if "station" in d:
            init[d["station"]] = init.get(d["station"], 0) + d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                init[s] = init.get(s, 0) + d["amount"]
    nk = len(experiment.get("kivs", []))
    g = experiment.get("gauges", {"stations": [], "times": []})
    times = sorted(set(g.get("times", [])))
    T = experiment.get("duration", max(times) if times else 0)
    rng = np.random.default_rng(0)
    acc = {t: np.zeros(N) for t in times}
    if times and nk > 0:
        for _ in range(n_mc):
            r = _run(init, nk, max(T, max(times)), times, rng, N=N)
            for t in times:
                acc[t] += r[t]
        for t in times:
            acc[t] /= n_mc
    gauge = []
    for t in times:
        for s in g.get("stations", []):
            gauge.append([t, s, float(acc[t][s]) if nk > 0 else 0.0])
    return {"gate_events": [], "gauge": gauge}
