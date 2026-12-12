import heapq

def predict(experiment):
    N = int(experiment.get("stations", 64))
    PMAX, K = 0.05, 1.0
    DEST = 6
    BEAT_SCALE = 0.03035; EXP = -0.694
    def p_of(a):
        return PMAX * a / (a + K) if a > 0 else 0.0
    def s_of(a):
        return (1.0 + BEAT_SCALE * a) ** EXP
    X = [0.0] * N
    for d in experiment.get("sarn", []):
        if "station" in d:
            X[int(d["station"]) % N] += float(d["amount"])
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
            gauge_rows.append([t, int(s), X[int(s) % N]])
    heap = []
    for k, kv in enumerate(kivs):
        heapq.heappush(heap, (0.0, k, int(kv["station"]) % N, int(kv["direction"]), [], -1))
    gi = 0
    while heap:
        t, k, pos, d, carry, prev = heapq.heappop(heap)
        if t > duration:
            break
        while gi < len(gtimes) and gtimes[gi] < t:
            snapshot(gtimes[gi]); gi += 1
        if prev != -1:
            gate = prev if d == 1 else (prev - 1) % N
            if gate in gates:
                gate_rows.append([t, k, gate, d])
        new_carry = []
        for dest, amt, steps in carry:
            if dest == pos and steps >= DEST:
                X[pos] += amt
                tot += (s_of(X[pos]) - s_of(X[pos] - amt))
            else:
                new_carry.append([dest, amt, steps])
        carry = new_carry
        a = X[pos]
        mv = p_of(a) * min(a, 1.0)
        if mv > 0:
            X[pos] -= mv
            tot += (s_of(X[pos]) - s_of(a))
            carry.append([(pos + d * DEST) % N, mv, 0])
        for c in carry:
            c[2] += 1
        mean_s = 1.0 + tot / N
        tau = s_of(X[pos]) / mean_s
        heapq.heappush(heap, (t + tau, k, (pos + d) % N, d, carry, pos))
    while gi < len(gtimes):
        snapshot(gtimes[gi]); gi += 1
    out = {"gate_events": gate_rows}
    if gst:
        out["gauge"] = gauge_rows
    return out
