import numpy as np
import heapq

PINF = 0.050
S0 = 1.0
SHIFT = 6
NREAL = 400

def _g_scalar(s):
    return 1.0/(1.0+float(s)/50.0)

def _setup(experiment, N):
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[int(dep["station"]) % N] += float(dep["amount"])
        elif "from" in dep:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep["amount"])
            for k in range(a, b):
                sarn[k % N] += amt
    return sarn

def _onereal(sarn0, kivs, gate_set, dur, N, gbar, rng, gstations, gtimes):
    sarn = sarn0.astype(float).copy()
    events_out = []
    ts = sorted(gtimes)
    snaps = {}
    def snap_until(t):
        for tt in ts:
            if tt not in snaps and t >= tt - 1e-9:
                snaps[tt] = sarn[gstations].copy() if len(gstations) else np.array([])
    snap_until(0.0)
    dep_heap = []
    kiv_heap = []
    for ki, kv in enumerate(kivs):
        j = int(kv["station"]) % N
        direction = 1 if int(kv.get("direction", 1)) > 0 else -1
        heapq.heappush(kiv_heap, (0.0 + _g_scalar(sarn[j % N]) / gbar, int(ki), int(j), int(direction)))
    while kiv_heap or dep_heap:
        tk = kiv_heap[0][0] if kiv_heap else 1e18
        td = dep_heap[0][0] if dep_heap else 1e18
        te = min(tk, td)
        if te > dur + 1e-9:
            break
        snap_until(te)
        while dep_heap and dep_heap[0][0] <= te + 1e-9:
            tt, ss, aa = heapq.heappop(dep_heap)
            if tt <= dur + 1e-9:
                sarn[ss % N] += aa
        if kiv_heap and kiv_heap[0][0] <= te + 1e-9:
            tdep, ki, j, direction = heapq.heappop(kiv_heap)
            gate = j if direction > 0 else (j - 1) % N
            if gate in gate_set:
                events_out.append([round(float(tdep), 5), int(ki), int(gate), int(direction)])
            sl = sarn[j % N]
            if sl >= 1e-9:
                p = PINF * min(1.0, sl) / (min(1.0, sl) + S0)
                if rng.random() < p:
                    amt = 1.0 if sl >= 1.0 else sl
                    sarn[j % N] -= amt
                    dest = (j + SHIFT * direction) % N
                    arr = tdep + SHIFT / gbar
                    heapq.heappush(dep_heap, (arr, int(dest), float(amt)))
            jn = (j + direction) % N
            tnext = tdep + _g_scalar(sarn[jn % N]) / gbar
            heapq.heappush(kiv_heap, (tnext, ki, int(jn), int(direction)))
    snap_until(1e18)
    for tt in ts:
        if tt not in snaps:
            snaps[tt] = (sarn[gstations].copy() if len(gstations) else np.array([]))
    return events_out, snaps

def predict(experiment):
    N = int(experiment.get("stations") or 200)
    dur = float(experiment.get("duration", 200))
    sarn0 = _setup(experiment, N)
    kivs = experiment.get("kivs", []) or []
    gate_set = set(int(g) for g in (experiment.get("gates", []) or []))
    gbar = float((1.0 / (1.0 + sarn0 / 50.0)).mean()) if N > 0 else 1.0
    if not np.isfinite(gbar) or gbar <= 0:
        gbar = 1.0
    gauges = experiment.get("gauges") or {}
    gstations = [int(x) for x in gauges.get("stations", [])] if gauges else []
    gtimes = [float(x) for x in gauges.get("times", [])] if gauges else []
    rng = np.random.default_rng(12345)
    gsum = {tt: np.zeros(len(gstations)) for tt in gtimes}
    ev0 = None
    for r in range(NREAL):
        ev, snaps = _onereal(sarn0, kivs, gate_set, dur, N, gbar, rng, gstations, gtimes)
        if r == 0:
            ev0 = ev
        for tt in gtimes:
            gsum[tt] += snaps.get(tt, np.zeros(len(gstations)))
    grows = []
    for t in gtimes:
        vals = gsum[t] / float(NREAL)
        for idx, st in enumerate(gstations):
            grows.append([float(t), int(st), float(vals[idx])])
    return {"gate_events": ev0 or [], "gauge": grows}
