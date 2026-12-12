def predict(experiment):
    """Global sarn speed law with circuit-mean normalisation.

    A kiv crosses station s in tau_s = w(sigma_s)/Z beats, with
    w(x) = (1 + x/a) ** (-p_s), a = 33.5, p_s = 0.704, and
    Z = N^{-1} sum_j w(sigma_j), so the mean station time over a full lap is
    one beat.  This is exact for no-kiv experiments and for times short
    compared with the transport time.  Sarn transport is NOT modelled here:
    with circulating kivs sarn is quantised and moves in six-station jumps,
    and a moved quantum is off-station for ~6 beats (see the paper).  Gauge
    output is therefore the initial deposited field.
    """
    N = int(experiment.get("stations", 0))
    a, ps = 33.5, 0.704
    sigma = [0.0] * N
    for dep in experiment.get("sarn", []) or []:
        amt = float(dep["amount"])
        if "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                sigma[s % N] += amt
        else:
            sigma[int(dep["station"]) % N] += amt
    w = [(1.0 + (s if s > 0 else 0.0) / a) ** (-ps) for s in sigma]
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
