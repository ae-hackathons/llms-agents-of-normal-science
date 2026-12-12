import math

# Measured anchors from this paper (vacuum-first block geometry).
_ANCH = {
    0: 1.0,
    1: 0.978735, 2: 0.959375, 3: 0.940978, 4: 0.923523,
    5: 0.904558, 6: 0.888580, 7: 0.873235, 8: 0.858575,
    9: 0.844677, 10: 0.831228, 20: 0.719661, 25: 0.675389,
    30: 0.638999, 35: 0.606926, 40: 0.576003, 45: 0.549741,
    50: 0.526898, 55: 0.505076, 60: 0.486295,
}
_KEYS = sorted(_ANCH)

_INSTRUMENT_SIZE = {
    "span": 1000000,
    "ring10": 10,
    "ring20": 20,
    "ring10h": 10,
    "ring40b": 40,
    "band100": 100,
    "band1000": 1000,
}

def _f(a):
    """Linear interpolation through measured integer-sarn anchors."""
    if a <= 0:
        return 1.0
    if a >= _KEYS[-1]:
        # linear extrapolation using the last two anchors
        x0, x1 = _KEYS[-2], _KEYS[-1]
        y0, y1 = _ANCH[x0], _ANCH[x1]
        return y1 + (a - x1) * (y1 - y0) / (x1 - x0)
    # locate interval
    lo, hi = 0, len(_KEYS) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if _KEYS[mid] <= a:
            lo = mid
        else:
            hi = mid
    x0, x1 = _KEYS[lo], _KEYS[hi]
    y0, y1 = _ANCH[x0], _ANCH[x1]
    return y0 + (a - x0) * (y1 - y0) / (x1 - x0)

def _size(experiment):
    N = experiment.get("stations")
    if N is None:
        N = _INSTRUMENT_SIZE.get(experiment.get("instrument"), 10)
    return int(N)

def predict(experiment):
    """Noise-free gate events and static gauge readings.

    Implements tau_j = f(A_j)/<f> over the entire closed circuit, with the
    measured interpolation table above. Fractional deposits are treated by
    their expected values; the laboratory stochastically rounds them.
    """
    N = _size(experiment)
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        x = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + x
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                s %= N
                sarn[s] = sarn.get(s, 0.0) + x

    # <f> = 1 + (1/N) sum_sites (f(A_s) - 1)
    extra = 0.0
    for a in sarn.values():
        extra += _f(a) - 1.0
    mf = (N + extra) / float(N)
    if mf <= 0.0:
        mf = 1.0

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))
    max_steps = int(duration * 10.0) + 100

    events = []
    for ki, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) >= 0 else -1
        t = 0.0
        steps = 0
        while steps < max_steps:
            t += _f(sarn.get(s, 0.0)) / mf
            if t > duration + 1e-12:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, ki, g, d])
            s = (s + d) % N
            steps += 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))

    out = {"gate_events": events}

    gg = experiment.get("gauges") or {}
    rows = []
    for tt in (gg.get("times", []) or []):
        for st in (gg.get("stations", []) or []):
            rows.append([float(tt), int(st) % N, sarn.get(int(st) % N, 0.0)])
    out["gauge"] = rows
    return out
