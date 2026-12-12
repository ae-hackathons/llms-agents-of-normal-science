import math

_TABLE = [
    (0.0, 1.0),
    (1.0, 1.020892566370778),
    (2.0, 1.0415874626200299),
    (3.0, 1.0622364325851648),
    (4.0, 1.0826834525909157),
    (5.0, 1.1034860226942935),
    (6.0, 1.1229709318974277),
    (8.0, 1.1630909374280336),
    (9.0, 1.1824034715365923),
    (10.0, 1.201342620512685),
    (12.0, 1.2411921899222642),
    (14.0, 1.2785140598191158),
    (15.0, 1.2984129498513965),
    (16.0, 1.3161843289829054),
    (18.0, 1.3541181440998364),
    (20.0, 1.3895759570009616),
    (21.0, 1.4078875492056697),
    (22.0, 1.4264948596257734),
    (24.0, 1.4625271298782592),
    (25.0, 1.479959863488502),
    (27.0, 1.5154431231464236),
    (28.0, 1.5322500325603132),
    (29.0, 1.55113550874918),
    (30.0, 1.5678330822187345),
]

def _speed(s):
    if s <= 0:
        return 1.0
    if s >= _TABLE[-1][0]:
        return 1.0 + 0.0210389125*s - 8.91978709e-05*s*s + 6.29266308e-07*s*s*s
    for i in range(len(_TABLE)-1):
        s0, v0 = _TABLE[i]
        s1, v1 = _TABLE[i+1]
        if s0 <= s <= s1:
            if s1 == s0:
                return v0
            return v0 + (v1-v0)*(s-s0)/(s1-s0)
    return 1.0

def predict(experiment):
    stations = experiment.get("stations", 2000)
    try:
        stations = int(stations)
    except Exception:
        stations = 2000
    sarn = {}
    for dep in experiment.get("sarn") or []:
        if not isinstance(dep, dict):
            continue
        if "station" in dep:
            st = int(dep["station"]); amt = float(dep.get("amount", 0.0))
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st] = sarn.get(st, 0.0) + amt
    gates = set()
    for g in experiment.get("gates") or []:
        try:
            gates.add(int(g))
        except Exception:
            pass
    duration = experiment.get("duration")
    if duration is None:
        duration = float("inf")
    else:
        duration = float(duration)
    gauge_out = []
    gauges = experiment.get("gauges")
    if gauges:
        try:
            gst = gauges.get("stations", []) or []
            gtm = gauges.get("times", []) or []
            for tm in gtm:
                for st in gst:
                    gauge_out.append([float(tm), int(st), float(sarn.get(int(st), 0.0))])
        except Exception:
            gauge_out = []
    events = []
    for idx, kiv in enumerate(experiment.get("kivs") or []):
        pos = int(kiv["station"]); direction = int(kiv["direction"])
        if direction not in (1, -1):
            direction = 1 if direction > 0 else -1
        t = 0.0
        for _ in range(stations + 5):
            dest = pos + direction
            if dest < 0 or dest >= stations:
                break
            dt = 1.0 / _speed(float(sarn.get(pos, 0.0)))
            t += dt
            if t > duration:
                break
            gate = pos if direction == 1 else dest
            if gate in gates:
                events.append([t, int(idx), int(gate), int(direction)])
            pos = dest
    out = {"gate_events": events}
    if gauge_out:
        out["gauge"] = gauge_out
    return out
