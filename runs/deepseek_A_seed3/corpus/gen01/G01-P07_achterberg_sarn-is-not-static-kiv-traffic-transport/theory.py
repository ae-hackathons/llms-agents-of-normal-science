def predict(experiment):
    """Instantaneous static-field law (valid while sarn transport is negligible).

    A kiv spends tau_s = w(sigma_s)/Z beats crossing station s, with
    w(x) = (1 + x/32.3)**(-0.683) and Z the arithmetic mean of w over all N
    stations.  NOTE: kiv traffic slowly transports sarn in jumps of six
    stations (G01-P07), so this is exact only for durations short compared
    with the transport time.
    """
    N = int(experiment["stations"])
    sigma = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep["amount"])
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sigma[s % N] += amt
        else:
            sigma[int(dep["station"]) % N] += amt
    a, p = 32.3, 0.683
    w = [(1.0 + s / a) ** (-p) for s in sigma]
    Z = sum(w) / N
    if Z <= 0.0:
        Z = 1.0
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
