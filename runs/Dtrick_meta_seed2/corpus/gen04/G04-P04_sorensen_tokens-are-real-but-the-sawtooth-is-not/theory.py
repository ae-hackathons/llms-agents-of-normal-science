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
    sumf = sum(1.0 - T0(v) for v in sarn.values() if v > 0)
    G = 1.0 / (1.0 - sumf / float(stations)) if (ring and stations > 0 and sumf < stations) else 1.0
    from collections import Counter
    kivs = experiment.get("kivs", []) or []
    cnt = Counter((int(k["station"]), int(k["direction"])) for k in kivs)
    events = []
    for k, kiv in enumerate(kivs):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0
        n_co = cnt[(pos, direction)]
        steps = 0
        while steps < 500000:
            nxt = pos + direction
            if ring: nxt %= stations
            elif nxt < 0 or nxt >= stations: break
            # dwell at destination station nxt (gate interval pos->nxt measures station nxt)
            Sdest = sarn.get(nxt % stations, 0.0)
            B = T0(Sdest) * G
            q = 0.0
            if Sdest > 0:
                v = (1.0 + 0.030 * Sdest) ** 0.70 / G
                q = (-451.0 + 398.0 * ((5.5 * v) % 1.0)) * 1e-6
                # pack/token deposits switch on after ~7-8 travelled stations
                if n_co > 1 and steps >= 7:
                    q += -430.0 * (n_co - 1) * 1e-6
            t += B * (1.0 + q); steps += 1
            if t > duration: break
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
