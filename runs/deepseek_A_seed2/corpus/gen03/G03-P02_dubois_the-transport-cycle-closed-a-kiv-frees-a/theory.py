import math

_A = 0.0297
_GAMMA = 0.705
_PINF = 0.0498
_C = 1.0
_CARRIAGE = 5.55
_INSTRUMENT_N = {"cluster": 12, "circuit": 200, "ext": 2000, "span": 1000000}


def _nstations(experiment):
    N = experiment.get("stations", None)
    if N is None:
        N = experiment.get("N", None)
    if N is None:
        N = _INSTRUMENT_N.get(experiment.get("instrument"))
    return int(N)


def _sarn_array(experiment, N):
    sarn = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[int(dep["station"]) % N] += float(dep["amount"])
        else:
            for j in range(int(dep["from"]), int(dep["to"])):
                sarn[j % N] += float(dep["amount"])
    return sarn


def _w(s):
    return (1.0 + _A * s) ** (-_GAMMA)


def crossing_times(sarn):
    w = [_w(s) for s in sarn]
    wbar = sum(w) / len(w)
    return [x / wbar for x in w]


def p_transport(s):
    """Per-passage pickup probability p(s) = 0.0498 s/(s+1)."""
    if s < 1.0:
        return 0.0
    return _PINF * s / (s + _C)


def predict(experiment):
    """Noise-free gate events from T(s)=w(s)/wbar, w=(1+0.0297 s)^(-0.705).

    Transport is stochastic, so the gauge is left empty; use
    simulate_transport() for the stochastic sarn evolution.  Gate times use
    the initial sarn: transport changes the global normalisation by about 1%
    over 15 loaded stations (see paper), a small known correction.
    """
    N = _nstations(experiment)
    sarn = _sarn_array(experiment, N)
    T = crossing_times(sarn)
    gset = set(int(g) for g in experiment.get("gates", []) or []) or None
    dur = float(experiment.get("duration", 0.0))
    events = []
    for kid, kiv in enumerate(experiment.get("kivs", []) or []):
        st = int(kiv["station"]) % N
        d = 1 if int(kiv["direction"]) >= 0 else -1
        t = 0.0
        while True:
            t += T[st]
            if t > dur + 1e-9:
                break
            gate = st if d == 1 else (st - 1) % N
            if gset is None or gate in gset:
                events.append([t, kid, gate, d])
            st = (st + d) % N
            if len(events) > 400000:
                break
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events, "gauge": []}


def simulate_transport(experiment, seed=0):
    """Full capacity-one stochastic transport, returning the final sarn array.

    Each free kiv crossing the downstream gate of a station holding s removes
    one unit with probability p(s), is occupied for _CARRIAGE beats, deposits
    at the station it is traversing when that interval ends, and then returns
    to the free pool (so it can pick up again).  Carried units are invisible.
    """
    import random as _random
    rng = _random.Random(seed)
    N = _nstations(experiment)
    sarn = _sarn_array(experiment, N)
    dur = float(experiment.get("duration", 0.0))
    kivs = [dict(pos=int(k["station"]) % N,
                 d=1 if int(k["direction"]) >= 0 else -1,
                 t=0.0, due=None)
            for k in experiment.get("kivs", []) or []]
    T = crossing_times(sarn)
    steps = 0
    while kivs:
        times = [k["t"] + T[k["pos"] % N] for k in kivs]
        i = min(range(len(kivs)), key=lambda j: times[j])
        t = times[i]
        if t > dur + 1e-12:
            break
        k = kivs[i]
        if k["due"] is not None and t >= k["due"] - 1e-12:
            sarn[k["pos"] % N] += 1.0
            k["due"] = None
            T = crossing_times(sarn)
        if k["due"] is None and sarn[k["pos"] % N] >= 1.0:
            if rng.random() < p_transport(sarn[k["pos"] % N]):
                sarn[k["pos"] % N] -= 1.0
                k["due"] = t + _CARRIAGE
                T = crossing_times(sarn)
        k["pos"] = (k["pos"] + k["d"]) % N
        k["t"] = t
        steps += 1
        if steps > 500000:
            break
    return sarn
