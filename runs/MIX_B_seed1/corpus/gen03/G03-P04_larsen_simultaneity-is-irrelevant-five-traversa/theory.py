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
    # Per-traversal transport probability p(s): saturating, updated
    # with G03-P04 points (2,0.030) and (30,0.054); simultaneity
    # (co-release vs 20-beat staggering) does not matter.
    P_PTS = [(0.0,0.0),(2.0,0.030),(5.0,0.050),(10.0,0.052),(20.0,0.055),(30.0,0.054)]
    def p_s(s):
        if s <= 0: return 0.0
        if s >= 30: return 0.054
        for (x0,y0),(x1,y1) in zip(P_PTS, P_PTS[1:]):
            if x0 <= s <= x1:
                return y0 + (y1-y0)*(s-x0)/(x1-x0)
        return 0.054
    stations = experiment.get("stations") or 1000000
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if not isinstance(dep, dict): continue
        amt = dep.get("amount", 0)
        if "station" in dep:
            k = dep["station"] % stations; sarn[k] = sarn.get(k,0)+amt
        elif "from" in dep and "to" in dep:
            for st in range(dep["from"], dep["to"]):
                k = st % stations; sarn[k] = sarn.get(k,0)+amt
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
            s_here = sarn.get(u % stations, 0.0)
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
        for tm in gauges.get("times", [0]):
            counts = {}
            for ki, kiv in enumerate(kivs):
                d = kiv.get("direction",1)
                seen = set()
                for (tt, u, dch) in trajs[ki]:
                    if tt > tm: break
                    k = u % stations
                    if sarn.get(k,0.0) > 0 and k not in seen:
                        seen.add(k)
                        counts[(k,d)] = counts.get((k,d),0)+1
            adj = {}
            for (k,d), m in counts.items():
                s = sarn.get(k,0.0)
                # Each traversal independently moves 1 unit with prob p(s):
                # expected units moved = m * p(s) (events can stack),
                # regardless of whether traversals are simultaneous.
                units = m * p_s(s)
                recip = (k + 6*d) % stations
                adj[k] = adj.get(k,0) - units
                adj[recip] = adj.get(recip,0) + units
            for st in gauges["stations"]:
                k = st % stations
                grows.append([tm, st, sarn.get(k,0.0) + adj.get(k,0.0)])
        out["gauge"] = grows
    return out
