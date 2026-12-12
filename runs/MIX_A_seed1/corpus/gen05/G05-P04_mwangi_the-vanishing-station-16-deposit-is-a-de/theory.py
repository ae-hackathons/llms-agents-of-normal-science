def predict(experiment):
    # Gate events: step law tau_s = phi(a_s)/mean(phi), phi(a)=1-a/(48.05+1.158*a), static initial sarn (G01-P08).
    # Gauge: noise-free expected transport. Pickup at the end of the step starting at the release station,
    # with probability p(a)=0.05*a/(a+1) per kiv (expected amount p), deposited D=5.5 beats after pickup
    # at the station the kiv is stepping from at that moment (not at a fixed +6 stations).
    N = int(experiment.get("stations") or 0)
    if N <= 0:
        inst = str(experiment.get("instrument", "circuit"))
        N = {"circuit": 200, "cluster": 12, "span": 1000000}.get(inst, 200)
    a0 = [0.0] * N
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            a0[int(dep["station"]) % N] += amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                a0[s % N] += amt
    def phi(x):
        return 1.0 - x / (48.05 + 1.158 * x) if x > 0 else 1.0
    phis = [phi(x) for x in a0]
    mean_phi = sum(phis) / N if N else 1.0
    tau = [p / mean_phi for p in phis]
    duration = float(experiment.get("duration") or 0.0)
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    gate_events = []
    # expected amounts, updated sequentially in kiv order
    a = list(a0)
    deposits = []  # (time, station, amount)
    pickups = []   # (time, station, amount)
    D = 5.5
    for kiv_idx, kv in enumerate(experiment.get("kivs") or []):
        cur = int(kv.get("station", 0)) % N
        direction = int(kv.get("direction", 1))
        t = 0.0
        # simulate this kiv's timeline; record gates; find pickup and deposit stations
        t_pick = None
        pickup_station = cur
        first_step = True
        # precompute timeline of (t_start, station) for deposit lookup
        timeline = []
        tt = 0.0
        cc = cur
        while tt < duration + D + 1.0:
            timeline.append((tt, cc))
            tt += tau[cc]
            cc = (cc + direction) % N
            if len(timeline) > 100000:
                break
        # gate events
        t = 0.0
        cc = cur
        for _ in range(len(timeline)):
            t += tau[cc]
            if t > duration:
                break
            nxt = (cc + direction) % N
            gate = cc if direction == 1 else nxt
            if gate in gates_wanted:
                gate_events.append([t, kiv_idx, gate, direction])
            cc = nxt
        # pickup: end of first step, at release station, expected amount p(a)
        t_pick = tau[cur]
        aval = a[cur]
        if aval > 0:
            p = 0.05 * aval / (aval + 1.0)
            p = min(p, aval)
            a[cur] -= p
            pickups.append((t_pick, cur, p))
            t_dep = t_pick + D
            # station stepping from at t_dep
            dep_station = cur
            for (ts, st) in timeline:
                if ts <= t_dep:
                    dep_station = st
                else:
                    break
            deposits.append((t_dep, dep_station, p))
            a_dep = dep_station
            # apply deposit to expected amounts at its time (for later kiv pickups, approximate by applying now)
            a[a_dep] += p
    gate_events.sort(key=lambda x: x[0])
    gauge = []
    g = experiment.get("gauges") or {}
    for tm in g.get("times") or []:
        tm = float(tm)
        for st in g.get("stations") or []:
            st = int(st)
            val = a0[st % N]
            for (tp, sp, amt) in pickups:
                if sp == st % N and tp <= tm:
                    val -= amt
            for (td, sd, amt) in deposits:
                if sd == st % N and td <= tm:
                    val += amt
            gauge.append([tm, st, float(val)])
    return {"gate_events": gate_events, "gauge": gauge}
