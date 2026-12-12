import numpy as np

ALPHA = 0.0185


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Model (claims 3-5 of the paper): crossing station s takes
    T(s) = 1 + ALPHA*(sbar - s) beats, where sbar is the mean sarn over
    all N stations, so that sum_s T(s) = N and every lap lasts N beats.
    Kivs move independently; the stochastic sarn hops of claim 7 are not
    modelled.
    """
    N = experiment["stations"]

    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[dep["station"]] += dep["amount"]
        else:
            for s in range(dep["from"], dep["to"]):
                sarn[s] += dep["amount"]

    sbar = sarn.mean()
    T = [1.0 + ALPHA * (sbar - s) for s in sarn]

    gates = set(experiment.get("gates", []))
    dur = experiment["duration"]

    events = []
    for kid, kiv in enumerate(experiment.get("kivs", [])):
        p = kiv["station"]
        d = kiv["direction"]
        # virtual gate just behind the kiv at t = 0
        g = p - 1 if d == 1 else p
        t = 0.0
        while True:
            if d == 1:
                ng = (g + 1) % N
                s = ng            # station traversed between the two gates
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
