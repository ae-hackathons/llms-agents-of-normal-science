import numpy as np, heapq
PMAX, KHALF, DIST, NMC = 0.0505, 1.0, 6, 60
def pact(a):
    return PMAX * a / (a + KHALF)
def dwell_factor(a):
    tau = (1.0 + 0.0355 * a) ** (-0.62)
    return tau / tau.mean()
def _run(N, sarn0, kivs, dur, gates, gst, gtimes, rng, stochastic):
    a = sarn0.copy()
    cur = [k["station"] for k in kivs]; dr = [k["direction"] for k in kivs]
    heap = [(0.0, 0, i) for i in range(len(kivs))]
    deposits = []
    heapq.heapify(heap)
    rows = []; gauge = []
    gi = 0
    while True:
        t_next = heap[0][0] if heap else np.inf
        if gi < len(gtimes) and gtimes[gi] <= t_next and gtimes[gi] <= dur:
            for s in gst: gauge.append((gtimes[gi], s, float(a[s])))
            gi += 1; continue
        if not heap: break
        t, typ, idx = heapq.heappop(heap)
        if t > dur: break
        if typ == 1:
            s, amt = deposits[idx]
            a[s] += amt
            continue
        i = idx
        c = cur[i]; d = dr[i]
        df = dwell_factor(a)
        t_out = t + df[c]
        g = c if d == 1 else (c - 1) % N
        if t_out <= dur and g in gates: rows.append([round(float(t_out), 6), i, g, d])
        if a[c] > 0:
            if stochastic:
                if rng.random() < pact(a[c]):
                    a[c] -= 1
                    deposits.append(((c + DIST*d) % N, 1.0))
                    heapq.heappush(heap, (t_out + DIST, 1, len(deposits)-1))
            else:
                m = pact(a[c])
                a[c] -= m
                deposits.append(((c + DIST*d) % N, m))
                heapq.heappush(heap, (t_out + DIST, 1, len(deposits)-1))
        cur[i] = (c + d) % N
        if t_out <= dur: heapq.heappush(heap, (t_out, 0, i))
    return rows, gauge, a

def predict(experiment):
    N = int(experiment["stations"])
    a0 = np.zeros(N)
    for d in experiment.get("sarn", []):
        if "station" in d: a0[d["station"]] += d["amount"]
        else: a0[d["from"]:d["to"]] += d["amount"]
    gates = set(experiment.get("gates", []))
    dur = float(experiment["duration"])
    kivs = experiment.get("kivs", [])
    g_spec = experiment.get("gauges", None)
    gst = list(g_spec["stations"]) if g_spec else []
    gtimes = sorted(float(t) for t in g_spec["times"]) if g_spec else []
    rng = np.random.default_rng(1)
    rows, _, _ = _run(N, a0, kivs, dur, gates, gst, gtimes, rng, False)
    out = {"gate_events": rows}
    if g_spec:
        acc = None
        for _ in range(NMC):
            _, gauge, _ = _run(N, a0, kivs, dur, gates, gst, gtimes, rng, True)
            vals = np.array([x[2] for x in gauge]) if gauge else np.zeros(0)
            acc = vals if acc is None else acc + vals
        mean = acc / NMC
        out["gauge"] = [[g[0], g[1], float(v)] for g, v in zip(gauge, mean)]
    return out
