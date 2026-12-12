def predict(experiment):
    TAU_INT = {0:0.999989,1:0.979463,2:0.959920,3:0.941392,4:0.923740,
               5:0.906400,6:0.890230,7:0.875032,8:0.860050,10:0.832127,
               12:0.806276,15:0.770680,17:0.749403,20:0.719567,
               22:0.701254,27:0.660163,30:0.637940}
    def tau_int(n):
        return TAU_INT.get(n, (1.0+0.03*n)**-0.70 - 0.00010)
    def tau_s(s):
        if s <= 0: return 1.0
        if s >= 30:
            return tau_int(30) if s == 30 else (1.0+0.03*s)**-0.70 - 0.00010
        n = int(s); f = s-n
        return tau_int(n) if f == 0 else (1.0-f)*tau_int(n)+f*tau_int(n+1)
    def p_int(n):
        if n <= 0: return 0.0
        return 0.0575 * n / (n + 1.8)
    def p_frac(s):
        if s <= 0: return 0.0
        if s >= 30: return p_int(30)
        n = int(s); f = s - n
        if f == 0: return p_int(n)
        return (1.0-f)*p_int(n) + f*p_int(n+1)
    stations = experiment.get("stations") or 1000000
    base = {}
    for dep in experiment.get("sarn", []) or []:
        if not isinstance(dep, dict): continue
        amt = dep.get("amount", 0)
        if "station" in dep:
            k = dep["station"] % stations; base[k] = base.get(k,0)+amt
        elif "from" in dep and "to" in dep:
            for st in range(dep["from"], dep["to"]):
                k = st % stations; base[k] = base.get(k,0)+amt
    kivs = experiment.get("kivs", []) or []
    groups = {}
    for kiv in kivs:
        key = (kiv.get("station",0), kiv.get("direction",1))
        groups[key] = groups.get(key,0)+1
    gates = set(experiment.get("gates", []) or [])
    duration = experiment.get("duration", 4000)
    events = []
    trajs = []
    for ki, kiv in enumerate(kivs):
        u = kiv.get("station",0); d = kiv.get("direction",1)
        m = groups[(kiv.get("station",0), d)]
        t = 0.0; dch = 0; traj = []
        for _ in range(int(duration*2)+100):
            s_here = base.get(u % stations, 0.0)
            t += tau_s(s_here)
            if s_here > 0: dch += 1
            traj.append((t, u, dch))
            if t > duration: break
            if d == 1:
                gate = u % stations
                if gate in gates:
                    shift = -0.00017*(m-1)*max(0, dch-6) if m > 1 else 0.0
                    events.append([t+shift, ki, gate, 1])
                u += 1
            else:
                u -= 1; gate = u % stations
                if gate in gates:
                    shift = -0.00017*(m-1)*max(0, dch-6) if m > 1 else 0.0
                    events.append([t+shift, ki, gate, -1])
        trajs.append(traj)
    events.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations"):
        grows = []
        gtimes = gauges.get("times", [0])
        max_t = max(gtimes) if gtimes else 0
        tg = {}
        for ki, kiv in enumerate(kivs):
            d = kiv.get("direction",1); seen = set()
            for (tt, u, dch) in trajs[ki]:
                if tt > max_t: break
                k = u % stations
                if k not in seen:
                    seen.add(k)
                    key = (k, d)
                    if key not in tg: tg[key] = [tt, 0]
                    tg[key][1] += 1
        cur = dict(base)
        arrived = {}
        ordered = sorted(tg.items(), key=lambda kv: kv[1][0])
        for (k, d), (t0, m) in ordered:
            s_init = base.get(k, 0.0)
            pres = min(1.0, arrived.get(k, 0.0))
            if s_init <= 0 and pres <= 0:
                continue
            p_eff = (1.0-pres)*p_frac(s_init) + pres*p_frac(s_init+1.0)
            moved = m * p_eff
            stock = cur.get(k, 0.0)
            if moved > max(stock, 0.0) and stock > 0:
                moved = stock
            if moved <= 0:
                continue
            recip = (k + 6*d) % stations
            cur[k] = cur.get(k, 0.0) - moved
            cur[recip] = cur.get(recip, 0.0) + moved
            arrived[k] = max(0.0, arrived.get(k, 0.0) - moved)
            arrived[recip] = arrived.get(recip, 0.0) + moved
        for tm in gtimes:
            for st in gauges["stations"]:
                k = st % stations
                grows.append([tm, st, cur.get(k, 0.0)])
        out["gauge"] = grows
    return out
