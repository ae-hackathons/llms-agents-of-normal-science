import math

def _tau_loc(a):
    a = float(a)
    if a <= 0.0:
        return 1.0
    return (1.0 + 0.030 * a) ** (-0.700)

def predict(experiment):
    exp = experiment or {}
    n = int(exp.get("stations") or 1000000)
    if n <= 0:
        n = 1000000
    sarn = {}
    for dep in exp.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % n
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            a = int(dep["from"]); b = int(dep["to"])
            step = 1 if b >= a else -1
            for st in range(a, b, step):
                key = st % n
                sarn[key] = sarn.get(key, 0.0) + amt
    # Mean of tau_loc over ALL stations of the circuit.
    total = float(n - len(sarn))  # undeposited stations have tau_loc = 1
    for amt in sarn.values():
        total += _tau_loc(amt)
    mean_tau = total / n
    if mean_tau <= 0:
        mean_tau = 1.0
    def tau_obs(station):
        return _tau_loc(sarn.get(station % n, 0.0)) / mean_tau
    gates = set(int(g) % n for g in (exp.get("gates") or []))
    duration = exp.get("duration")
    duration = float(duration) if duration is not None else None
    events = []
    for idx, kiv in enumerate(exp.get("kivs") or []):
        x = int(kiv["station"]) % n
        d = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0
        # Safety bound; laboratory durations keep this far below it.
        max_steps = 4000000
        for _ in range(max_steps):
            t += tau_obs(x)
            if duration is not None and t > duration:
                break
            g = x if d == 1 else (x - 1) % n
            if g in gates:
                events.append([t, idx, g, d])
            x = (x + d) % n
            if duration is None and not gates:
                break
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = exp.get("gauges") or {}
    if gauges:
        for tm in gauges.get("times") or []:
            tm = float(tm)
            if duration is not None and tm > duration:
                continue
            for st in gauges.get("stations") or []:
                st = int(st)
                gauge.append([tm, st, float(sarn.get(st % n, 0.0))])
    return {"gate_events": events, "gauge": gauge}
