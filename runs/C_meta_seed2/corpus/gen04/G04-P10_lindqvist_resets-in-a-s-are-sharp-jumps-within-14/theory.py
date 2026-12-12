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
    apts = [(1,0.00176),(2,0.00141),(3,0.00089),(4,0.00031),(5,0.006),(6,0.00495),(6.5,0.00404),(7,0.00424),(8,0.0035),(9,0.00262),(10,0.00229),(11,0.00168),(12,0.00108),(13,0.00038),(14,-0.00007),(14.25,0.0049),(14.5,0.00378),(15,0.00417),(16,0.00421),(16.5,0.00373),(17,0.00288),(18,0.00235),(19,0.0021),(20,0.00207),(20.5,0.0014),(21,0.00107),(22,0.00068),(23,0.00021),(24,-0.0001),(24.25,0.00337),(24.5,0.00388),(25,0.00322),(26,0.00308),(27,0.00281),(28,0.00231),(29,0.00185),(30,0.00178),(31,0.00116),(32,0.00068),(33,0.00038),(34,0.00006),(34.5,0.00211),(35,0.00245),(36,0.00275),(37,0.00246),(38,0.002),(39,0.0019),(40,0.00167),(41,0.00091),(42,0.00092),(43,0.00034),(44,0.00033),(45,0.00006),(46,0.00235),(47,0.00219),(48,0.00207),(49,0.00173),(50,0.00147),(51,0.00116),(52,0.00109),(53,0.00065),(54,0.00059),(55,0.00027),(56,0.00004),(57,-0.00014),(58,-0.00027),(59,0.00153),(60,0.00168)]
    gpts = [(10,0.085),(15,0.0246),(20,0.085),(25,0.0205),(30,0.068),(35,0.01),(38,0.037),(40,0.0577),(42,0.072),(45,0.1),(46,0.009),(47,0.02),(52,0.064),(55,0.0805),(57,0.004),(59,0.022),(60,0.0275)]
    a2pts = [(15,-0.00103),(25,-0.00025),(30,-0.00181),(35,-0.00022),(38,-0.00099),(40,-0.00153),(42,-0.00207),(45,-0.00268),(47,-0.00034),(48,-0.00079),(52,-0.00143),(55,-0.00217),(57,-0.00014),(59,-0.00048),(60,-0.00074)]
    B = 0.027
    W = 0.001
    DELTA = 0.096
    def amp_frac(s_loc):
        if s_loc < 0.5:
            return 0.0
        a = interp(apts, s_loc)
        gc = interp(gpts, s_loc)
        Bp = 0.046 if 14.4 < s_loc < 15.6 else B
        Bpre = 0.037 if 14.4 < s_loc < 15.6 else B
        pre = a + Bpre * G
        if 14.4 < s_loc < 15.6:
            a2 = interp(a2pts, s_loc)
        elif s_loc >= 24 and s_loc <= 61:
            a2 = interp(a2pts, s_loc) if not (s_loc < a2pts[0][0] or s_loc > a2pts[-1][0]) else -B * gc
        else:
            a2 = -B * gc
        if G <= gc:
            v = pre
        elif G < gc + W:
            post = a2 + Bp * G
            v = pre + (post - pre) * (G - gc) / W
        else:
            k = int((G - gc - 1e-9) // DELTA)
            if k < 0:
                k = 0
            v = a2 + Bp * G - k * Bp * DELTA
        return v if v > 0 else 0.0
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
            return a_per * (m - 1)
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
