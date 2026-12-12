import math, heapq
from collections import Counter

_ANCH = {0:1.0, 1:0.979347, 2:0.959904, 3:0.94151, 4:0.92319, 5:0.90638,
 6:0.89031, 7:0.87500, 8:0.86017, 9:0.84586, 10:0.83209, 11:0.81923,
 12:0.80614, 13:0.79378, 14:0.78228, 15:0.77106, 16:0.76008, 17:0.74949,
 18:0.73933, 19:0.72940, 20:0.71962, 21:0.71024, 22:0.70139, 23:0.69237,
 24:0.68478, 25:0.67606, 26:0.66806, 27:0.66018, 28:0.65245, 29:0.64522,
 30:0.63836, 40:0.57590, 45:0.54976, 48:0.53670, 50:0.52689, 55:0.50566,
 60:0.48726}
_KEYS = sorted(_ANCH)
_INSTRUMENT_SIZE = {"span":1000000,"ring10":10,"ring20":20,"ring40b":40,
 "band100":100,"band1000":1000,"ring10h":10}
DELTA = 1.25e-4
HOP = 6
PINF = 0.050
A0 = 2.5
ASHIFT = 0.6

def _f(a):
    if a <= 0: return 1.0
    if a >= _KEYS[-1]:
        x0, x1 = _KEYS[-2], _KEYS[-1]
        return _ANCH[x1] + (a - x1) * (_ANCH[x1] - _ANCH[x0]) / (x1 - x0)
    lo, hi = 0, len(_KEYS) - 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if _KEYS[m] <= a: lo = m
        else: hi = m
    x0, x1 = _KEYS[lo], _KEYS[hi]
    return _ANCH[x0] + (a - x0) * (_ANCH[x1] - _ANCH[x0]) / (x1 - x0)

def _p(a):
    if a <= 0: return 0.0
    return PINF * (1.0 - math.exp(-(a + ASHIFT) / A0))

def _size(e):
    N = e.get("stations")
    if N is None: N = _INSTRUMENT_SIZE.get(e.get("instrument"), 10)
    return int(N)

def predict(experiment):
    N = _size(experiment)
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        x = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]) % N; sarn[s] = sarn.get(s, 0.0) + x
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                s %= N; sarn[s] = sarn.get(s, 0.0) + x
    init = dict(sarn)
    def mf():
        tot = N
        for v in sarn.values():
            if v > 1e-12: tot += _f(v) - 1.0
        return tot / float(N)
    kivs = experiment.get("kivs", []) or []
    grp = Counter()
    for kv in kivs:
        grp[(int(kv["station"]) % N, 1 if int(kv["direction"]) >= 0 else -1)] += 1
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0.0))
    gg = experiment.get("gauges") or {}
    gtimes = sorted(set(float(t) for t in (gg.get("times", []) or [])))
    gstations = [int(s) % N for s in (gg.get("stations", []) or [])]
    changes = []; events = []; heap = []
    for ki, kv in enumerate(kivs):
        s = int(kv["station"]) % N; d = 1 if int(kv["direction"]) >= 0 else -1
        heapq.heappush(heap, (0.0, ki, s, d, grp[(s, d)], 0, ()))
    guard = 0
    while heap and guard < 4000000:
        guard += 1
        t, ki, s, d, n, ph, cargo = heapq.heappop(heap)
        if ph == 0:
            a = sarn.get(s, 0.0); newcargo = list(cargo)
            if a > 1e-12:
                q = _p(a)
                if q > 0:
                    sarn[s] = a - q
                    if sarn[s] <= 1e-12: sarn.pop(s, None)
                    changes.append((t, s, -q)); newcargo.append(((s + HOP * d) % N, q))
            keep = []
            for tgt, amt in newcargo:
                if tgt == s:
                    sarn[s] = sarn.get(s, 0.0) + amt; changes.append((t, s, amt))
                else:
                    keep.append((tgt, amt))
            newcargo = tuple(keep)
            a2 = sarn.get(s, 0.0)
            dwell = _f(a2) / mf()
            if a2 > 0 and n > 1: dwell -= DELTA * (n - 1)
            if dwell < 1e-3: dwell = 1e-3
            heapq.heappush(heap, (t + dwell, ki, s, d, n, 1, newcargo))
        else:
            if t <= duration + 1e-12:
                g = s if d == 1 else (s - 1) % N
                if g in gates: events.append([t, ki, g, d])
            heapq.heappush(heap, (t, ki, (s + d) % N, d, n, 0, cargo))
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    rows = []
    for tt in gtimes:
        for stn in gstations:
            val = init.get(stn, 0.0)
            for (tc, sc, dq) in changes:
                if sc == stn and tc < tt - 1e-15: val += dq
            rows.append([tt, stn, max(val, 0.0)])
    return {"gate_events": events, "gauge": rows}
