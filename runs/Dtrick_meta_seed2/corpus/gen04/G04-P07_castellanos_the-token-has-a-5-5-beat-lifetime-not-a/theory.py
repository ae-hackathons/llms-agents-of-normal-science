import math
def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % stations
            sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s % stations] = sarn.get(s % stations, 0.0) + float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 1e18))
    inst = str(experiment.get("instrument", "span"))
    ring = inst != "span"
    def T0(S):
        return (1.0 + 0.030 * S) ** (-0.70) if S > 0 else 1.0
    def v(S):
        return (1.0 + 0.030 * S) ** 0.70 if S > 0 else 1.0
    sumf = sum(1.0 - T0(x) for x in sarn.values() if x > 0)
    G = 1.0 / (1.0 - sumf / float(stations)) if (ring and stations > 0 and sumf < stations) else 1.0
    kivs = experiment.get("kivs", []) or []
    from collections import Counter
    cnt = Counter((int(k["station"]), int(k["direction"])) for k in kivs)
    tau = 5.5
    r_drop = 0.023
    events = []
    for k, kiv in enumerate(kivs):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0
        n_co = cnt[(pos, direction)]
        steps = 0
        while steps < 500000:
            nxt = pos + direction
            if ring:
                nxt %= stations
            elif nxt < 0 or nxt >= stations:
                break
            Sdest = sarn.get(nxt % stations, 0.0)
            dwell = T0(Sdest) * G
            # expected drop saving at this station: drop falls tau after a pickup,
            # D = ceil(tau / dwell) stations later, e into the drop dwell,
            # remaining progress (1 - e/dwell) finishes at rate v(S+1)/G
            sav = 0.0
            if Sdest > 0:
                x = tau / dwell
                D = int(math.ceil(x - 1e-9))
                e = tau - (D - 1) * dwell
                if e < 0: e = 0.0
                if e > dwell: e = dwell
                total = e + (1.0 - e / dwell) * dwell * (v(Sdest) / v(Sdest + 1.0))
                sav = max(0.0, dwell - total)
                # no drop can occur before the first carry completes (release empty)
                if steps < D:
                    sav = 0.0
            # expected saving per station: own+co-located drops, linear in pack size
            exp_sav = r_drop * n_co * sav
            if exp_sav > dwell * 0.5:
                exp_sav = dwell * 0.5
            t += dwell - exp_sav
            steps += 1
            if t > duration:
                break
            gate = pos if direction > 0 else ((pos - 1) % stations if ring else pos - 1)
            if gate in gates:
                events.append([t, k, gate, direction])
            pos = nxt
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times", []) or []:
            for ss in gauges.get("stations", []) or []:
                gauge.append([float(tt), int(ss), float(sarn.get(int(ss) % stations, 0.0))])
    return {"gate_events": events, "gauge": gauge}
