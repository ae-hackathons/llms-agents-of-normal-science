import math

# Local dwell function f(a) obtained by combining G01-P02 (a<=30),
# G01-P03 (a=35..50) and the f(50) ratio measurement of this paper.
_B = 0.0422159151
_C = 0.000227033387
_D = -5.75972585e-7

# Circuit sizes of instruments whose request omits a "stations" field.
_INSTRUMENT_SIZE = {
    "span": 1000000,
    "ring10": 10,
    "ring20": 20,
    "ring40b": 40,
    "band100": 100,
    "band1000": 1000,
}


def _f(a):
    if a <= 0.0:
        return 1.0
    den = 1.0 + _B * a + _C * a * a + _D * a * a * a
    if den < 1e-9:
        den = 1e-9
    return 1.0 / math.sqrt(den)


def _size(experiment):
    N = experiment.get("stations")
    if N is None:
        N = _INSTRUMENT_SIZE.get(experiment.get("instrument"), 10)
    return int(N)


def predict(experiment):
    """Noise-free gate events and static gauge readings.

    The circuit has N stations. All of them enter the sarn normalization,
    including stations outside an instrument's usable window; those are
    empty (f(0)=1). Sarn deposits are treated by their expected values
    (the laboratory stochastically rounds fractional amounts).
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
                s = s % N
                sarn[s] = sarn.get(s, 0.0) + x

    # <f> = 1 + (1/N) sum_sites (f(A_s) - 1); the sum runs over all sites.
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
            rows.append([float(tt), int(st), sarn.get(int(st) % N, 0.0)])
    out["gauge"] = rows
    return out
