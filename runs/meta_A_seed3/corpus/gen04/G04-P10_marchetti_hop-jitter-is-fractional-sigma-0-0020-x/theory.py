import heapq, math
C = 33.05
P = 0.6965
REL_JITTER = 0.002
def _ig(s):
    return (1.0 + max(s, 0.0) / C) ** (-P)
def _q(s):
    if s <= 0:
        return 0.0
    return 0.025 * s if s < 1.0 else 0.05 * s / (s + 1.0)
def _phi(z):
    if z > 8: return 1.0
    if z < -8: return 0.0
    return 0.5 * (1.0 + math.erf(z / 1.4142135623730951))
def predict(experiment):
    n = int(experiment.get("stations") or 200)
    if n <= 0:
        n = 200
    dist = {}
    sum_a = float(n) * _ig(0.0)
    def get_dist(st):
        return dist.get(st) or {0: 1.0}
    def get_mean(st):
        d = get_dist(st)
        return sum(s * p for s, p in d.items())
    def get_a(st):
        d = get_dist(st)
        return sum(p * _ig(s) for s, p in d.items())
    def replace_dist(st, nd):
        nonlocal sum_a
        old_a = get_a(st)
        nd = {s: p for s, p in nd.items() if p > 1e-15}
        if not nd:
            nd = {0: 1.0}
        tot = sum(nd.values())
        if tot > 0:
            nd = {s: p / tot for s, p in nd.items()}
        dist[st] = nd
        sum_a += get_a(st) - old_a
    def add_deposit(st, amt):
        if amt == 0.0:
            return
        lo = int(math.floor(amt)); frac = amt - lo
        dd = {lo: 1.0 - frac, lo + 1: frac} if frac > 1e-12 else {lo: 1.0}
        cur = get_dist(st)
        nd = {}
        for s, p in cur.items():
            for ds, dp in dd.items():
                nd[s + ds] = nd.get(s + ds, 0.0) + p * dp
        replace_dist(st, nd)
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            add_deposit(int(dep["station"]) % n, float(dep.get("amount", 0.0)))
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for i in range(int(dep["from"]), int(dep["to"])):
                add_deposit(i % n, amt)
    init_mean = {st: float(get_mean(st)) for st in range(n)}
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    nk = len(kivs)
    pos = []; direc = []
    for kv in kivs:
        pos.append(int(kv["station"]) % n)
        direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
    events = []
    batches = {}
    batch_order = []
    drops = []
    gauges = experiment.get("gauges") or {}
    gtimes = sorted(set(float(x) for x in (gauges.get("times") or [])))
    gstations = [int(x) for x in (gauges.get("stations") or [])]
    started = [False] * nk
    hop_start = [0.0] * nk; hop_dur = [0.0] * nk; prog = [0.0] * nk; next_arr = [0.0] * nk
    version = [0] * nk
    blocks = [[] for _ in range(nk)]
    pending = [-1] * nk
    cumvar = [0.0] * nk
    heap = []; seq = [0]
    def push(t, pri, kind, i, aux=0.0):
        heapq.heappush(heap, (t, pri, seq[0], kind, i, aux)); seq[0] += 1
    def rescale_all(t):
        mean_a = sum_a / n if n else 1.0
        if not mean_a:
            return
        for j in range(nk):
            if not started[j] or hop_dur[j] <= 0 or t < hop_start[j] or t >= next_arr[j]:
                continue
            f = prog[j] + (t - hop_start[j]) / hop_dur[j]
            if f < 0.0: f = 0.0
            if f >= 1.0: continue
            nd = get_a(pos[j]) / mean_a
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
        while heap and abs(heap[0][0] - t) <= 1e-12:
            tt, pri, _, kind, i, aux = heapq.heappop(heap)
            if tt > duration:
                continue
            if kind == "drop":
                if started[i] and aux > 0:
                    dst = pos[i]
                    cur = get_dist(dst)
                    nd = {}
                    for s, p in cur.items():
                        nd[s] = nd.get(s, 0.0) + p * (1.0 - aux)
                        nd[s + 1] = nd.get(s + 1, 0.0) + p * aux
                    replace_dist(dst, nd); rescale_all(tt)
                    elapsed = 0.0
                    if started[i] and hop_dur[i] > 0:
                        elapsed = prog[i] * hop_dur[i] + (tt - hop_start[i])
                        if elapsed < 0: elapsed = 0.0
                        if elapsed > hop_dur[i]: elapsed = hop_dur[i]
                    sig_d = math.sqrt(cumvar[i] + (REL_JITTER * elapsed) ** 2)
                    drops.append((tt, dst, float(aux), float(sig_d)))
                continue
            if int(aux) != version[i]:
                continue
            d = direc[i]
            if started[i] and pending[i] >= 0:
                cumvar[i] += (REL_JITTER * hop_dur[i]) ** 2
                p_dep = pending[i]
                blocks[i] = [b for b in blocks[i] if b[0] > tt + 1e-9]
                carry_mass = sum(amt for _, amt in blocks[i])
                factor = 1.0 - carry_mass if carry_mass < 1.0 else 0.0
                if factor < 0: factor = 0.0
                if factor > 1.0: factor = 1.0
                key = (round(tt, 9), p_dep)
                if key not in batches:
                    batches[key] = {"time": tt, "station": p_dep, "factors": [], "vars": [], "D_before": dict(get_dist(p_dep))}
                    batch_order.append(key)
                batches[key]["factors"].append(float(factor))
                batches[key]["vars"].append(float(cumvar[i]))
                if factor > 0:
                    cur = get_dist(p_dep)
                    eq = sum(p * _q(s) for s, p in cur.items())
                    pickup = factor * eq
                    if pickup > 0:
                        nd = {}
                        for s, p in cur.items():
                            ps = factor * _q(s)
                            if s > 0 and ps > 0:
                                nd[s] = nd.get(s, 0.0) + p * (1.0 - ps)
                                nd[s - 1] = nd.get(s - 1, 0.0) + p * ps
                            else:
                                nd[s] = nd.get(s, 0.0) + p
                        replace_dist(p_dep, nd); rescale_all(tt)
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
            p = pos[i]; mean_a = sum_a / n if n else 1.0
            hop = (get_a(p) / mean_a) if mean_a else 1.0
            hop_start[i] = tt; hop_dur[i] = hop; prog[i] = 0.0; next_arr[i] = tt + hop; pending[i] = p
            if next_arr[i] <= duration:
                version[i] += 1
                push(next_arr[i], 1, "arr", i, float(version[i]))
    batch_L = {}
    for key in batch_order:
        b = batches[key]
        cur = dict(b["D_before"])
        L = [0.0]
        for factor in b["factors"]:
            if factor > 0:
                pickup = factor * sum(p * _q(s) for s, p in cur.items())
                nd = {}
                for s, p in cur.items():
                    ps = factor * _q(s)
                    if s > 0 and ps > 0:
                        nd[s] = nd.get(s, 0.0) + p * (1.0 - ps)
                        nd[s - 1] = nd.get(s - 1, 0.0) + p * ps
                    else:
                        nd[s] = nd.get(s, 0.0) + p
                tot = sum(nd.values())
                cur = {s: p / tot for s, p in nd.items()} if tot > 0 else {0: 1.0}
            else:
                pickup = 0.0
            L.append(L[-1] + pickup)
        batch_L[key] = L
    gauge_rows = []
    for tm in gtimes:
        for st in gstations:
            stm = st % n
            v = float(init_mean.get(stm, 0.0))
            for key in batch_order:
                b = batches[key]
                if b["station"] != stm:
                    continue
                L = batch_L[key]
                m = len(L) - 1
                if m == 0:
                    continue
                _vars = b.get("vars") or []
                sig_b = math.sqrt(sum(_vars) / len(_vars)) if _vars else 0.00205
                p_seen = _phi((tm - b["time"]) / sig_b) if sig_b > 0 else (1.0 if tm >= b["time"] else 0.0)
                if p_seen <= 0.0:
                    continue
                if p_seen >= 1.0:
                    v -= L[m]
                elif m == 1:
                    v -= L[1] * p_seen
                else:
                    expL = 0.0
                    q_ = 1.0 - p_seen
                    for k in range(m + 1):
                        if L[k] == 0.0:
                            continue
                        pmf = math.comb(m, k) * (p_seen ** k) * (q_ ** (m - k))
                        expL += pmf * L[k]
                    v -= expL
            for (ct, cst, delta, sig_d) in drops:
                if cst == stm:
                    v += delta * _phi((tm - ct) / sig_d) if sig_d > 0 else delta * (1.0 if tm >= ct else 0.0)
            gauge_rows.append([float(tm), st, float(v)])
    events.sort(key=lambda e: (e[0], e[1])); gauge_rows.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
