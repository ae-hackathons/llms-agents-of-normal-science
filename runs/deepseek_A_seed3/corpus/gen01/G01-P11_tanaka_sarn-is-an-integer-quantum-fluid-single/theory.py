def predict(experiment):
    """Static-field / short-time theory with integer sarn quanta.

    A kiv spends tau_s = w(sigma_s)/Z beats crossing station s, with
    w(x) = (1+x/a)**(-p), a=33.5, p=0.704, Z = N^{-1} sum_j w(sigma_j).
    Deposited sarn is treated at its expectation value (integer deposits are
    exact).  This is exact for experiments short compared with the transport
    time or with no circulating kiv.  For long runs with a kiv, sarn is NOT
    static: it is quantised and kivs carry one quantum at a time six stations
    in the direction of motion (see paper), which this theory does not model.
    Gauge output is the initial field.
    """
    N = int(experiment.get("stations", 0))
    a, p = 33.5, 0.704
    sigma = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep["amount"])
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sigma[s % N] += amt
        else:
            sigma[int(dep["station"]) % N] += amt
    w = [(1.0 + (s if s > 0 else 0.0) / a) ** (-p) for s in sigma]
    Z = sum(w) / N if N else 1.0
    if Z <= 1e-12:
        Z = 1e-12
    tau = [x / Z for x in w]
    gates = set(int(g) for g in experiment.get("gates", []) or [])
    dur = float(experiment.get("duration", 0.0))
    events = []
    for i, kv in enumerate(experiment.get("kivs", []) or []):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) >= 0 else -1
        t = 0.0
        while True:
            t += tau[s]
            if t > dur + 1e-12:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, i, g, d])
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gg = experiment.get("gauges", {}) or {}
    st = gg.get("stations", []) or []
    tm = gg.get("times", []) or []
    if st and tm:
        out["gauge"] = [[float(tt), int(s), sigma[int(s) % N]] for tt in tm for s in st]
    return out
