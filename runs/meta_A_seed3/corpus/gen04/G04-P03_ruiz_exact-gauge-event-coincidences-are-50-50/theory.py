import heapq
C = 33.05
P = 0.6965
def _ig(s):
    return (1.0 + max(s, 0.0) / C) ** (-P)
def _q(s):
    if s <= 0:
        return 0.0
    return 0.025 * s if s < 1.0 else 0.05 * s / (s + 1.0)
def predict(experiment):
    n = int(experiment.get("stations") or 200)
    if n <= 0:
        n = 200
    s = {}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            st = int(dep["station"]) % n
            s[st] = s.get(st, 0.0) + float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for i in range(int(dep["from"]), int(dep["to"])):
                st = i % n
                s[st] = s.get(st, 0.0) + amt
    s = {k: v for k, v in s.items() if v != 0.0}
    sum_inv = float(n - len(s)) + sum(_ig(v) for v in s.values())
    def get_s(st):
        return s.get(st, 0.0)
    def set_s(st, val):
        nonlocal sum_inv
        old = get_s(st)
        if val != old:
            sum_inv += _ig(val) - _ig(old)
            if val == 0.0:
                s.pop(st, None)
            else:
                s[st] = val
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    nk = len(kivs)
    pos = []; direc = []
    for kv in kivs:
        pos.append(int(kv["station"]) % n)
        direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
    events = []; gauge_rows = []
    gauges = experiment.get("gauges") or {}
    gtimes = sorted(set(float(x) for x in (gauges.get("times") or [])))
    gstations = [int(x) for x in (gauges.get("stations") or [])]
    gi = [0]
    def snapshot(tm, override=None):
        for st in gstations:
            v = override[st % n] if override is not None else float(get_s(st % n))
            gauge_rows.append([float(tm), st, float(v)])
    def snap_before(t):
        while gi[0] < len(gtimes) and gtimes[gi[0]] < t - 1e-12:
            snapshot(gtimes[gi[0]]); gi[0] += 1
    started = [False] * nk
    hop_start = [0.0] * nk; hop_dur = [0.0] * nk; prog = [0.0] * nk; next_arr = [0.0] * nk
    version = [0] * nk
    blocks = [[] for _ in range(nk)]
    pending = [-1] * nk
    heap = []; seq = [0]
    def push(t, pri, kind, i, aux=0.0):
        heapq.heappush(heap, (t, pri, seq[0], kind, i, aux)); seq[0] += 1
    def rescale_all(t):
        mean_inv = sum_inv / n if n else 1.0
        if not mean_inv:
            return
        for j in range(nk):
            if not started[j] or hop_dur[j] <= 0 or t < hop_start[j] or t >= next_arr[j]:
                continue
            f = prog[j] + (t - hop_start[j]) / hop_dur[j]
            if f < 0.0: f = 0.0
            if f >= 1.0: continue
            nd = _ig(get_s(pos[j])) / mean_inv
            if nd == hop_dur[j]: continue
            prog[j] = f; hop_start[j] = t; hop_dur[j] = nd; next_arr[j] = t + (1.0 - f) * nd
            version[j] += 1
            push(next_arr[j], 1, "arr", j, float(version[j]))
    for i in range(nk):
        push(0.0, 1, "arr", i, 0.0)
    while heap:
        t = heap[0][0]
        if t > duration:
            break
        snap_before(t)
        pre = None
        if gi[0] < len(gtimes) and abs(gtimes[gi[0]] - t) <= 1e-12:
            pre = {st % n: float(get_s(st % n)) for st in gstations}
        while heap and abs(heap[0][0] - t) <= 1e-12:
            tt, pri, _, kind, i, aux = heapq.heappop(heap)
            if tt > duration:
                continue
            if kind == "drop":
                if started[i]:
                    dst = pos[i]; set_s(dst, get_s(dst) + aux); rescale_all(tt)
                continue
            if int(aux) != version[i]:
                continue
            d = direc[i]
            if started[i] and pending[i] >= 0:
                p_dep = pending[i]; sp = get_s(p_dep); pickup = 0.0
                if sp > 0:
                    blocks[i] = [b for b in blocks[i] if b[0] > tt + 1e-9]
                    carry_mass = sum(amt for _, amt in blocks[i])
                    if carry_mass < 1.0:
                        pickup = _q(sp) * max(0.0, 1.0 - min(carry_mass, 1.0))
                        pickup = max(0.0, min(pickup, sp))
                if pickup > 0:
                    set_s(p_dep, max(0.0, sp - pickup)); rescale_all(tt)
                    td = tt + 5.5; blocks[i].append([td, pickup])
                    if td <= duration:
                        push(td, 0, "drop", i, pickup)
                pending[i] = -1
            if started[i]:
                gate = pos[i] if d == 1 else (pos[i] - 1) % n
                if gate in gates:
                    events.append([tt, i, gate, d])
                pos[i] = (pos[i] + d) % n
            else:
                started[i] = True
            p = pos[i]; mean_inv = sum_inv / n if n else 1.0
            hop = (_ig(get_s(p)) / mean_inv) if mean_inv else 1.0
            hop_start[i] = tt; hop_dur[i] = hop; prog[i] = 0.0; next_arr[i] = tt + hop; pending[i] = p
            if next_arr[i] <= duration:
                version[i] += 1
                push(next_arr[i], 1, "arr", i, float(version[i]))
        if pre is not None:
            avg = {st: 0.5 * (pre[st] + float(get_s(st))) for st in pre}
            snapshot(gtimes[gi[0]], override=avg); gi[0] += 1
    while gi[0] < len(gtimes):
        snapshot(gtimes[gi[0]]); gi[0] += 1
    events.sort(key=lambda e: (e[0], e[1])); gauge_rows.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
