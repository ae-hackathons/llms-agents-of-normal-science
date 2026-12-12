import math

# 1/f(a)^2 - 1, compromise fit to G01-P02, G01-P03, G01-P04, G01-P05
# and the refined low-a values of this paper.
_B = 0.0423232
_C = 2.18536e-4
_D = -4.76e-7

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
    """Noise-free gate events and static gauge readings under
    tau_j = f(A_j) / <f>, with <f> = (1/N) sum over the whole circuit."""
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

    extra = 0.0
    for a in sarn.values():
        extra += _f(a) - 1.0
    mf = (N + extra) / float(N)
    if mf <= 0.0:
        mf = 1.0

    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))

    events = []
    for ki, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) >= 0 else -1
        t = 0.0
        steps = 0
        while steps < 2000000:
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
