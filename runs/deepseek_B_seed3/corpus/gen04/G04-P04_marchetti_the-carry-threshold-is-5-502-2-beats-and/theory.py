import math, heapq

_INSTRUMENT_STATIONS = {"span":1000000,"ring20":20,"r5a":5,"r40a":40,
                        "win60":60,"r6b":6,"r7b":7,"r8b":8,"r40k50":40}
T_STAR = 5.502          # beats after departure from the pickup station
P_MAX  = 0.050          # pickup saturation amplitude

def _f(a):
    return 1.0 if a <= 0 else (1.0 + 0.03*a)**(-0.70)

def _p(a):
    return 0.0 if a <= 0 else P_MAX*a/(a + 1.0)

def _field(exp, N):
    dep = {}
    for d in exp.get("sarn", []) or []:
        if d.get("station") is not None:
            s = int(d["station"]) % N
            dep[s] = dep.get(s, 0.0) + float(d.get("amount", 0.0))
        elif d.get("from") is not None:
            a0 = int(d["from"]); b = int(d.get("to")); x = float(d.get("amount", 0.0))
            for s in range(a0, b):
                ss = s % N; dep[ss] = dep.get(ss, 0.0) + x
    return dep

def predict(experiment):
    """Mean-field transport with instantaneous global normalisation.
    a[s] is the expected (continuous) sarn field.  A carrier that has picked up
    a fraction of a unit releases it during the first cell dwell at which the
    elapsed time since pickup reaches T*; pickup is per passage with p(a).
    Gate events are noise-free kiv departures; the gauge is the expected sarn
    at the requested stations and times."""
    exp = experiment or {}
    N = int(exp.get("stations") or _INSTRUMENT_STATIONS.get(exp.get("instrument"), 2000))
    dep = _field(exp, N)
    a = [dep.get(j, 0.0) for j in range(N)]
    duration = float(exp.get("duration", 0.0))
    gates = set(int(g) % N for g in (exp.get("gates") or []))

    def F():
        return sum(_f(v) for v in a) / float(N)
    def tau(s):
        return _f(a[s % N]) / F()

    pq = []; seq = 0
    for ki, kv in enumerate(exp.get("kivs") or []):
        pos = int(kv.get("station", 0)) % N
        dr = 1 if int(kv.get("direction", 1)) > 0 else -1
        heapq.heappush(pq, (tau(pos), seq, ki, pos, dr, 0.0, 0.0)); seq += 1

    gs = exp.get("gauges") or {}
    gstations = [int(s) % N for s in (gs.get("stations") or [])]
    gtimes = sorted(set(float(t) for t in (gs.get("times") or [])))
    gi = 0; gsnap = {}

    def flush_until(t):
        nonlocal gi
        while gi < len(gtimes) and gtimes[gi] < t:
            gsnap[gtimes[gi]] = list(a); gi += 1

    gate_events = []; steps = 0
    while pq and steps < 3000000:
        t, _, ki, pos, dr, carry, acc = heapq.heappop(pq)
        if t > duration:
            continue
        steps += 1
        flush_until(t)
        s = pos % N
        if carry > 0:
            acc2 = acc + tau(s)
            if acc2 >= T_STAR:
                a[s] += carry; carry = 0.0; acc = 0.0
            else:
                acc = acc2
        g = s if dr == 1 else (s - 1) % N
        if g in gates:
            gate_events.append([round(t, 6), ki, g, dr])
        if carry < 1.0:
            pk = (1.0 - carry) * _p(a[s])
            if pk > 0:
                take = min(pk, a[s]); a[s] -= take
                if carry == 0.0:
                    acc = 0.0
                carry += take
        npos = (pos + dr) % N
        heapq.heappush(pq, (t + tau(npos), seq, ki, npos, dr, carry, acc)); seq += 1
        flush_until(t + 1e-12)

    for tm in gtimes:
        if tm not in gsnap:
            gsnap[tm] = list(a)
    gate_events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": gate_events}
    g = []
    for st in gstations:
        for tm in (gs.get("times") or []):
            g.append([tm, st, round(gsnap.get(float(tm), a)[st], 6)])
    if g:
        out["gauge"] = g
    return out
