import heapq
C = 33.05
P = 0.6965
def _g(s):
    return (1.0 + max(s, 0.0) / C) ** P
def _ig(s):
    return 1.0 / _g(s)
def _q(s):
    if s <= 0:
        return 0.0
    if s < 1.0:
        return 0.025 * s
    return 0.05 * s / (s + 1.0)
def predict(experiment):
    n = int(experiment.get("stations") or 200)
    s = [0.0] * n
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s[int(dep["station"]) % n] += float(dep.get("amount", 0.0))
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep.get("amount", 0.0))
            for i in range(a, b):
                s[i % n] += amt
    sum_inv = sum(_ig(x) for x in s)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    kivs = experiment.get("kivs") or []
    nk = len(kivs)
    pos = []; direc = []
    for kv in kivs:
        pos.append(int(kv["station"]) % n); direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
    carried = [[] for _ in range(nk)]
    pending = [None] * nk
    hop_start = [0.0] * nk; hop_dur = [0.0] * nk; next_arr = [0.0] * nk; prog = [0.0] * nk
    version = [0] * nk; started = [False] * nk
    events = []; gauge_rows = []
    gauges = experiment.get("gauges") or {}
    gtimes = sorted(float(x) for x in (gauges.get("times") or []))
    gstations = [int(x) for x in (gauges.get("stations") or [])]
    gi = 0; heap = []; seq = [0]
    def snapshot(tm):
        for st in gstations:
            gauge_rows.append([float(tm), st, float(s[st % n])])
    def set_s(idx, newval):
        nonlocal sum_inv
        old = s[idx]
        if newval != old:
            sum_inv += _ig(newval) - _ig(old); s[idx] = newval
    def recalc_all(t, exclude=None):
        for j in range(nk):
            if j == exclude or not started[j]:
                continue
            if t < next_arr[j] and hop_dur[j] > 0 and t >= hop_start[j]:
                pfrac = prog[j] + (t - hop_start[j]) / hop_dur[j]
                if pfrac < 0:
                    pfrac = 0.0
                if pfrac >= 1:
                    continue
                mean_inv = sum_inv / n if n else 1.0
                nd = _ig(s[pos[j]]) / mean_inv if mean_inv else 1.0
                prog[j] = pfrac; hop_start[j] = t; hop_dur[j] = nd; next_arr[j] = t + (1.0 - pfrac) * nd
                version[j] += 1
                heapq.heappush(heap, (next_arr[j], seq[0], j, version[j])); seq[0] += 1
    for i in range(nk):
        heapq.heappush(heap, (0.0, seq[0], i, 0)); seq[0] += 1
    while heap:
        t, _, i, ver = heapq.heappop(heap)
        if ver != version[i]:
            continue
        while gi < len(gtimes) and gtimes[gi] < t:
            snapshot(gtimes[gi]); gi += 1
        if t > duration:
            while gi < len(gtimes) and gtimes[gi] <= duration:
                snapshot(gtimes[gi]); gi += 1
            break
        p = pos[i]; d = direc[i]
        if started[i]:
            gate = p if d == 1 else (p - 1) % n
            if gate in gates:
                events.append([t, i, gate, d])
            if pending[i] is not None:
                pst, pamt = pending[i]; pending[i] = None
                if pamt:
                    set_s(pst, max(0.0, s[pst] - pamt)); recalc_all(t, exclude=i)
            pos[i] = (p + d) % n; p = pos[i]
        else:
            started[i] = True
        mean_inv = sum_inv / n if n else 1.0
        hop = _ig(s[p]) / mean_inv if mean_inv else 1.0
        hop_start[i] = t; hop_dur[i] = hop; prog[i] = 0.0; next_arr[i] = t + hop
        drop_amt = 0.0; new_carried = []
        for ds, amt in carried[i]:
            if ds == p:
                drop_amt += amt
            else:
                new_carried.append([ds, amt])
        carried[i] = new_carried
        if drop_amt > 0:
            set_s(p, s[p] + drop_amt); recalc_all(t, exclude=i)
        carry_mass = sum(amt for _, amt in carried[i]); pickup = 0.0
        if s[p] > 0:
            pickup = _q(s[p]) * max(0.0, 1.0 - min(carry_mass, 1.0)); pickup = max(0.0, min(pickup, s[p]))
        if pickup > 0:
            carried[i].append([(p + 6 * d) % n, pickup]); pending[i] = (p, pickup)
        if next_arr[i] <= duration:
            version[i] += 1
            heapq.heappush(heap, (next_arr[i], seq[0], i, version[i])); seq[0] += 1
        while gi < len(gtimes) and gtimes[gi] == t:
            snapshot(gtimes[gi]); gi += 1
    while gi < len(gtimes):
        snapshot(gtimes[gi]); gi += 1
    events.sort(key=lambda e: (e[0], e[1])); gauge_rows.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    if gauge_rows:
        out["gauge"] = gauge_rows
    return out
