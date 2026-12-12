import heapq

def predict(experiment):
    N = int(experiment.get("stations", 64))
    PMAX, K = 0.05, 1.0          # per-passage loss law p(A) = PMAX*A/(A+K)
    DEST = 6                     # destination station i + 6*d (mod N)
    BEAT_SCALE = 0.03035; EXP = -0.694
    def p_of(a):
        return PMAX * a / (a + K) if a > 0 else 0.0
    def s_of(a):
        return (1.0 + BEAT_SCALE * a) ** EXP
    X = [0.0] * N
    for d in experiment.get("sarn", []):
        if "station" in d:
            X[d["station"] % N] += float(d["amount"])
        else:
            for s in range(int(d["from"]), int(d["to"])):
                X[s % N] += float(d["amount"])
    S = [s_of(x) for x in X]
    tot = sum(S) - N
    duration = float(experiment["duration"])
    gates = set(experiment.get("gates", []))
    kivs = experiment.get("kivs", [])
    gauge_req = experiment.get("gauges", {}) or {}
    gst = gauge_req.get("stations", []); gtimes = sorted(gauge_req.get("times", []))
    gauge_rows, gate_rows = [], []
    def snapshot(t):
        for s in gst:
            gauge_rows.append([t, s, X[s % N]])
    heap = []
    for k, kv in enumerate(kivs):
        heapq.heappush(heap, (0.0, k, int(kv["station"]) % N, int(kv["direction"])))
    gi = 0
    while heap:
        t, k, pos, d = heapq.heappop(heap)
        if t > duration:
            break
        while gi < len(gtimes) and gtimes[gi] < t:
            snapshot(gtimes[gi]); gi += 1
        gate = pos if d == 1 else (pos - 1) % N
        if gate in gates:
            gate_rows.append([t, k, gate, d])
        a = X[pos]
        mv = p_of(a) * min(a, 1.0)
        if mv > 0:
            dst = (pos + d * DEST) % N
            X[pos] -= mv; X[dst] += mv
            tot += (s_of(X[pos]) - s_of(a))
            tot += (s_of(X[dst]) - s_of(X[dst] - mv))
        mean_s = 1.0 + tot / N
        tau = s_of(X[pos]) / mean_s
        heapq.heappush(heap, (t + tau, k, (pos + d) % N, d))
    while gi < len(gtimes):
        snapshot(gtimes[gi]); gi += 1
    out = {"gate_events": gate_rows}
    if gst:
        out["gauge"] = gauge_rows
    return out
