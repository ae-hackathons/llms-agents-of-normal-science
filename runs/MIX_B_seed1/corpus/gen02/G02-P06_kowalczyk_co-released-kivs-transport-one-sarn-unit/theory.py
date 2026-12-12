def predict(experiment):
    # Baseline: G01-P08 integer-tau table, linear interpolation in tau.
    # Multi-kiv addition (this paper): kivs sharing a release station and
    # direction form a co-released group of size m. Each charged station
    # traversed by the group transports, in expectation, 0.0375*(m-1)
    # sarn units seven stations in the direction of motion. A transported
    # unit whose recipient is traversed before a gate speeds the transit;
    # the aggregate gate shift used here is -1.7e-4*(m-1)*max(0, d-7),
    # where d is the number of charged stations traversed so far.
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
    # trajectories: list per kiv of (t_after_step, u_before_step, d_charged)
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
                    shift = -0.00017*(m-1)*max(0, dch-7) if m > 1 else 0.0
                    events.append([t+shift, ki, gate, 1])
                u += 1
            else:
                u -= 1; gate = u % stations
                if gate in gates:
                    shift = -0.00017*(m-1)*max(0, dch-7) if m > 1 else 0.0
                    events.append([t+shift, ki, gate, -1])
        trajs.append(traj)
    events.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations"):
        grows = []
        # expected redistribution: use first kiv of each group trajectory
        seen_groups = set(); group_trajs = []
        for ki, kiv in enumerate(kivs):
            key = (kiv.get("station",0), kiv.get("direction",1))
            if key not in seen_groups:
                seen_groups.add(key)
                group_trajs.append((trajs[ki], kiv.get("direction",1), groups[key]))
        for tm in gauges.get("times", [0]):
            adj = {}
            for traj, d, m in group_trajs:
                if m <= 1: continue
                r = 0.0375*(m-1)
                for (tt, u, dch) in traj:
                    if tt > tm: break
                    if sarn.get(u % stations, 0.0) > 0:
                        donor = u % stations
                        recip = (u + 7*d) % stations
                        adj[donor] = adj.get(donor,0) - r
                        adj[recip] = adj.get(recip,0) + r
            for st in gauges["stations"]:
                k = st % stations
                grows.append([tm, st, sarn.get(k,0.0) + adj.get(k,0.0)])
        out["gauge"] = grows
    return out
