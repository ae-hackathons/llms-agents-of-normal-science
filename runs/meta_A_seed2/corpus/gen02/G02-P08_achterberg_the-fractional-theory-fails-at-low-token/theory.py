import heapq, random

def _g(s):
    return (1.0 + 0.03 * s) ** -0.7 if s > 0 else 1.0

def _frac_predict(experiment, N, sarn_amt, gates, duration, kv_list, gauge_times, gauge_stations):
    # fallback fractional theory (G02-P07) for very large requests
    sarn = {st: float(a) for st, a in sarn_amt.items() if a > 0}
    cur = [kv[0] % N for kv in kv_list]; direc = [kv[1] for kv in kv_list]
    frac = [0.0]*len(cur); K = len(cur)
    gauge_rows = []
    def mean_g():
        if not sarn: return 1.0
        return ((N - len(sarn)) + sum(_g(v) for v in sarn.values())) / N
    arrivals = []; events = []
    if K == 0:
        for t in gauge_times:
            for st in gauge_stations: gauge_rows.append([float(t), st, float(sarn.get(st % N, 0.0))])
        return {"gate_events": [], "gauge": gauge_rows}
    t = 0.0; gi = 0; eps = 1e-9; guard = 0
    while t < duration - eps and guard < 5000000:
        guard += 1; mg = mean_g(); next_t = duration; dvals = [0.0]*K
        for i in range(K):
            d = _g(sarn.get(cur[i], 0.0)) / mg; dvals[i] = d
            te = t + (1.0 - frac[i]) * d
            if te < next_t: next_t = te
        if arrivals and arrivals[0][0] < next_t: next_t = arrivals[0][0]
        if gi < len(gauge_times) and gauge_times[gi] < next_t: next_t = gauge_times[gi]
        if next_t > duration: next_t = duration
        dt = next_t - t
        if dt > eps:
            for i in range(K):
                frac[i] += dt / dvals[i]
                if frac[i] > 1.0: frac[i] = 1.0
            t = next_t
        while arrivals and arrivals[0][0] <= t + 1e-9:
            _, carrier, amt = heapq.heappop(arrivals); st = cur[carrier]; sarn[st] = sarn.get(st, 0.0) + amt
        while gi < len(gauge_times) and gauge_times[gi] <= t + 1e-9:
            for st in gauge_stations: gauge_rows.append([float(gauge_times[gi]), st, float(sarn.get(st % N, 0.0))])
            gi += 1
        if t >= duration - eps: break
        for i in range(K):
            if frac[i] >= 1.0 - 1e-9:
                gate = cur[i] if direc[i] == 1 else (cur[i] - 1) % N
                if gate in gates: events.append([float(t), i, gate, direc[i]])
                amt = sarn.get(cur[i], 0.0)
                if amt > 1e-12:
                    fl = int(amt); fr = amt - fl
                    def q(k): return 0.05 * k / (k + 1.0) if k > 0 else 0.0
                    move = q(fl) if fr < 1e-12 else (1.0 - fr) * q(fl) + fr * q(fl + 1)
                    if move > amt: move = amt
                    if move > 0:
                        sarn[cur[i]] = amt - move
                        if sarn[cur[i]] <= 1e-12: del sarn[cur[i]]
                        heapq.heappush(arrivals, (t + 5.50, i, move))
                cur[i] = (cur[i] + direc[i]) % N; frac[i] = 0.0
    while gi < len(gauge_times):
        for st in gauge_stations: gauge_rows.append([float(gauge_times[gi]), st, float(sarn.get(st % N, 0.0))])
        gi += 1
    events.sort(key=lambda x: (x[0], x[1]))
    return {"gate_events": events, "gauge": gauge_rows}

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        return {"gate_events": []}
    raw = experiment.get("sarn") or []
    amt = {}
    items = [{"station": int(k), "amount": float(v)} for k, v in raw.items()] if isinstance(raw, dict) else raw
    for e in items:
        if not isinstance(e, dict):
            continue
        a = float(e.get("amount", 0.0))
        if "station" in e:
            st = int(e["station"]) % N; amt[st] = amt.get(st, 0.0) + a
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                s = st % N; amt[s] = amt.get(s, 0.0) + a
    gates = set(int(x) for x in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    kv_raw = experiment.get("kivs") or []
    kv_list = []
    for kv in kv_raw:
        if isinstance(kv, dict):
            kv_list.append((int(kv.get("station", 0)) % N, 1 if int(kv.get("direction", 1)) >= 0 else -1))
        else:
            kv_list.append((int(kv[0]) % N, 1 if int(kv[1]) >= 0 else -1))
    K = len(kv_list)
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or [])) if isinstance(gauges, dict) else []
    gauge_stations = [int(s) % N for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    if K == 0:
        return _frac_predict(experiment, N, amt, gates, duration, kv_list, gauge_times, gauge_stations)
    # choose replicas by work estimate
    traversals = K * max(duration, 1.0)
    if traversals <= 400:
        R = 3000
    elif traversals <= 2000:
        R = 2000
    elif traversals <= 8000:
        R = 800
    elif traversals <= 30000:
        R = 300
    elif traversals <= 120000:
        R = 80
    elif traversals <= 400000:
        R = 20
    else:
        return _frac_predict(experiment, N, amt, gates, duration, kv_list, gauge_times, gauge_stations)
    rng = random.Random(12345)
    gate_sum = {}   # (kiv,gate,occ) -> [sum,count]
    gauge_sum = {}  # (time,station) -> [sum,count]
    gate_occ = {}   # per replica handled inside via dict local? use counters reset per replica
    eps = 1e-9
    for rep in range(R):
        # stochastic rounding per station
        sarn = {}
        sum_g = float(N)
        for st, a in amt.items():
            if a <= 0: continue
            base = int(a); fr = a - base
            k = base + (1 if (fr > 0 and rng.random() < fr) else 0)
            if k > 0:
                sarn[st] = k; sum_g += _g(k) - 1.0
        mean_g = sum_g / N
        cur = [kv[0] for kv in kv_list]; direc = [kv[1] for kv in kv_list]
        frac = [0.0]*K; D = [0.0]*K; exit_t = [0.0]*K; upd_t = [0.0]*K
        for i in range(K):
            D[i] = _g(sarn.get(cur[i], 0)) / mean_g; exit_t[i] = D[i]
        arrivals = []
        last_speed_t = 0.0
        occ = {}
        gi = 0
        # helper inline as local function with closure over lists
        def speed_update(t):
            nonlocal mean_g
            mean_g = sum_g / N
            for i in range(K):
                dt = t - upd_t[i]
                if dt > 0:
                    frac[i] += dt / D[i]
                    if frac[i] > 1.0: frac[i] = 1.0
                upd_t[i] = t
                D[i] = _g(sarn.get(cur[i], 0)) / mean_g
                exit_t[i] = t + (1.0 - frac[i]) * D[i]
            return t
        # main loop
        guard = 0
        while True:
            guard += 1
            if guard > 2000000: break
            next_t = duration
            if exit_t:
                m = min(exit_t)
                if m < next_t: next_t = m
            if arrivals and arrivals[0][0] < next_t: next_t = arrivals[0][0]
            if gi < len(gauge_times) and gauge_times[gi] < next_t: next_t = gauge_times[gi]
            if next_t > duration:
                next_t = duration
                # process any arrivals/gauges at duration then stop
                # fallthrough with t=duration and break after processing arrivals/gauges at <=duration
                t = duration
                # arrivals at <=duration
                changed = False
                while arrivals and arrivals[0][0] <= t + eps:
                    _, carrier = heapq.heappop(arrivals)
                    st = cur[carrier]; old = sarn.get(st, 0); new = old + 1
                    sarn[st] = new; sum_g += _g(new) - _g(old); changed = True
                if changed:
                    last_speed_t = speed_update(t)
                while gi < len(gauge_times) and gauge_times[gi] <= t + eps:
                    for st in gauge_stations:
                        key = (gauge_times[gi], st); rec = gauge_sum.get(key)
                        if rec is None: gauge_sum[key] = [float(sarn.get(st, 0)), 1]
                        else: rec[0] += float(sarn.get(st, 0)); rec[1] += 1
                    gi += 1
                break
            t = next_t
            # arrivals at t
            changed = False
            while arrivals and arrivals[0][0] <= t + eps:
                _, carrier = heapq.heappop(arrivals)
                st = cur[carrier]; old = sarn.get(st, 0); new = old + 1
                sarn[st] = new; sum_g += _g(new) - _g(old); changed = True
            if changed:
                last_speed_t = speed_update(t)
            # gauges at t (before exits, as in fractional theory)
            while gi < len(gauge_times) and gauge_times[gi] <= t + eps:
                for st in gauge_stations:
                    key = (gauge_times[gi], st); rec = gauge_sum.get(key)
                    if rec is None: gauge_sum[key] = [float(sarn.get(st, 0)), 1]
                    else: rec[0] += float(sarn.get(st, 0)); rec[1] += 1
                gi += 1
            if t >= duration - eps:
                break
            # exits at t
            due = [i for i in range(K) if exit_t[i] <= t + eps]
            if due:
                changed_exit = False
                for i in due:
                    gate = cur[i] if direc[i] == 1 else (cur[i] - 1) % N
                    if gate in gates:
                        key = (i, gate, occ.get((i, gate), 0)); occ[(i, gate)] = occ.get((i, gate), 0) + 1
                        rec = gate_sum.get(key)
                        if rec is None: gate_sum[key] = [float(t), 1]
                        else: rec[0] += float(t); rec[1] += 1
                    k = sarn.get(cur[i], 0)
                    if k > 0:
                        q = 0.05 * k / (k + 1.0)
                        if rng.random() < q:
                            new = k - 1
                            if new > 0: sarn[cur[i]] = new
                            else: del sarn[cur[i]]
                            sum_g += _g(new) - _g(k); changed_exit = True
                            heapq.heappush(arrivals, (t + 5.50, i))
                    cur[i] = (cur[i] + direc[i]) % N; frac[i] = 0.0; upd_t[i] = t
                    # temporary exit; will be recomputed in speed_update if changed, else set now
                    mean_g_tmp = sum_g / N
                    D[i] = _g(sarn.get(cur[i], 0)) / mean_g_tmp; exit_t[i] = t + D[i]
                if changed_exit:
                    last_speed_t = speed_update(t)
            # loop; if next_t was at duration with only exits, loop will handle
            if t >= duration - eps:
                break
    gate_events = []
    for (i, gate, o), (s, c) in gate_sum.items():
        gate_events.append([s / c, i, gate, 1 if c else 1])
    # direction needs retrieval: recompute from kv_list
    for ev in gate_events:
        ev[3] = kv_list[ev[1]][1]
    gate_events.sort(key=lambda x: (x[0], x[1]))
    gauge_rows = []
    for (tm, st), (s, c) in gauge_sum.items():
        gauge_rows.append([float(tm), st, s / c])
    gauge_rows.sort(key=lambda x: (x[0], x[1]))
    return {"gate_events": gate_events, "gauge": gauge_rows}
