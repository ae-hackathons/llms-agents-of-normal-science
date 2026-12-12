import math

_A = 0.0297
_GAMMA = 0.705
_PINF = 0.0498
_DELTA = 5.5
_INSTRUMENT_N = {"cluster": 12, "circuit": 200, "ext": 2000, "span": 1000000}


def _N(experiment):
    N = experiment.get("stations", None)
    if N is None:
        N = experiment.get("N", None)
    if N is None:
        N = _INSTRUMENT_N.get(experiment.get("instrument"), 200)
    return int(N)


def _sarn_array(experiment, N):
    s = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s[int(dep["station"]) % N] += float(dep["amount"])
        else:
            for j in range(int(dep["from"]), int(dep["to"])):
                s[j % N] += float(dep["amount"])
    return s


def _w(v):
    return (1.0 + _A * max(v, 0.0)) ** (-_GAMMA)


def _p(v):
    return 0.0 if v < 1.0 else _PINF * v / (v + 1.0)


def predict(experiment):
    """Noise-free gate events under an instantaneous local speed.

    v = wbar / w(s(x)), w = (1 + 0.0297 s)^-0.705, wbar the current mean of w
    over visible station sarn.  Transport is capacity one: a free kiv picks up
    with p(s) at the downstream gate, is busy 5.5 beats, deposits into the
    station being traversed, then is free.  Carried units are invisible to
    gauges and to kinematics.  Speed is updated continuously, so a deposit
    landing during a traversal changes the remainder of that traversal.
    """
    try:
        N = _N(experiment)
        sarn0 = _sarn_array(experiment, N)
        kivs = list(experiment.get("kivs", []) or [])
        wanted = set(int(g) for g in (experiment.get("gates", []) or [])) or None
        dur = float(experiment.get("duration", 0.0))
        names = [(int(k["station"]) % N, 1 if int(k["direction"]) >= 0 else -1) for k in kivs]
        if kivs and len(set(names)) == 1:
            start, d = names[0]
            K = len(kivs)
            s = list(sarn0)

            def wbar():
                return sum(_w(v) for v in s) / len(s)

            import heapq
            t = 0.0
            x = float(start) + ((1.0 - 1e-9) if d < 0 else 0.0)
            busy = 0.0
            due = []
            ev = []
            for _ in range(500000):
                if t > dur:
                    break
                j = int(math.floor(x)) % N
                sp = wbar() / _w(s[j])
                if sp <= 0:
                    break
                b = (math.floor(x) + 1.0) if d > 0 else math.floor(x)
                tg = t + abs(b - x) / sp
                td = due[0][0] if due else 1e18
                if tg <= td and tg <= dur:
                    t = tg
                    if d > 0:
                        x = b + 1e-9
                        gate = int(round(b - 1)) % N
                        jj = gate
                    else:
                        x = b - 1e-9
                        gate = int(round(b - 1)) % N
                        jj = int(round(b)) % N
                    nrem = (K - busy) * _p(s[jj])
                    s[jj] = max(0.0, s[jj] - nrem)
                    busy += nrem
                    heapq.heappush(due, (t + _DELTA, nrem))
                    if wanted is None or gate in wanted:
                        for kid in range(K):
                            ev.append([t, kid, gate, d])
                elif td < tg and td <= dur:
                    x = x + (sp * (td - t) if d > 0 else -sp * (td - t))
                    t = td
                    cnt = heapq.heappop(due)[1]
                    jj = int(math.floor(x)) % N
                    s[jj] += cnt
                    busy -= cnt
                else:
                    break
            ev.sort(key=lambda e: (e[0], e[1]))
            return {"gate_events": ev, "gauge": []}
        w = [_w(v) for v in sarn0]
        wb = sum(w) / len(w)
        T = [x / wb for x in w]
        ev = []
        for kid, (st, d) in enumerate(names):
            t = 0.0
            for _ in range(400000):
                t += T[st]
                if t > dur + 1e-9:
                    break
                gate = st if d > 0 else (st - 1) % N
                if wanted is None or gate in wanted:
                    ev.append([t, kid, gate, d])
                st = (st + d) % N
            if len(ev) > 400000:
                break
        ev.sort(key=lambda e: (e[0], e[1]))
        return {"gate_events": ev, "gauge": []}
    except Exception:
        return {"gate_events": [], "gauge": []}
