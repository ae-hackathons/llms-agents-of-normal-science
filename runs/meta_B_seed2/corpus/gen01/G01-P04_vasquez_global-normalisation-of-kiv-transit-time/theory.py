import math

def _T(s):
    s = float(s)
    if s <= 0.0:
        return 1.0
    return (1.0 + s / 33.023156) ** -0.695318

def predict(experiment):
    exp = experiment or {}
    N = int(exp.get("stations") or 1000000)
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % N
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                key = st % N
                sarn[key] = sarn.get(key, 0.0) + amt
    # Global normalisation: mean of T over ALL N stations (0 sarn -> T=1 elsewhere)
    sum_T = (N - len(sarn)) * 1.0 + sum(_T(v) for v in sarn.values())
    mean_T = sum_T / N if N > 0 else 1.0
    if mean_T <= 0:
        mean_T = 1.0
    gates = set(int(g) % N for g in (exp.get("gates") or []))
    duration = float(exp.get("duration", 0.0))
    events = []
    for idx, kiv in enumerate(exp.get("kivs") or []):
        x = int(kiv["station"]) % N
        d = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0
        for _ in range(1000000):
            tau = _T(sarn.get(x, 0.0)) / mean_T
            t += tau
            if t > duration:
                break
            g = x if d == 1 else (x - 1) % N
            if g in gates:
                events.append([t, idx, g, d])
            x = (x + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if gauges:
        rows = []
        for tm in gauges.get("times") or []:
            tm = float(tm)
            if tm > duration:
                continue
            for st in gauges.get("stations") or []:
                st = int(st)
                rows.append([tm, st, float(sarn.get(st % N, 0.0))])
        out["gauge"] = rows
    return out
