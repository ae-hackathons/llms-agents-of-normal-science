import math

_C = 5.61
_PHI = 0.90
_A = 4.69e-4
_B = 0.30e-4

_KNOWN_STATIONS = {"span": 2000, "hi3000": 2000, "twinspan": 2000, "win500": 2000, "big4000": 4000, "halfwindow2000": 2000, "mid1000full": 1000, "offset2000": 2000, "dense500": 500, "strong500": 500, "verran500": 500}

def _tau0_exp(a):
    if a <= 0:
        return 1.0
    n = math.floor(a)
    f = a - n
    if f < 1e-12:
        return 1.0 / ((1.0 + 0.03 * a) ** 0.7)
    t_n = 1.0 if n == 0 else 1.0 / ((1.0 + 0.03 * n) ** 0.7)
    t_n1 = 1.0 / ((1.0 + 0.03 * (n + 1)) ** 0.7)
    return (1.0 - f) * t_n + f * t_n1

def predict(experiment):
    instrument = experiment.get("instrument")
    stations = experiment.get("stations")
    if stations is None:
        stations = _KNOWN_STATIONS.get(instrument, 2000)
    stations = int(stations or 2000)
    sarn = [0.0] * stations
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if dep.get("station") is not None:
            st = int(dep["station"])
            if 0 <= st < stations:
                sarn[st] += amt
        elif dep.get("from") is not None:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(max(a, 0), min(b, stations)):
                sarn[st] += amt
    tau0 = [_tau0_exp(x) for x in sarn]
    native_span = (instrument is None or instrument == "span")
    if native_span:
        mean = 1.0
    else:
        mean = sum(tau0) / float(stations) if stations else 1.0
    tau = []
    for i, x in enumerate(sarn):
        t = tau0[i] / mean if mean != 0 else tau0[i]
        if x > 0 and t > 0:
            v_eff = 1.0 / t
            frac = (_C * v_eff + _PHI) % 1.0
            delta = _B + _A * (1.0 - frac)
            t = t * (1.0 - delta)
        tau.append(t)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = experiment.get("duration", None)
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]); direction = int(kiv["direction"])
        t = 0.0; st = start
        while 0 <= st < stations:
            t += tau[st]
            if duration is not None and t > float(duration) + 1e-9:
                break
            if direction > 0:
                if st in gates:
                    events.append([t, kiv_idx, st, 1])
                st += 1
                if st >= stations:
                    if native_span:
                        break
                    st = 0
            else:
                gate = (st - 1) % stations if not native_span else st - 1
                if gate in gates:
                    events.append([t, kiv_idx, gate, -1])
                st -= 1
                if st < 0:
                    if native_span:
                        break
                    st = stations - 1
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
