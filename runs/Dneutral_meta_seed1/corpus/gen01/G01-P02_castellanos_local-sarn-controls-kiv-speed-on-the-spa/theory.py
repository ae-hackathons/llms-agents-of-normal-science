import math

A_COEF = 0.0423576
B_COEF = 0.00020983

def _velocity(s):
    v2 = 1.0 + A_COEF * s + B_COEF * s * s
    return math.sqrt(v2) if v2 > 0 else 1.0

def predict(experiment):
    stations = int(experiment.get("stations", 2000))
    sarn = [0.0] * stations
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"])
            if 0 <= st < stations:
                sarn[st] += amt
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(max(a, 0), min(b, stations)):
                sarn[st] += amt
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = experiment.get("duration", None)
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs", []) or []):
        start = int(kiv["station"]); direction = int(kiv["direction"])
        t = 0.0
        if direction > 0:
            st = start
            while 0 <= st < stations:
                t += 1.0 / _velocity(sarn[st])
                if duration is not None and t > float(duration) + 1e-9:
                    break
                if st in gates:
                    events.append([t, kiv_idx, st, 1])
                st += 1
        else:
            st = start
            while 0 <= st < stations:
                t += 1.0 / _velocity(sarn[st])
                if duration is not None and t > float(duration) + 1e-9:
                    break
                gate = st - 1
                if gate in gates:
                    events.append([t, kiv_idx, gate, -1])
                st -= 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges", None)
    if gauges:
        rows = []
        for tm in gauges.get("times", []):
            for st in gauges.get("stations", []):
                st_i = int(st)
                reading = sarn[st_i] if 0 <= st_i < stations else 0.0
                rows.append([float(tm), st_i, float(reading)])
        out["gauge"] = rows
    return out
