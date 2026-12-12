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
        # mixture baseline tau for fractional s: (1-f)*tau(floor)+f*tau(ceil), /M
        import math
        if not built:
            return tau_loc(s)
        fl = math.floor(s); f = s - fl
        if f < 1e-12:
            return tau_loc(s) / M
        return ((1.0 - f) * tau_loc(float(fl)) + f * tau_loc(float(fl + 1))) / M
    S_AMP = 7.032e-3
    C_PHASE = 5.5
    K_AMP = 1.5
    import math
    def H_int(x):
        if x < 0.5:
            return 0.0
        return 1.0 - 0.70 * math.exp(-x / 1.55)
    def A_int(x):
        # integer (or continuous integer argument) amplitude with its own phase
        if x < 0.5:
            return 0.0
        f_ = (1.0 + p * x) ** q
        X = C_PHASE * (1.0 - G) * f_ if built else C_PHASE * f_
        fr = 1.0 - (X - int(X // 1))
        xi = X - round(X)
        if abs(xi) < 0.001:
            fr = 0.5 + xi / 0.002
            if fr < 0: fr = 0.0
            if fr > 1: fr = 1.0
        v = S_AMP * (1.0 / f_) ** K_AMP * fr * H_int(x)
        return v if v > 0 else 0.0
    def amp_frac(s_loc):
        if s_loc < 0.5:
            # mixture of 0 and 1 for 0<s<0.5 handled below as well
            if s_loc <= 0:
                return 0.0
        fl = math.floor(s_loc); f = s_loc - fl
        if f < 1e-12:
            return A_int(s_loc)
        # floor/ceil mixture of integer amplitudes
        return (1.0 - f) * A_int(float(fl)) + f * A_int(float(fl + 1))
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
