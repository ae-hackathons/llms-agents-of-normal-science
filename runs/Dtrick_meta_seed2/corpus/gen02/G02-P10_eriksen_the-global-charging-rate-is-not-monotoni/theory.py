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
    # contiguous sarn run (in travel order, wrapping on rings) containing each station:
    # bonus charging rate decreases with total sarn in that run (contiguity, G02-P10)
    def run_total(pos, direction):
        tot = 0.0; p = pos; seen = 0
        while seen < stations:
            v = sarn.get(p % stations, 0.0)
            if v <= 0:
                break
            tot += v; seen += 1
            p += direction
            if ring and p % stations == pos % stations:
                break
        return tot
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0; steps = 0
        q = 0.0
        while steps < 500000:
            nxt = pos + direction
            if ring:
                nxt %= stations
            elif nxt < 0 or nxt >= stations:
                break
            Sdep = sarn.get(pos % stations, 0.0)
            B = T0(Sdep) * G
            beta = 0.00011 if ring else 0.00005
            T = B - beta * q
            t += T; steps += 1
            if Sdep > 0:
                rt = run_total(pos, direction)
                rho = 5.0 * (1000.0 / max(rt, 1.0)) if rt > 0 else 1.0
                rho = min(max(rho, 0.02), 1.0)
                q = min(5.0, q + rho)
            else:
                q = max(0.0, q - 1.0)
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
