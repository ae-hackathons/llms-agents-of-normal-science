import numpy as np

# Community crossing law: T(s) = w(s)/wbar, w=(1+a s)^(-gamma)
A = 0.0297
GAMMA = 0.705

# Per-passage transport probability, this paper: Michaelis fit to s=1..8
P_INF = 0.0527
C = 1.25


def p_transport(s):
    """Per-passage probability that a kiv removes one unit from a station
    holding s units.  Depends on local sarn alone (per passage, not per
    beat), p(0)=0."""
    s = np.asarray(s, dtype=float)
    p = P_INF * s / (s + C)
    return np.where(s >= 1.0, p, 0.0)


def predict(experiment):
    """Noise-free gate records on a closed circuit of N stations.

    T(s) = w(s)/wbar with w(s)=(1+A s)^(-GAMMA), wbar the mean over all N
    stations, so every lap takes exactly N beats.  Sarn transport does not
    alter the kinematics; it is stochastic and is sampled per passage from
    p_transport(s), so it is not part of the deterministic gate record.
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
    wbar = float(np.mean(w))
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
                nxt = (gate + 1) % N
                station = nxt
            else:
                nxt = (gate - 1) % N
                station = gate % N
            t += T[station]
            gate = nxt
            if t > dur:
                break
            if gate in gates:
                events.append([t, kid, gate, d])
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
