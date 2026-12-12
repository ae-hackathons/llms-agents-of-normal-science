import numpy as np

# Community crossing law (G01-P08 / G01-P05): T(s) = w(s)/wbar,
# w(s) = (1 + A s)^(-GAMMA), normalised over all N stations.
A = 0.0297
GAMMA = 0.705

# Model-free per-passage transport probabilities measured in this paper:
# p(1)=0.02478, p(3)=0.03649, p(8)=0.05134, plateau ~0.048.
_P_S = np.array([1.0, 3.0, 8.0, 20.0])
_P_V = np.array([0.02478, 0.03649, 0.05134, 0.0487])


def p_transport(s):
    """Per-passage probability that a kiv removes one unit from a station
    holding s units.  p(0)=0.  Log-linear interpolation of the measured
    points; transport is a gate-triggered per-passage event, NOT a rate."""
    s = np.asarray(s, dtype=float)
    out = np.where(s >= 1.0, np.interp(np.log(np.maximum(s, 1.0)),
                                       np.log(_P_S), _P_V), 0.0)
    return out


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    T(s) = w(s)/wbar, w(s) = (1 + A s)^(-GAMMA), wbar = mean over all N
    stations; every lap therefore takes exactly N beats.  Stochastic sarn
    transport is not modelled deterministically; use p_transport(s) for the
    per-passage probability of a gate-triggered removal.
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
    T = w / np.mean(w)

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
