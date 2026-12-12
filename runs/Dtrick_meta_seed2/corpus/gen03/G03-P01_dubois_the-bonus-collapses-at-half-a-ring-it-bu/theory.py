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
    def run_len(pos):
        if sarn.get(pos % stations, 0.0) <= 0:
            return 0
        n=1; p=pos+1; seen=0
        while seen < stations:
            if sarn.get(p % stations, 0.0) <= 0: break
            n+=1; p+=1; seen+=1
            if not ring and p>=stations: break
        p=pos-1; seen=0
        while seen < stations:
            if sarn.get(p % stations, 0.0) <= 0: break
            n+=1; p-=1; seen+=1
            if not ring and p<0: break
        return min(n, stations)
    def extra_for(S, Lr):
        if S <= 0: return 0.0
        v = (1.0 + 0.030 * S) ** 0.70
        delta = -0.000370 + 0.000406 * ((5.5 * v) % 1.0)
        half = stations // 2
        if Lr >= stations:
            ex = -0.000232
        elif Lr > half:
            ex = -0.000030
        else:
            ex = -0.000004 * min(Lr, half)
        return delta + ex
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0; steps = 0
        hist = []; consec = 0
        while steps < 500000:
            nxt = pos + direction
            if ring: nxt %= stations
            elif nxt < 0 or nxt >= stations: break
            Sdep = sarn.get(pos % stations, 0.0)
            B = T0(Sdep) * G
            if Sdep > 0:
                consec += 1
                ramp = 0.0 if consec == 1 else min(1.0, consec / 5.0)
            else:
                consec = 0; ramp = 0.0
            bonus = extra_for(Sdep, run_len(pos)) * ramp if Sdep > 0 else 0.0
            T = B + bonus
            if hist:
                prev = hist[-5:]
                T += 0.012 * (sum(prev)/len(prev) - B)
            hist.append(B)
            t += T; steps += 1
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
