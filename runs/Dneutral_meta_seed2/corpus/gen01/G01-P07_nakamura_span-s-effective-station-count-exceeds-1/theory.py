def predict(experiment):
    exp = experiment or {}
    inst = str(exp.get("instrument", ""))
    # station count: use supplied size if it is a true size; span's supplied
    # size, when it is only its 2000-station window, is not its effective N.
    known = {"span60": 2000, "highsarn": 2000, "highsarn2": 2500, "spanlike": 4000}
    n = None
    try:
        if exp.get("stations") is not None:
            n = int(exp.get("stations"))
    except Exception:
        n = None
    if inst == "span":
        if n is None or n <= 2000:
            n = 1000000
    elif n is None or n <= 0:
        n = known.get(inst, 2000)
    sarn = {}
    for e in exp.get("sarn", []) or []:
        if not isinstance(e, dict):
            continue
        amt = float(e.get("amount", 0.0))
        if "station" in e and e.get("station") is not None:
            st = int(e["station"])
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in e and "to" in e:
            for st in range(int(e["from"]), int(e["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    def tau0(s):
        return (1.0 + 0.03 * s) ** -0.7
    cnt = len(sarn)
    sum_tau0 = sum(tau0(v) for v in sarn.values())
    mean_tau = ((n - cnt) + sum_tau0) / n if n > 0 else 1.0
    if mean_tau <= 0:
        mean_tau = 1.0
    def tau(st):
        return tau0(sarn.get(int(st), 0.0)) / mean_tau
    duration = exp.get("duration", None)
    gates = set(int(g) for g in (exp.get("gates", []) or []))
    gate_events = []
    for k, kiv in enumerate(exp.get("kivs", []) or []):
        if not isinstance(kiv, dict):
            continue
        s0 = int(kiv.get("station", 0))
        d = int(kiv.get("direction", 1))
        t = 0.0
        if d >= 0:
            x = s0
            last = max(gates) if gates else s0
            while x <= n - 2 and x <= last:
                t += tau(x)
                if duration is not None and t > float(duration) + 1e-9:
                    break
                if x in gates:
                    gate_events.append([t, k, x, 1])
                x += 1
        else:
            x = s0
            first = min(gates) if gates else s0
            while x >= 0 and x > first:
                t += tau(x)
                if duration is not None and t > float(duration) + 1e-9:
                    break
                g = x - 1
                if g >= 0 and g in gates:
                    gate_events.append([t, k, g, -1])
                x -= 1
            # also handle a gate at s0-? loop above covers g>=first; if first==s0 no gate needed
    gate_events.sort(key=lambda r: (r[0], r[1], r[2]))
    gauge = []
    gauges = exp.get("gauges", None)
    if isinstance(gauges, dict):
        for tm in (gauges.get("times", []) or []):
            for st in (gauges.get("stations", []) or []):
                gauge.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}
