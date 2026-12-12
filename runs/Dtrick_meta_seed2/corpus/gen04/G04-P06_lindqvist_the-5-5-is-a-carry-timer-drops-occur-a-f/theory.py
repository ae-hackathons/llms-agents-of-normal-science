import math

def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % stations
            sarn[s] = sarn.get(s % stations, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s % stations] = sarn.get(s % stations, 0.0) + float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 1e18))
    inst = str(experiment.get("instrument", "span"))
    ring = inst != "span"
    def T0(S):
        return (1.0 + 0.030 * S) ** (-0.70) if S > 0 else 1.0
    # global factor from initial deposit (round reciprocal built-ring law)
    sumf = sum(1.0 - T0(v) for v in sarn.values() if v > 0)
    G = 1.0 / (1.0 - sumf / float(stations)) if (ring and stations > 0 and sumf < stations) else 1.0
    H = 0.045          # pickup hazard per station when not carrying
    THRESH = 5.5       # carry-timer threshold in beats
    events = []
    # process kivs in order: earlier kivs' expected drops raise sarn for later ones
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0
        p_not = 1.0
        # carrying cohorts: list of [elapsed_beats, probability]
        cohorts = []
        steps = 0
        while steps < 500000:
            nxt = pos + direction
            if ring:
                nxt %= stations
            elif nxt < 0 or nxt >= stations:
                break
            Sdest = sarn.get(nxt % stations, 0.0)
            base = T0(Sdest) * G
            dev = 0.0
            new_cohorts = []
            # cohorts carrying into this station's dwell
            for e, p in cohorts:
                if p <= 0:
                    continue
                if e + base >= THRESH:
                    # drop inside this dwell: overshoot fraction of full step
                    frac = (e + base - THRESH) / base
                    frac = min(max(frac, 0.0), 1.0)
                    step = (T0(Sdest) - T0(Sdest + 1.0)) * G
                    dev += p * (-frac * step)
                    # after drop: not carrying (a pickup this station is
                    # second-order; fold it into p_not)
                    p_not += p
                else:
                    new_cohorts.append([e + base, p])
            cohorts = new_cohorts
            dwell = base + dev
            t += dwell; steps += 1
            if t > duration:
                break
            gate = pos if direction > 0 else ((pos - 1) % stations if ring else pos - 1)
            if gate in gates:
                events.append([t, k, gate, direction])
            # pickup after the dwell, only when not carrying: prob H*p_not
            if p_not > 0 and Sdest > 0:
                pp = H * p_not
                cohorts.append([0.0, pp])
                p_not -= pp
            pos = nxt
        # note: expected gauge output uses initial sarn (drops/pickups are
        # stochastic; only their timing effect on dwells is modelled)
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times", []) or []:
            for ss in gauges.get("stations", []) or []:
                gauge.append([float(tt), int(ss), float(sarn.get(int(ss) % stations, 0.0))])
    return {"gate_events": events, "gauge": gauge}
