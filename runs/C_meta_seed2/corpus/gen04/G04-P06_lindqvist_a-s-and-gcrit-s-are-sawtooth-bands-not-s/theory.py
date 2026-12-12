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
    G = 1.0 - M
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
    # measured a(s) (G04-P06 low-G runs; corpus values retained at 35,40,45,55)
    apts = [(0.0,0.0015),(8.0,0.0015),(12.0,0.00088),(14.0,0.0),(16.0,0.00358),(18.0,0.00237),(20.0,0.0015),(22.0,0.00072),(24.0,0.0),(26.0,0.00274),(28.0,0.00209),(30.0,0.00148),(32.0,0.00086),(34.0,0.00009),(35.0,0.00327),(36.0,0.00258),(40.0,0.00140),(42.0,0.00086),(45.0,0.00010),(47.0,0.00209),(48.0,0.00220),(49.0,0.00164),(50.0,0.00148),(51.0,0.00113),(52.0,0.00100),(55.0,0.00050),(60.0,0.00141)]
    # measured Gcrit(s); band-end maxima at 14/24/34 and band starts at 16/26/36/47 are the sawtooth hypothesis, not direct scans
    gpts = [(0.0,0.09),(12.0,0.09),(14.0,0.09),(16.0,0.015),(18.0,0.03),(22.0,0.07),(24.0,0.09),(26.0,0.02),(28.0,0.045),(30.0,0.072),(32.0,0.085),(34.0,0.095),(35.0,0.0100),(36.0,0.018),(40.0,0.0577),(42.0,0.076),(45.0,0.1000),(47.0,0.018),(48.0,0.026),(50.0,0.042),(52.0,0.057),(55.0,0.0805),(60.0,0.0275)]
    B = 0.027
    W = 0.0006
    def amp_frac(s_loc):
        if s_loc < 0.5:
            return 0.0
        a = interp(apts, s_loc)
        gc = interp(gpts, s_loc)
        if G <= gc:
            return a + B * G
        elif G < gc + W:
            return (a + B * G) * (1.0 - (G - gc) / W)
        else:
            v = B * (G - gc)
            return v if v < 0.004 else 0.004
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
                    A_frac = amp_frac(s_here)
                    a_per = A_frac / 9.0
                    last_scale = A_frac / 0.00234 if A_frac > 0 else 0.0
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
