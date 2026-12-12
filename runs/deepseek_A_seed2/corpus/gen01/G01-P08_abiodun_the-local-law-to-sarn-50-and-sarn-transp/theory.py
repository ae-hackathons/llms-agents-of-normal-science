import numpy as np

A = 0.0297
GAM = 0.7053


def predict(experiment):
    """Noise-free gate records for kivs on a closed circuit of N stations.

    Local crossing law  T(s) = w(s)/mean(w),  w(s) = (1 + A*s)**(-GAM),
    mean over all N stations, so sum_s T(s) = N and uniform sarn -> T = 1.
    Kivs are independent.  Stochastic sarn transport is not modelled;
    carried sarn is invisible and deposits follow the kiv's fixed-time
    carriage, which is not a deterministic function of the request.
    """
    N = int(experiment["stations"])
    sarn = np.zeros(N, dtype=float)
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[int(dep["station"]) % N] += float(dep["amount"])
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s % N] += float(dep["amount"])

    w = (1.0 + A * sarn) ** (-GAM)
    T = w / w.mean()

    gates = set(int(g) for g in experiment.get("gates", []))
    dur = float(experiment["duration"])

    events = []
    for kid, kiv in enumerate(experiment.get("kivs", [])):
        p = int(kiv["station"]) % N
        d = 1 if kiv["direction"] >= 0 else -1
        g = (p - 1) % N if d == 1 else p % N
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

    out = {"gate_events": events}
    gaug = experiment.get("gauges") or {}
    stations = gaug.get("stations") or []
    times = gaug.get("times") or []
    if stations and times:
        rows = []
        for tt in sorted(times):
            for st in stations:
                rows.append([float(tt), int(st) % N, float(sarn[int(st) % N])])
        out["gauge"] = rows
    return out
