def predict(experiment):
    exp = experiment or {}
    known = {"span":2000,"deep60":2000,"wide60":2000,"span60":2000,"test60tot1000":2000,"test30tot3000":2000,"t30tot1000g50":2000,"spanclone":2000,"tot3000g25":2000,"t59tot1000g49":2000,"low10tot1000g5":2000,"n1000jun":1000,"win1000of2000":2000,"n1000w1000":1000,"n2000w1000":2000,"n4000win":4000,"n300priya":300,"dub50":2000}
    inst = str(exp.get("instrument","")).strip().lower()
    try:
        n = int(exp.get("stations", 0) or 0)
    except Exception:
        n = 0
    if n <= 0:
        n = known.get(inst, 2000)
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        try:
            amt = float(dep.get("amount", 0.0))
        except Exception:
            amt = 0.0
        if "station" in dep:
            st = int(dep["station"]); sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    p, q = 0.030, 0.70
    def tau_loc(s):
        if s > 0:
            return (1.0 + p * s) ** (-q)
        if s < 0:
            v = 1.0 + p * s
            return v ** (-q) if v > 0 else 1.0
        return 1.0
    built = inst != "span"
    M = 1.0
    if built and n:
        M = sum(tau_loc(sarn.get(st, 0.0)) for st in range(n)) / n
        if M <= 0:
            M = 1.0
    def tau_base(s):
        t = tau_loc(s)
        return t / M if built else t
    kivs = exp.get("kivs", []) or []
    from collections import Counter
    grp = Counter()
    for kv in kivs:
        grp[(int(kv["station"]), int(kv["direction"]))] += 1
    # empirical local-s modulation of per-extra-kiv coefficient (uniform-s protocol, m=10, gate49)
    # points (s, a_eff) measured in G03-P02; default 2.6e-4 outside 35-55
    pts = [(0.0,2.6e-4),(1.0,1.87e-4),(10.0,2.6e-4),(30.0,2.79e-4),(35.0,3.93e-4),(40.0,2.07e-4),(42.0,1.12e-4),(45.0,0.41e-4),(48.0,2.52e-4),(50.0,1.87e-4),(55.0,0.67e-4),(60.0,2.6e-4),(61.0,2.6e-4)]
    def a_eff(s):
        if s <= pts[0][0]:
            return pts[0][1]
        for i in range(len(pts)-1):
            x0,y0 = pts[i]; x1,y1 = pts[i+1]
            if x0 <= s <= x1:
                if x1 == x0:
                    return y0
                return y0 + (y1-y0)*(s-x0)/(x1-x0)
        return pts[-1][1]
    def frac_for(m, s_act):
        if m <= 1:
            return 0.0
        a = a_eff(s_act)
        if m <= 10:
            return a * (m - 1)
        # sublinear above 10: full up to 10, then ~1.1e-4 per extra
        return a * 9.0 + 1.1e-4 * (m - 10)
    T_ON = 6.0
    try:
        duration = float(exp.get("duration", 1e18))
    except Exception:
        duration = 1e18
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for idx, kv in enumerate(kivs):
        x = int(kv["station"]); d = int(kv["direction"])
        m = grp[(x, d)]
        if built:
            x %= n
        t = 0.0
        clock = 0.0  # beats spent departing s>0
        active_frac = None
        steps = 0
        while 0 <= x < n and steps < 5000000:
            steps += 1
            s_here = sarn.get(x, 0.0)
            tb = tau_base(s_here)
            frac = 1.0
            step_time = tb
            if m > 1 and active_frac is not None:
                frac = 1.0 - active_frac
                step_time = tb * frac
            elif m > 1 and s_here > 0:
                # step during which clock may cross T_ON
                if clock < T_ON and clock + tb >= T_ON:
                    # part before crossing at base, part after at reduced
                    af = frac_for(m, s_here)
                    before = T_ON - clock
                    after = tb - before
                    step_time = before + after * (1.0 - af)
                    active_frac = af
                    clock = T_ON
                else:
                    clock += tb
                    if clock >= T_ON:
                        active_frac = frac_for(m, s_here)
            t += step_time
            if t > duration:
                break
            gate = x if d == 1 else x - 1
            if built:
                gate %= n
            if gate in gates:
                gate_events.append([t, idx, gate, d])
            x = (x + d) % n if built else x + d
    gate_events.sort(key=lambda e: e[0])
    gauge = []
    gspec = exp.get("gauges", {}) or {}
    for tt in gspec.get("times", []) or []:
        for st in gspec.get("stations", []) or []:
            gauge.append([float(tt), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}
