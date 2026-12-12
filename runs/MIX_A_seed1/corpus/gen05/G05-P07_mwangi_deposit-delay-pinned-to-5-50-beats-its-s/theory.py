import heapq

def predict(experiment):
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        inst = str(experiment.get("instrument", "circuit"))
        N = {"circuit": 200, "cluster": 12, "span": 1000000}.get(inst, 200)
    a = [0.0] * N
    a0 = [0.0] * N
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            a[int(dep["station"]) % N] += amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                a[s % N] += amt
    a0 = list(a)
    def phi(x):
        return 1.0 - x / (48.05 + 1.158 * x) if x > 0 else 1.0
    total_phi = float(N)
    for x in a:
        if x > 0:
            total_phi += phi(x) - 1.0
    def set_a(st, new):
        nonlocal total_phi
        old = a[st]
        if new != old:
            total_phi += phi(new) - phi(old)
            a[st] = new
    duration = float(experiment.get("duration") or 0.0)
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    gate_events = []
    pickup_events = []
    deposit_events = []
    kivs = []
    for kv in experiment.get("kivs") or []:
        kivs.append({"cur": int(kv.get("station", 0)) % N, "dir": int(kv.get("direction", 1)), "f": 0.0, "t_last": 0.0, "tau": 1.0, "carry": 0.0, "token": 0, "active": True, "deposited_this_step": False, "pending": 0.0})
    def tau_of(k):
        return phi(a[k["cur"]]) / (total_phi / N)
    heap = []
    seq = [0]
    def push(t, kind, idx, token):
        heapq.heappush(heap, (t, seq[0], kind, idx, token)); seq[0] += 1
    def schedule(k, idx, t_now):
        k["token"] += 1
        k["tau"] = tau_of(k)
        rem = max(0.0, 1.0 - k["f"])
        push(t_now + rem * k["tau"], "step", idx, k["token"])
    def advance_others(t_now, except_idx):
        for j, kk in enumerate(kivs):
            if j == except_idx or not kk["active"]:
                continue
            if t_now > kk["t_last"]:
                kk["f"] += (t_now - kk["t_last"]) / kk["tau"] if kk["tau"] > 0 else 0.0
                kk["t_last"] = t_now
                if kk["f"] >= 1.0:
                    kk["f"] = 1.0
            schedule(kk, j, t_now)
    for i, k in enumerate(kivs):
        k["tau"] = tau_of(k)
        schedule(k, i, 0.0)
    guard = 0
    while heap:
        t, _, kind, idx, token = heapq.heappop(heap)
        if t > duration:
            break
        k = kivs[idx]
        if kind == "deposit":
            if not k["active"]:
                continue
            amt = k["pending"]
            k["pending"] = 0.0
            if amt > 0:
                st = k["cur"]
                deposit_events.append((t, st, amt))
                set_a(st, a[st] + amt)
                k["carry"] = max(0.0, k["carry"] - amt)
                k["deposited_this_step"] = True
                advance_others(t, idx)
                if t > k["t_last"]:
                    k["f"] += (t - k["t_last"]) / k["tau"] if k["tau"] > 0 else 0.0
                    k["t_last"] = t
                    if k["f"] >= 1.0:
                        k["f"] = 1.0
                schedule(k, idx, t)
            continue
        if not k["active"] or token != k["token"]:
            continue
        guard += 1
        if guard > 2000000:
            break
        nxt = (k["cur"] + k["dir"]) % N
        gate = k["cur"] if k["dir"] == 1 else nxt
        if gate in gates_wanted:
            gate_events.append([t, idx, gate, k["dir"]])
        picked = False
        if True:
            aval = a[k["cur"]]
            if aval > 0 and k["carry"] < 1.0:
                p = 0.05 * aval / (aval + 1.0)
                dprob = (1.0 - k["carry"]) * p
                if dprob > 0:
                    picked = True
                    pickup_events.append((t, k["cur"], dprob))
                    set_a(k["cur"], aval - dprob)
                    k["carry"] += dprob
                    k["pending"] = dprob
                    push(t + 5.5, "deposit", idx, 0)
        k["cur"] = nxt
        k["f"] = 0.0
        k["t_last"] = t
        k["deposited_this_step"] = False
        if picked:
            advance_others(t, idx)
        schedule(k, idx, t)
    gate_events.sort(key=lambda x: x[0])
    gauge = []
    g = experiment.get("gauges") or {}
    for tm in g.get("times") or []:
        tm = float(tm)
        for st in g.get("stations") or []:
            st = int(st); val = a0[st % N]
            for tp, sp, amt in pickup_events:
                if sp == st % N and tp <= tm:
                    val -= amt
            for td, sd, amt in deposit_events:
                if sd == st % N and td <= tm:
                    val += amt
            gauge.append([tm, st, float(val)])
    return {"gate_events": gate_events, "gauge": gauge}
