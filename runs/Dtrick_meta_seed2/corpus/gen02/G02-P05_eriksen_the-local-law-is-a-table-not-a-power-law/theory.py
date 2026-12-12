import math

# Measured local transit table on span (G02-P05), T_obs at uniform S.
_TABLE = {
    0.5: 0.989480, 1.0: 0.979404, 2.0: 0.959933, 3.0: 0.941390,
    4.0: 0.923766, 5.0: 0.906380, 6.0: 0.890257, 7.0: 0.874738,
    8.0: 0.859914, 9.0: 0.845777, 10.0: 0.832114, 11.0: 0.818977,
    12.0: 0.806331, 14.0: 0.782058, 15.0: 0.770704, 16.0: 0.759838,
    18.0: 0.739012, 20.0: 0.719550, 30.0: 0.637971,
}
_KEYS = sorted(_TABLE)

def _T_round(S):
    return (1.0 + 0.030 * S) ** (-0.70) if S > 0 else 1.0

def _T_local(S):
    if S <= 0:
        return 1.0
    if S in _TABLE:
        return _TABLE[S]
    if S < _KEYS[0]:
        # linear from (0,1) to first point
        return 1.0 + (_TABLE[_KEYS[0]] - 1.0) * (S / _KEYS[0])
    if S > _KEYS[-1]:
        return _T_round(S)
    # linear interpolation between table points
    for a, b in zip(_KEYS, _KEYS[1:]):
        if a <= S <= b:
            t = (S - a) / (b - a)
            return _TABLE[a] * (1 - t) + _TABLE[b] * t
    return _T_round(S)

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
    ring = inst != "span"
    # Global factor uses the ROUND deficit, not 1 - T_table (G02-P05 Claim 3)
    sumf = sum(1.0 - _T_round(v) for v in sarn.values() if v > 0)
    if ring and stations > 0:
        denom = 1.0 - sumf / float(stations)
        G = 1.0 / denom if denom > 0 else 1.0
    else:
        G = 1.0
    def transit(station):
        return _T_local(sarn.get(int(station), 0.0)) * G
    events = []
    for k, kiv in enumerate(experiment.get("kivs", []) or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"]); t = 0.0; steps = 0
        while steps < 500000:
            nxt = pos + direction
            if ring:
                nxt %= stations
            elif nxt < 0 or nxt >= stations:
                break
            t += transit(pos)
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
                gauge.append([float(tt), int(ss), float(sarn.get(int(ss), 0.0))])
    return {"gate_events": events, "gauge": gauge}
