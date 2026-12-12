import numpy as np, heapq

def _phi(a):
    a = np.asarray(a, float)
    return 1.0 - a / (48.05 + 1.158 * a)

def _simulate(N, a0, kivs, T, rng, dep_delay=0.5, pmode=0.05):
    a = np.array(a0, float).copy()
    K = len(kivs)
    st = [s % N for s, d in kivs]; dr = [d for s, d in kivs]
    carry = [False] * K; tgt = [None] * K; skip = [False] * K
    x = [0.0] * K; tl = [0.0] * K; ver = [0] * K; vc = [0.0] * K
    ev = []; seq = [0]; gate = []
    def push(t, typ, data):
        seq[0] += 1; heapq.heappush(ev, (t, seq[0], typ, data))
    def advance(t):
        for k in range(K):
            x[k] += (t - tl[k]) * vc[k]; tl[k] = t
    def reschedule(t):
        pb = _phi(a).mean()
        for k in range(K):
            vc[k] = pb / _phi(a[st[k]]); ver[k] += 1
            push(t + max(0.0, 1 - x[k]) / vc[k], 'done', (k, ver[k]))
    reschedule(0.0)
    while ev:
        t, _, typ, data = heapq.heappop(ev)
        if t > T: break
        if typ == 'done':
            k, v = data
            if v != ver[k]: continue
            advance(t)
            s = st[k]
            gate.append((t, k, s, dr[k]))
            if (not carry[k]) and (not skip[k]) and a[s] > 0:
                if rng.random() < pmode * a[s] / (a[s] + 1):
                    a[s] -= 1; carry[k] = True; tgt[k] = (s + 6 * dr[k]) % N
            skip[k] = False
            ns = (s + dr[k]) % N
            st[k] = ns; x[k] = 0.0; tl[k] = t
            if carry[k] and ns == tgt[k]:
                push(t + dep_delay, 'dep', (k, ns)); skip[k] = True
            reschedule(t)
        elif typ == 'dep':
            k, ns = data
            advance(t)
            if carry[k] and st[k] == ns:
                a[ns] += 1; carry[k] = False
            reschedule(t)
    return gate, a

def predict(experiment, reps=100):
    N = int(experiment.get("stations", 200))
    a0 = np.zeros(N)
    for dep in experiment.get("sarn", []):
        if "from" in dep:
            a0[dep["from"]:dep["to"]] += dep["amount"]
        else:
            a0[dep["station"]] += dep["amount"]
    kivs = [(k["station"], k["direction"]) for k in experiment["kivs"]]
    T = float(experiment["duration"])
    gates = set(experiment.get("gates", []))
    rng = np.random.default_rng(12345)
    runs = [_simulate(N, a0, kivs, T, rng) for _ in range(reps)]
    rows = {}
    for gl, a in runs:
        cnt = {}
        for t, k, s, d in sorted(gl):
            g = s if d == 1 else (s - 1) % N
            if g not in gates: continue
            key = (k, g); n = cnt.get(key, 0); cnt[key] = n + 1
            rows.setdefault((k, g, n, d), []).append(t)
    gate_events = [[float(np.mean(v)), k, g, d] for (k, g, n, d), v in sorted(rows.items(), key=lambda z: (z[0][0], z[0][1], z[0][2])) if len(v) >= reps // 2]
    out = {"gate_events": gate_events}
    gauges = experiment.get("gauges")
    if gauges:
        gauge = []
        for tt in gauges["times"]:
            acc = np.zeros(N)
            for _ in range(reps):
                _, a2 = _simulate(N, a0, kivs, float(tt), rng)
                acc += a2
            for s in gauges["stations"]:
                gauge.append([float(tt), int(s), float(acc[s] / reps)])
        out["gauge"] = gauge
    return out
