import numpy as np

# Crossing law constants from G01-P08 (joint fit of G01-P06 + G01-P08 probes)
A = 0.0297
GAMMA = 0.705


def p_transport(s):
    """Measured per-passage transport probability (this paper, spread-beam assay).

    p(s) = p_inf * s / (s + c), with p_inf=0.051, c=1.06.
    Values for integer s >= 1; p(0)=0 (no transport from an empty station).
    """
    s = np.asarray(s, dtype=float)
    p = 0.051 * s / (s + 1.06)
    return np.where(s >= 1.0, p, 0.0)


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Local crossing time T(s) = w(s) / wbar, w(s) = (1 + A s)^(-GAMMA),
    wbar = (1/N) sum_j w(s_j).  Hence sum_s T(s) = N and every lap takes
    exactly N beats.  Stochastic sarn transport is not modelled here; use
    p_transport(s) for the measured per-passage probability.
    """
    N = int(experiment["stations"])

    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[dep["station"]] += dep["amount"]
        else:
            for s in range(dep["from"], dep["to"]):
                sarn[s] += dep["amount"]

    w = np.power(1.0 + A * sarn, -GAMMA)
    wbar = np.mean(w)
    T = w / wbar

    gates = set(experiment.get("gates", []))
    dur = experiment["duration"]

    events = []
    for kid, kiv in enumerate(experiment.get("kivs", [])):
        p = kiv["station"]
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
                events.append([t, kid, g, d])

    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
