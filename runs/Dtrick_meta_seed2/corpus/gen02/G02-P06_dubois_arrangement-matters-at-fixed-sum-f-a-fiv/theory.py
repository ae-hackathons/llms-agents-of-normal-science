import math

def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]) % stations; sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s % stations] = sarn.get(s % stations, 0.0) + float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 1e18))
    inst = str(experiment.get("instrument", "span"))
    ring = inst != "span"
    def T0(S):
        if S <= 0: return 1.0
        # true interior value at S=10 is 0.8318 vs round 0.83222; approximate by small offset
        return (1.0 + 0.030 * S) ** (-0.70) - 0.00048 * min(S, 10.0) / 10.0
    sumf = sum(1.0 - ((1.0 + 0.030 * v) ** (-0.70)) for v in sarn.values() if v > 0)
    G = 1.0 / (1.0 - sumf / float(stations)) if (ring and stations > 0 and sumf < stations) else 1.0
    # base transit per departure station, in travel order per kiv (history is per-kiv)
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0; steps = 0
        hist = []  # previous base transits, most recent last
        while steps < 500000:
            nxt = pos + direction
            if ring:
                nxt %= stations
            elif nxt < 0 or nxt >= stations:
                break
            B = T0(sarn.get(pos % stations, 0.0)) * G
            if hist:
                prev = hist[-5:]
                T = B + 0.012 * (sum(prev) / len(prev) - B)
            else:
                T = B
            hist.append(B)
            t += T; steps += 1
            if t > duration:
                break
            gate = pos if direction > 0 else (pos - 1) % stations if ring else pos - 1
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
