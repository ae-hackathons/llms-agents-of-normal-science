import numpy as np

# Community crossing law (G01-P08): T(s)=w(s)/wbar, w=(1+a s)^(-gamma)
A = 0.0297
GAMMA = 0.705

# Per-passage transport probability, interpolation of the model-free scan of
# this paper: p(s) = p_inf * s/(s+c), fit to s=1..8 (spread and simultaneous).
P_INF = 0.049
C = 1.0


def p_transport(s):
    """Per-passage probability that one kiv removes one unit from a station
    holding s units.  p(0)=0.  Independent of crossing time (this paper)."""
    s = np.asarray(s, dtype=float)
    return np.where(s >= 1.0, P_INF * s / (s + C), 0.0)


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Local crossing time T(s) = w(s)/wbar, w(s) = (1 + A s)^(-GAMMA),
    wbar = (1/N) sum_j w(s_j); hence sum_s T(s) = N and every lap is N beats.
    Stochastic sarn transport is not modelled here; use p_transport(s).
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
