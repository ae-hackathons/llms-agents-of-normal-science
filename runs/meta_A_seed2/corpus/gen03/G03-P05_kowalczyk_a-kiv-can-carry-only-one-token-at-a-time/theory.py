import heapq, random

class StratRNG:
    def __init__(self, m, M, AB):
        self.m=m; self.M=M; self.AB=AB; self.d=0
    def random(self):
        if not self.AB:
            return 0.5
        a,b = self.AB[self.d % len(self.AB)]; self.d+=1
        return ((a*self.m + b) % self.M + 0.5)/self.M

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        return {"gate_events": []}
    raw = experiment.get("sarn") or []
    deposits = []
    if isinstance(raw, dict):
        items = [{"station": int(k), "amount": float(v)} for k, v in raw.items()]
    else:
        items = raw
    for e in items:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e:
            deposits.append((int(e["station"]) % N, amt))
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                deposits.append((st % N, amt))
    gates_set = set(int(x) for x in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    kv_list = experiment.get("kivs") or []
    cur0 = []; direc = []
    for kv in kv_list:
        if isinstance(kv, dict):
            cur0.append(int(kv.get("station", 0)) % N); direc.append(1 if int(kv.get("direction", 1)) >= 0 else -1)
        else:
            cur0.append(int(kv[0]) % N); direc.append(1 if int(kv[1]) >= 0 else -1)
    K = len(cur0)
    gauges = experiment.get("gauges") or {}
    gauge_times = sorted(float(t) for t in (gauges.get("times") or [])) if isinstance(gauges, dict) else []
    gauge_stations = [int(s) for s in (gauges.get("stations") or [])] if isinstance(gauges, dict) else []
    total_tokens_est = sum(amt for st, amt in deposits)
    maxk = int(total_tokens_est) + 5
    if maxk < 64: maxk = 64
    gtab = [(1.0 + 0.03 * k) ** -0.7 if k > 0 else 1.0 for k in range(maxk + 1)]
    def gval(k):
        return gtab[k] if k <= maxk else (1.0 + 0.03 * k) ** -0.7
    def qval(k):
        return 0.05 * k / (k + 1.0) if k > 0 else 0.0
    if K == 0 or total_tokens_est == 0:
        members = 1
    else:
        events_est = max(1, K) * max(1.0, duration)
        target = int(2000000 // max(1.0, events_est))
        members = 32
        while members * 2 <= min(target, 1024):
            members *= 2
    AB = []
    if members > 1:
        import random as _rnd
        _r = _rnd.Random(424242)
        maxd = int(max(1, K) * max(1.0, duration)) + 20000
        if maxd > 300000: maxd = 300000
        for _ in range(maxd):
            AB.append((_r.randrange(1, members, 2), _r.randrange(members)))
    gate_sum = {}; gate_cnt = {}; gauge_sum = {}; gauge_cnt = {}
    DELAY = 5.50
    t_end = duration
    if gauge_times: t_end = max(t_end, max(gauge_times))
    for mem in range(members):
        rng = StratRNG(mem, members, AB) if members > 1 else random.Random(mem)
        _pr = random.Random(1 + mem * 7919)
        rank = list(range(K)); _pr.shuffle(rank)
        sarn = {}
        for st, amt in deposits:
            base = int(amt) if amt >= 0 else -int(-amt)
            frac = amt - base
            k = base + (1 if (frac > 0 and rng.random() < frac) else 0)
            if k: sarn[st] = sarn.get(st, 0) + k
        sum_g = float(N) + sum(gval(v) - 1.0 for v in sarn.values())
        cur = cur0[:]
        carrying = [False] * K
        u_start = [0.0] * K; g_cur = [0.0] * K; u_exit = [0.0] * K; ver = [0] * K
        at_station = dict(); heap = []
        for i in range(K):
            g = gval(sarn.get(cur[i], 0)); g_cur[i] = g; u_start[i] = 0.0; u_exit[i] = g; ver[i] = 0
            heapq.heappush(heap, (g, rank[i], 0, i))
            s = cur[i]
            if s in at_station: at_station[s].add(i)
            else: at_station[s] = {i}
        arrivals = []; gate_occ = {}; t_now = 0.0; u_now = 0.0; gi = 0; guard = 0
        def recompute(i):
            old_g = g_cur[i]
            if old_g <= 0: old_g = 1.0
            frac = (u_now - u_start[i]) / old_g
            if frac < 0: frac = 0.0
            if frac > 1.0: frac = 1.0
            new_g = gval(sarn.get(cur[i], 0)); g_cur[i] = new_g
            u_start[i] = u_now - frac * new_g; u_exit[i] = u_now + (1.0 - frac) * new_g
            ver[i] += 1; heapq.heappush(heap, (u_exit[i], rank[i], ver[i], i))
        while (t_now < t_end - 1e-12 or gi < len(gauge_times)) and guard < 20000000:
            guard += 1
            m_now = sum_g / N
            if m_now <= 0: m_now = 1.0
            t_kiv = None
            while heap:
                u_top, _r, v_top, i_top = heap[0]
                if v_top != ver[i_top]:
                    heapq.heappop(heap); continue
                break
            if heap: t_kiv = t_now + (heap[0][0] - u_now) / m_now
            t_arr = arrivals[0][0] if arrivals else None
            t_gauge = gauge_times[gi] if gi < len(gauge_times) else None
            candidates = []
            if t_kiv is not None: candidates.append(t_kiv)
            if t_arr is not None: candidates.append(t_arr)
            if t_gauge is not None: candidates.append(t_gauge)
            if not candidates: break
            t_next = min(candidates)
            if t_next > t_end and gi >= len(gauge_times): break
            if t_next < t_now: t_next = t_now
            if t_next > t_now:
                u_now += m_now * (t_next - t_now); t_now = t_next
            while gi < len(gauge_times) and gauge_times[gi] <= t_now + 1e-9:
                for st in gauge_stations:
                    key = (float(gauge_times[gi]), st)
                    gauge_sum[key] = gauge_sum.get(key, 0.0) + float(sarn.get(st % N, 0)); gauge_cnt[key] = gauge_cnt.get(key, 0) + 1
                gi += 1
            while arrivals and arrivals[0][0] <= t_now + 1e-9:
                _, carrier = heapq.heappop(arrivals); carrying[carrier] = False; st = cur[carrier]
                oldk = sarn.get(st, 0); newk = oldk + 1; sarn[st] = newk; sum_g += gval(newk) - gval(oldk)
                sset = at_station.get(st)
                if sset:
                    for i in list(sset): recompute(i)
            due = []
            while heap:
                u_top, _r, v_top, i_top = heap[0]
                if v_top != ver[i_top]:
                    heapq.heappop(heap); continue
                if u_top <= u_now + 1e-9:
                    heapq.heappop(heap); due.append(i_top)
                else: break
            for i in due:
                st = cur[i]; d = direc[i]; gate = st if d == 1 else (st - 1) % N
                if gate in gates_set and t_now <= duration + 1e-9:
                    key0 = (i, gate); occ = gate_occ.get(key0, 0); gate_occ[key0] = occ + 1
                    key = (i, gate, occ); gate_sum[key] = gate_sum.get(key, 0.0) + float(t_now); gate_cnt[key] = gate_cnt.get(key, 0) + 1
                sset = at_station.get(st)
                if sset and i in sset: sset.discard(i)
                nst = (st + d) % N; cur[i] = nst
                sset2 = at_station.get(nst)
                if sset2 is None: at_station[nst] = {i}
                else: sset2.add(i)
                u_start[i] = u_now; g_cur[i] = gval(sarn.get(nst, 0)); u_exit[i] = u_now + g_cur[i]; ver[i] += 1
                heapq.heappush(heap, (u_exit[i], rank[i], ver[i], i))
                oldk = sarn.get(st, 0)
                _u = rng.random()
                if oldk > 0 and (not carrying[i]) and _u < qval(oldk):
                    carrying[i] = True
                    newk = oldk - 1
                    if newk == 0:
                        if st in sarn: del sarn[st]
                    else: sarn[st] = newk
                    sum_g += gval(newk) - gval(oldk); heapq.heappush(arrivals, (t_now + DELAY, i))
                    sset3 = at_station.get(st)
                    if sset3:
                        for j in list(sset3): recompute(j)
            if t_now >= t_end - 1e-9 and gi >= len(gauge_times): break
    gate_events = []
    for (i, gate, occ), s in gate_sum.items():
        gate_events.append([float(s / gate_cnt[(i, gate, occ)]), int(i), int(gate), int(direc[i])])
    gate_events.sort(key=lambda x: (x[0], x[1]))
    gauge_rows = []
    for (t, st), s in gauge_sum.items():
        gauge_rows.append([float(t), int(st), float(s / gauge_cnt[(t, st)])])
    gauge_rows.sort(key=lambda x: (x[0], x[1]))
    return {"gate_events": gate_events, "gauge": gauge_rows}
