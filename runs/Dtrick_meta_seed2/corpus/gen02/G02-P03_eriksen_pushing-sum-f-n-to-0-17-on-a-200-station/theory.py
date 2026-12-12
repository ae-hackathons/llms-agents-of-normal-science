import math

def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s = int(dep["station"]); sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 1e18))
    inst = str(experiment.get("instrument", "span"))
    built = inst != "span"
    def T0(S):
        return (1.0 + 0.030 * S) ** (-0.70) if S > 0 else 1.0
    # Global factor is reciprocal mean-normalisation with round deficit f,
    # validated at sumf/N up to 0.17; local T0 is round to ~3e-4.
    sumf = sum(1.0 - T0(v) for v in sarn.values() if v > 0)
    if built and stations > 0:
        denom = 1.0 - sumf / float(stations)
        G = 1.0 / denom if denom > 0 else 1.0
    else:
        G = 1.0
    def transit(station):
        return T0(sarn.get(int(station), 0.0)) * G
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0
        while 0 <= pos < stations:
            nxt = pos + direction
            if nxt < 0 or nxt >= stations:
                break
            t += transit(pos)
            if t > duration:
                break
            gate = pos if direction > 0 else pos - 1
            if gate in gates:
                events.append([t, k, gate, direction])
            pos = nxt
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times", []) or []:
            for ss in gauges.get("stations", []) or []:
                gauge.append([float(tt), int(ss), float(sarn.get(int(ss), 0.0))])
    return {"gate_events": events, "gauge": gauge}
