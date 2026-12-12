import numpy as np

# Community crossing law (G01-P08): T(s) = w(s)/wbar, w=(1+a s)^(-gamma)
A = 0.0297
GAMMA = 0.705

# Model-free per-passage transport probability of this paper:
# Michaelis interpolation p(s) = p_inf * s / (s + c), fitted to the
# no-transport assay points s=1..40 (p_inf=0.0504, c=1.04).
P_INF = 0.0504
C = 1.04


def p_transport(s):
    """Measured per-passage probability that a kiv removes a unit from a
    station holding s units.  p(0)=0.  Interpolation of the model-free
    measurements of this paper (scatter ~0.003 at low s)."""
    s = np.asarray(s, dtype=float)
    p = P_INF * s / (s + C)
    return np.where(s >= 1.0, p, 0.0)


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Local crossing time T(s) = w(s) / wbar, w(s) = (1 + A s)^(-GAMMA),
    wbar = (1/N) sum_j w(s_j); hence sum_s T(s) = N and every lap takes
    exactly N beats.  Sarn deposits must be integers (integer amounts are
    realised exactly).  Stochastic transport is not modelled here; use
    p_transport(s) for the per-passage probability.
    """
    N = int(experiment["stations"])

    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[int(dep["station"]) % N] += dep["amount"]
        else:
            for st in range(int(dep["from"]), int(dep["to"])):
                sarn[st % N] += dep["amount"]

    w = np.power(1.0 + A * sarn, -GAMMA)
    wbar = np.mean(w)
    T = w / wbar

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
                events.append([t, kid, gate, d])

    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
