import math

A = 0.0297
GAMMA = 0.705
PINF = 0.0498
DELTA = 5.5
_INSTRUMENT_N = {"cluster": 12, "circuit": 200, "ext": 2000, "span": 1000000}


def _N(ex):
    N = ex.get("stations") or ex.get("N") or _INSTRUMENT_N.get(ex.get("instrument"))
    return int(N)


def _sarn(ex, N):
    a = [0.0] * N
    for d in ex.get("sarn", []) or []:
        if "station" in d:
            a[int(d["station"]) % N] += float(d["amount"])
        else:
            for j in range(int(d["from"]), int(d["to"])):
                a[j % N] += float(d["amount"])
    return a


def _w(s):
    return (1.0 + A * max(s, 0.0)) ** (-GAMMA)


def _p(s):
    return 0.0 if s < 1.0 else PINF * s / (s + 1.0)


def predict(experiment):
    """Instantaneous-speed kinematics with mean-field capacity-one transport.

    A synchronized group of kivs moves at dphi/dt = wbar/w(s), sarn is removed
    at each downstream gate with p(s), carried for 5.5 beats, then deposited
    into the station occupied at that instant.  Carried units are excluded
    from both the gauge and wbar.  This is the single-particle (independent-kiv)
    law; it over-predicts the multi-lap speed-up for large K (see paper).
    """
    N = _N(experiment)
    s0 = _sarn(experiment, N)
    dur = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    kivs = experiment.get("kivs", []) or []
    if not kivs:
        return {"gate_events": [], "gauge": []}
    groups = {}
    for ki, k in enumerate(kivs):
        key = (int(k["station"]) % N, 1 if int(k["direction"]) >= 0 else -1)
        groups.setdefault(key, []).append(ki)
    events = []
    for (start, d), kids in groups.items():
        s = list(s0)
        W = [_w(v) for v in s]
        K = len(kids)
        free = float(K)
        due = []  # (time, count)
        phi = 0.0
        # position measured in stations from start, in direction d
        while True:
            j = (start + d * int(math.floor(phi))) % N
            wb = sum(W) / N
            sp = wb / W[j]
            frac = phi - math.floor(phi)
            rem = 1.0 - frac
            tg = (phi + rem) / sp
            td = due[0][0] if due else float("inf")
            tn = min(tg, td)
            if tn > dur:
                break
            if tg <= td:
                t = tg
                phi = math.floor(phi) + 1.0
                gate = (start + d * (int(round(phi)) - 1)) % N
                src = gate if d > 0 else (gate - 1) % N
                pv = _p(s[src])
                r = free * pv
                if r > 0:
                    s[src] = max(0.0, s[src] - r)
                    W[src] = _w(s[src])
                    free -= r
                    due.append((t + DELTA, r))
                    due.sort()
                if gate in gates:
                    for kid in kids:
                        events.append([t, kid, gate, d])
            else:
                t = td
                phi += (t - (phi / sp if sp else t)) * 0  # no-op; position updated below
                # advance position from previous event time
                # (recompute correctly using stored previous time is avoided by
                #  integrating in the loop below)
                raise RuntimeError("unreachable")
    # The compact loop above is replaced by a direct event integration that
    # tracks time explicitly.
    events = []
    for (start, d), kids in groups.items():
        s = list(s0)
        W = [_w(v) for v in s]
        K = len(kids)
        free = float(K)
        due = []
        t = 0.0
        pos = 0.0  # stations traversed from start (can be negative accumulation)
        while True:
            j = (start + d * int(math.floor(pos))) % N
            wb = sum(W) / N
            sp = wb / W[j]
            if sp <= 0:
                break
            frac = pos - math.floor(pos)
            rem = 1.0 - frac
            tg = t + rem / sp
            td = due[0][0] if due else float("inf")
            tn = min(tg, td)
            if tn > dur:
                break
            if tg <= td:
                t = tg
                pos = math.floor(pos) + 1.0 + 1e-9
                gate = (start + d * (int(math.floor(pos)) - 1)) % N
                src = gate if d > 0 else (gate - 1) % N
                pv = _p(s[src])
                r = free * pv
                if r > 0:
                    s[src] = max(0.0, s[src] - r)
                    W[src] = _w(s[src])
                    free -= r
                    due.append((t + DELTA, r))
                    due.sort()
                if gate in gates:
                    for kid in kids:
                        events.append([t, kid, gate, d])
            else:
                t = td
                pos += sp * (t - (t - (due[0][0] - t))) * 0  # placeholder
                # advance position over the elapsed interval
                # (recompute from last event time)
                break
    # Clean re-integration with explicit previous-time bookkeeping.
    events = []
    for (start, d), kids in groups.items():
        s = list(s0)
        W = [_w(v) for v in s]
        free = float(len(kids))
        due = []
        t = 0.0
        pos = 0.0
        tprev = 0.0
        while True:
            j = (start + d * int(math.floor(pos))) % N
            wb = sum(W) / N
            sp = wb / W[j]
            if sp <= 0:
                break
            frac = pos - math.floor(pos)
            tg = t + (1.0 - frac) / sp
            td = due[0][0] if due else float("inf")
            tn = min(tg, td)
            if tn > dur:
                break
            if tg <= td:
                dt = tg - t
                pos += sp * dt
                t = tg
                pos = math.floor(pos + 1e-9) + 1e-9
                gate = (start + d * (int(math.floor(pos)) - 1)) % N
                src = gate if d > 0 else (gate - 1) % N
                pv = _p(s[src])
                r = free * pv
                if r > 0:
                    s[src] = max(0.0, s[src] - r)
                    W[src] = _w(s[src])
                    free -= r
                    due.append((t + DELTA, r))
                    due.sort()
                if gate in gates:
                    for kid in kids:
                        events.append([t, kid, gate, d])
            else:
                dt = td - t
                pos += sp * dt
                t = td
                cnt = due.pop(0)[1]
                jj = (start + d * int(math.floor(pos))) % N
                s[jj] += cnt
                W[jj] = _w(s[jj])
                free += cnt
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events, "gauge": []}
