import math

# Exact kinematic constants of the crossing law (G01-P06, G01-P08):
#   w(s) = (1 + a*s)^(-gamma),   wbar = (1/N) * sum_j w(s_j),
#   T(s) = w(s)/wbar,  lap = N beats exactly.
_A = 0.0297
_GAMMA = 0.705
_INSTRUMENT_N = {"cluster": 12, "circuit": 200, "ext": 2000, "span": 1000000}


def predict(experiment):
    """Return noise-free gate events for a laboratory experiment.

    experiment is a lab request plus a 'stations' field giving the instrument
    size.  Only kiv kinematics are modelled (transport does not perturb kiv
    trajectories).  Result: {"gate_events": [[time, kiv, gate, direction], ...]}.
    """
    N = experiment.get("stations", None)
    if N is None:
        N = experiment.get("N", None)
    if N is None:
        N = _INSTRUMENT_N.get(experiment.get("instrument"), None)
    if N is None:
        raise ValueError("instrument size unknown")
    N = int(N)

    sarn = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[int(dep["station"]) % N] += float(dep["amount"])
        else:
            a = int(dep["from"])
            b = int(dep["to"])
            for j in range(a, b):
                sarn[j % N] += float(dep["amount"])

    w = [(1.0 + _A * s) ** (-_GAMMA) for s in sarn]
    wbar = sum(w) / N
    T = [wi / wbar for wi in w]

    duration = float(experiment.get("duration", 0.0))
    gates = experiment.get("gates", None)
    gset = set(int(g) for g in gates) if gates else None

    events = []
    for kidx, kiv in enumerate(experiment.get("kivs", []) or []):
        st = int(kiv["station"]) % N
        d = 1 if int(kiv["direction"]) >= 0 else -1
        t = 0.0
        while True:
            t += T[st]
            if t > duration + 1e-9:
                break
            gate = st if d == 1 else (st - 1) % N
            if gset is None or gate in gset:
                events.append([t, kidx, gate, d])
            st = (st + d) % N
            if len(events) > 400000:
                break
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events, "gauge": []}
