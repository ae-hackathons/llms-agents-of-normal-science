def predict(experiment):
    # Law: step from station u takes tau = 1/v(s_u), v=(1+0.03*s)**0.70.
    # Gate event when the step crosses the gate: forward u->u+1 crosses gate u,
    # backward u->u-1 crosses gate u-1. Time is cumulative arrival time.
    stations = experiment.get("stations") or 1000000
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if not isinstance(dep, dict):
            continue
        amt = dep.get("amount", 0)
        if "station" in dep:
            sarn[dep["station"] % stations] = sarn.get(dep["station"] % stations, 0) + amt
        elif "from" in dep and "to" in dep:
            a, b = dep["from"], dep["to"]
            for s in range(a, b):
                sarn[s % stations] = sarn.get(s % stations, 0) + amt
    gates = set(experiment.get("gates", []) or [])
    duration = experiment.get("duration", 4000)
    events = []
    for ki, kiv in enumerate(experiment.get("kivs", []) or []):
        start = kiv.get("station", 0)
        d = kiv.get("direction", 1)
        # unwrapped position coordinate: station index of its starting station
        u = start
        t = 0.0
        # simulate step by step; duration bounds steps (v <= ~1.6)
        max_steps = int(duration * 2) + 100
        for _ in range(max_steps):
            s = sarn.get(u % stations, 0.0)
            tau = 1.0 / ((1.0 + 0.03 * s) ** 0.70)
            t += tau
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
