def predict(experiment):
    # Expected step time tau(s): linear interpolation in tau between
    # integer s values (Bernoulli mixture between neighbouring integers).
    # Integer table measured on span (see paper); unmeasured integers use
    # baseline (1+0.03n)^-0.70 - 1e-4.
    TAU_INT = {
        0: 0.999989, 1: 0.979463, 2: 0.959920, 3: 0.941392,
        4: 0.923740, 5: 0.906400, 6: 0.890230, 7: 0.875032,
        8: 0.860050, 10: 0.832127, 12: 0.806276, 15: 0.770680,
        17: 0.749403, 20: 0.719567, 22: 0.701254, 27: 0.660163,
        30: 0.637940,
    }
    def tau_int(n):
        if n in TAU_INT:
            return TAU_INT[n]
        return (1.0 + 0.03 * n) ** -0.70 - 0.00010
    def tau_s(s):
        if s <= 0:
            return 1.0
        if s >= 30:
            if s == 30:
                return tau_int(30)
            return (1.0 + 0.03 * s) ** -0.70 - 0.00010
        n = int(s)
        f = s - n
        if f == 0:
            return tau_int(n)
        return (1.0 - f) * tau_int(n) + f * tau_int(n + 1)
    stations = experiment.get("stations") or 1000000
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if not isinstance(dep, dict):
            continue
        amt = dep.get("amount", 0)
        if "station" in dep:
            k = dep["station"] % stations
            sarn[k] = sarn.get(k, 0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(dep["from"], dep["to"]):
                k = st % stations
                sarn[k] = sarn.get(k, 0) + amt
    gates = set(experiment.get("gates", []) or [])
    duration = experiment.get("duration", 4000)
    events = []
    for ki, kiv in enumerate(experiment.get("kivs", []) or []):
        u = kiv.get("station", 0)
        d = kiv.get("direction", 1)
        t = 0.0
        max_steps = int(duration * 2) + 100
        for _ in range(max_steps):
            t += tau_s(sarn.get(u % stations, 0.0))
            if t > duration:
                break
            if d == 1:
                gate = u % stations
                if gate in gates:
                    events.append([t, ki, gate, 1])
                u += 1
            else:
                u -= 1
                gate = u % stations
                if gate in gates:
                    events.append([t, ki, gate, -1])
    events.sort(key=lambda e: (e[0], e[1]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations"):
        grows = []
        for tm in gauges.get("times", [0]):
            for st in gauges["stations"]:
                grows.append([tm, st, sarn.get(st % stations, 0.0)])
        out["gauge"] = grows
    return out
