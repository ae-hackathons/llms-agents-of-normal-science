import numpy as np

A = 0.0296
GAM = 0.7057


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Crossing time of station s:  T(s) = w(s)/mean(w),  w(s) = (1 + A*s)**(-GAM)
    with the mean over all N stations, so sum_s T(s) = N.
    Kivs are independent; stochastic sarn transport is not modelled.
    """
    N = experiment["stations"]
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[int(dep["station"]) % N] += dep["amount"]
        else:
            for s in range(dep["from"], dep["to"]):
                sarn[s % N] += dep["amount"]

    w = (1.0 + A * sarn) ** (-GAM)
    T = w / w.mean()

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
                events.append([float(t), kid, g, int(d)])
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
