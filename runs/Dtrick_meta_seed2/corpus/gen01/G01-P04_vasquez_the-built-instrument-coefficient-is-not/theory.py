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
    built = inst in ("deep60", "clone_span_a", "clone_mid45")
    # global slowing on built instruments only: log G = c * sum_i log(1+0.03 S_i)
    c = 2.8e-4
    sumlog = sum(math.log1p(0.03 * v) for v in sarn.values() if v > 0)
    G = math.exp(c * sumlog) if built else 1.0

    def transit(station):
        S = sarn.get(int(station), 0.0)
        t0 = (1.0 + 0.030 * S) ** (-0.70) if S > 0 else 1.0
        return t0 * G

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
