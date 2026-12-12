def predict(experiment):
    exp = experiment or {}
    known = {"span":2000,"deep60":2000,"wide60":2000,"span60":2000,"test60tot1000":2000,"test30tot3000":2000,"t30tot1000g50":2000,"spanclone":2000,"tot3000g25":2000,"t59tot1000g49":2000,"low10tot1000g5":2000,"n1000jun":1000,"win1000of2000":2000,"n1000w1000":1000,"n2000w1000":2000,"n4000win":4000,"n300priya":300,"dub50":2000,"buildn1000c":1000}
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
        v = 1.0 + p * s
        return v ** (-q) if v > 0 else 1.0
    built = inst != "span"
    M = 1.0
    if built and n:
        M = sum(tau_loc(sarn.get(st, 0.0)) for st in range(n)) / n
        if M <= 0:
            M = 1.0
    def tau_base(s):
        t = tau_loc(s)
        return t / M if built else t
    def interp(pts, x):
        if x <= pts[0][0]:
            return pts[0][1]
        for i in range(len(pts)-1):
            x0, y0 = pts[i]; x1, y1 = pts[i+1]
            if x0 <= x <= x1:
                return y0 if x1 == x0 else y0 + (y1-y0)*(x-x0)/(x1-x0)
        return pts[-1][1]
    wpts = [(0.0,0.0),(10.0,0.08),(15.0,0.5),(20.0,0.55),(22.0,0.8),(25.0,1.0),(60.0,1.0)]
    def w(s):
        return interp(wpts, s)
    Q = sum(w(v) for v in sarn.values())
    Tf = [(0.0,0.20),(10.0,0.20),(20.0,0.20),(30.0,0.15),(35.0,0.0255),(40.0,0.1705),(45.0,0.285),(48.0,0.15),(50.0,0.09),(55.0,0.225),(60.0,0.0535)]
    Apts = [(0.0,2.6e-4),(1.0,1.87e-4),(10.0,4.05e-4),(20.0,3.83e-4),(30.0,2.99e-4),(35.0,3.93e-4),(40.0,3.85e-4),(45.0,3.2e-4),(48.0,2.95e-4),(50.0,2.2e-4),(55.0,2.9e-4),(60.0,2.6e-4)]
    Off = [(0.0,0.5),(10.0,0.6),(20.0,0.5),(30.0,0.4),(35.0,0.85),(40.0,0.45),(45.0,0.0),(48.0,0.7),(50.0,0.6),(55.0,0.15),(60.0,0.8)]
    def a_per_extra(s_loc):
        Tf_loc = interp(Tf, s_loc)
        T = Tf_loc * n
        Apeak = interp(Apts, s_loc)
        width = max(1.0, n/2000.0)
        off = interp(Off, s_loc)
        R = off + (1.0-off) * (Q/T if T>0 else 1.0)
        if Q <= T:
            if T - Q < width:
                return Apeak * R * max(T-Q,0.0)/width
            return Apeak * R
        else:
            excess_frac = (Q - T) / n if n else 0.0
            per = 0.012 * excess_frac / 9.0
            return per if per < Apeak else Apeak
    kivs = exp.get("kivs", []) or []
    from collections import Counter
    grp = Counter()
    for kv in kivs:
        grp[(int(kv["station"]), int(kv["direction"]))] += 1
    T_BUILD = 5.5
    S_ACT = 0.5
    wake_frac = [0.01175,0.0085,0.0055,0.0035,0.0025,0.0016,0.0010,0.0006,0.00035,0.0002,0.00012,0.00007,0.00004,0.00002,0.00001]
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
        t = 0.0; steps = 0; acc = 0.0; active = False; wake_steps = 0; last_scale = 0.0
        def frac_for(a_per):
            if m <= 1 or a_per <= 0:
                return 0.0
            if m <= 10:
                return a_per * (m - 1)
            return a_per * 9.0 + a_per * 0.5 * (m - 10)
        while 0 <= x < n and steps < 5000000:
            steps += 1
            s_here = sarn.get(x, 0.0); tb = tau_base(s_here); step_time = tb
            if m > 1:
                if s_here >= S_ACT:
                    wake_steps = 0
                    a_per = a_per_extra(s_here)
                    last_scale = a_per / 2.6e-4 if a_per > 0 else 0.0
                    if active:
                        step_time = tb * (1.0 - frac_for(a_per))
                    else:
                        rem = T_BUILD - acc
                        if tb > rem:
                            step_time = rem + (tb - rem) * (1.0 - frac_for(a_per)); active = True; acc = T_BUILD
                        else:
                            acc += tb
                else:
                    if active and wake_steps < len(wake_frac):
                        wake_steps += 1
                        wf = wake_frac[wake_steps-1] * last_scale
                        step_time = tb * (1.0 - wf * (m - 1) / 9.0)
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
