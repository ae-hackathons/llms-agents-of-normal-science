import math
import heapq

_B = 0.0422000313
_C = 0.000229216422
_D = -6.41944651e-7

QMAX = 0.0513
A0 = 3.34

_INSTRUMENT_SIZE = {"span": 1000000, "ring10": 10, "ring20": 20,
                    "ring40b": 40, "band100": 100, "band1000": 1000,
                    "ring10h": 10}


def _f(a):
    if a <= 0.0:
        return 1.0
    den = 1.0 + _B * a + _C * a * a + _D * a * a * a
    return 1.0 / math.sqrt(max(den, 1e-9))


def _rate(a):
    return QMAX * (1.0 - math.exp(-a / A0))


def _build_sarn(experiment, N):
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
    return sarn


def _mean_f(sarn, N):
    return (N + sum(_f(a) - 1.0 for a in sarn.values())) / float(N)


def predict(experiment):
    N = int(experiment.get("stations") or
            _INSTRUMENT_SIZE.get(experiment.get("instrument"), 10))
    sarn = _build_sarn(experiment, N)
    init = dict(sarn)
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))
    kivs = list(experiment.get("kivs", []) or [])

    def dwell(p):
        mf = _mean_f(sarn, N)
        if mf <= 0.0:
            mf = 1.0
        return _f(sarn.get(p, 0.0)) / mf

    state = [{"p": int(kv["station"]) % N,
              "d": 1 if int(kv["direction"]) >= 0 else -1}
             for kv in kivs]
    heap = []
    for i, k in enumerate(state):
        heapq.heappush(heap, (dwell(k["p"]), i))

    events = []
    changes = {}
    rate = {}
    while heap:
        t, i = heapq.heappop(heap)
        if t > duration + 1e-12:
            continue
        k = state[i]
        p = k["p"]
        g = p if k["d"] == 1 else (p - 1) % N
        if g in gates:
            events.append([t, i, g, k["d"]])
        a = sarn.get(p, 0.0)
        if a > 0.0:
            if p not in rate:
                rate[p] = _rate(a)
            dq = min(a, rate[p])
            sarn[p] = a - dq
            changes.setdefault(p, []).append((t, dq))
        k["p"] = (p + k["d"]) % N
        heapq.heappush(heap, (t + dwell(k["p"]), i))

    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}

    gg = experiment.get("gauges") or {}
    rows = []
    for tt in (gg.get("times", []) or []):
        for stn in (gg.get("stations", []) or []):
            stn = int(stn) % N
            val = init.get(stn, 0.0)
            for (tc, dq) in changes.get(stn, []):
                if tc <= tt:
                    val -= dq
            rows.append([float(tt), stn, max(val, 0.0)])
    out["gauge"] = rows
    return out
