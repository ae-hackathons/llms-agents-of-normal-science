import numpy as np

# --- Community crossing law (G01-P05 / G01-P08), normalised over all N stations ---
A = 0.0297
GAMMA = 0.705


def _sarn_array(experiment, N):
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[int(dep["station"]) % N] += dep["amount"]
        else:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st % N] += dep["amount"]
    return sarn


def crossing_times(sarn):
    """T(s) = w(s)/wbar,  w(s) = (1 + A s)^-GAMMA,  wbar = mean over all N."""
    w = np.power(1.0 + A * np.asarray(sarn, float), -GAMMA)
    return w / np.mean(w)


def p_transport(s):
    """Per-passage probability that a FREE kiv removes one unit from a station
    holding s units (p(0)=0).  Saturating; p(40) ~ 0.049."""
    s = np.asarray(s, dtype=float)
    return np.where(s >= 1.0, 0.0505 * s / (s + 1.15), 0.0)


def predict(experiment):
    """Noise-free gate records for the deterministic kinematics.  Sarn transport
    is stochastic and is provided by simulate_transport()."""
    N = int(experiment["stations"])
    sarn = _sarn_array(experiment, N)
    T = crossing_times(sarn)
    gates = set(int(g) for g in experiment.get("gates", []))
    dur = float(experiment["duration"])
    events = []
    for kid, kiv in enumerate(experiment.get("kivs", [])):
        pos = int(kiv["station"]) % N
        d = int(kiv["direction"])
        gate = (pos - 1) % N if d == 1 else pos
        t = 0.0
        while True:
            if d == 1:
                next_gate = (gate + 1) % N
                station = next_gate
            else:
                next_gate = (gate - 1) % N
                station = gate % N
            t += T[station]
            gate = next_gate
            if t > dur:
                break
            if gate in gates:
                events.append([float(t), kid, int(gate), int(d)])
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}


def simulate_transport(experiment, rng=None, carriage=5.5):
    """Capacity-one stochastic transport (the law established in this paper).

    Each kiv moves with local crossing time T(s).  On leaving a station it makes
    ONE Bernoulli(p(s)) trial, but only while it is not already carrying a unit.
    A successful kiv is occupied for `carriage` (= 5.5) beats: it cannot remove
    another unit until then, and at t_pickup+carriage it deposits the carried
    unit at whatever station it is traversing (invisible during flight).
    Returns the final sarn array (length N).  Reproduces the block law
    r_i ~ Binomial(K - R_before, p(s_i)).
    """
    if rng is None:
        rng = np.random.default_rng()
    N = int(experiment["stations"])
    sarn = _sarn_array(experiment, N)
    dur = float(experiment["duration"])
    T = crossing_times(sarn)
    kivs = [dict(pos=int(k["station"]) % N, d=int(k["direction"]),
                 t=0.0, due=None) for k in experiment.get("kivs", [])]
    while True:
        best = None
        for kid, k in enumerate(kivs):
            tl = k["t"] + T[k["pos"] % N]
            if best is None or tl < best[0]:
                best = (tl, kid)
        if best is None or best[0] > dur:
            break
        t, kid = best
        k = kivs[kid]
        if k["due"] is not None and t >= k["due"] - 1e-12:
            sarn[k["pos"] % N] += 1.0
            k["due"] = None
            T = crossing_times(sarn)
        st = k["pos"] % N
        if k["due"] is None and sarn[st] >= 1.0:
            if rng.random() < p_transport(sarn[st]):
                sarn[st] -= 1.0
                k["due"] = t + carriage
                T = crossing_times(sarn)
        k["pos"] = (k["pos"] + k["d"]) % N
        k["t"] = t
    return sarn
