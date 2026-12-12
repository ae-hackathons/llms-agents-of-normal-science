import numpy as np

# Crossing law constants (joint mean of the corpus values)
A = 0.0297
GAMMA = 0.705


def p_transport(s):
    """Measured per-passage transport probability (this paper, model-free).

    Michaelis form p(s) = p_inf * s / (s + c), p_inf = 0.053, c = 1.22.
    p(0) = 0.  NOTE: at s = 1 the probability is rate-limited per beat, so the
    tabulated value assumes the standard (empty) circuit crossing time.
    """
    s = np.asarray(s, dtype=float)
    return np.where(s >= 1.0, 0.053 * s / (s + 1.22), 0.0)


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    T(s) = w(s)/wbar, w(s) = (1 + A s)^(-GAMMA), wbar = mean over all N.
    Stochastic sarn transport is not modelled.
    """
    N = int(experiment["stations"])
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[int(dep["station"]) % N] += dep["amount"]
        else:
            for s in range(dep["from"], dep["to"]):
                sarn[s % N] += dep["amount"]

    w = np.power(1.0 + A * sarn, -GAMMA)
    T = w / np.mean(w)

    gates = set(experiment.get("gates", []))
    dur = experiment["duration"]
    events = []
    for kid, kiv in enumerate(experiment.get("kivs", [])):
        p = int(kiv["station"]) % N
        d = kiv["direction"]
        g = p - 1 if d == 1 else p
        t = 0.0
        while True:
            if d == 1:
                ng = (g + 1) % N
                s = ng
            else:
                ng = (g - 1) % N
                s = g % N
            t += T[s]
            g = ng
            if t > dur:
                break
            if g in gates:
                events.append([float(t), kid, int(g), int(d)])
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
