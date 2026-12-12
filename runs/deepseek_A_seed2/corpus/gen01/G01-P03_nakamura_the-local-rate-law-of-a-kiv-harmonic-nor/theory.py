import numpy as np

# Empirical local rate r(s) = 1 + A*s + B*s^2.
A = 0.02035
B = -5.2e-5


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Model: local speed proportional to r(s)=1+A*s+B*s^2, normalised so
    that one lap takes exactly N beats:
        H = N / sum_j 1/r(s_j)
        T(s) = H / r(s)
    Stochastic sarn transfers (s -> s+6) are not modelled.
    """
    N = experiment["stations"]

    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[dep["station"]] += dep["amount"]
        else:
            for s in range(dep["from"], dep["to"]):
                sarn[s] += dep["amount"]

    r = 1.0 + A * sarn + B * sarn * sarn
    r = np.where(r > 1e-9, r, 1e-9)
    H = N / np.sum(1.0 / r)
    T = H / r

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
