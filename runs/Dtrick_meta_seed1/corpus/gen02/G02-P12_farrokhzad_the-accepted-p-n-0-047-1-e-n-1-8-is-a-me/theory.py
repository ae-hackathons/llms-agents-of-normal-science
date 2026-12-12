import math

def predict(experiment):
    # Bare gate times: tau(n) = (1+0.03 n) ** -0.7 (G01-P03).
    # Hops are stochastic: per-kiv sequential Bernoulli roll at each
    # cell exit with p(remaining n) = 0.050 * n / (n + 0.9) (this
    # paper; exponential 0.045*(1-exp(-n/1.2)) is statistically
    # indistinguishable on current data). Single carry slot per kiv,
    # invisible 5.5-beat carry, drop into the cell then occupied.
    # The old p(n)=0.047*(1-exp(-n/1.8)) is refuted (Delta logL ~57).
    # Hops are not deterministically predictable here.
    stations = experiment.get("stations") or 2000
    amount = {}
    for dep in experiment.get("sarn") or []:
        a = float(dep.get("amount", 0))
        if "station" in dep:
            s = int(dep["station"]); amount[s] = amount.get(s, 0.0) + a
        elif "from" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                amount[s] = amount.get(s, 0.0) + a

    def dt_of(s):
        A = amount.get(s, 0.0)
        if A <= 0:
            return 1.0
        lo = int(math.floor(A)); frac = A - lo

        def f(n):
            return (1.0 + 0.03 * n) ** (-0.7)

        if frac == 0:
            return f(lo)
        return (1.0 - frac) * f(lo) + frac * f(lo + 1)

    duration = experiment.get("duration", None)
    gates_req = experiment.get("gates")
    gates_set = set(int(g) for g in gates_req) if gates_req is not None else None
    events = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        start = int(kv["station"]); direction = int(kv["direction"])
        cell = start; t = 0.0
        while 0 <= cell < stations:
            t += dt_of(cell)
            if duration is not None and t > float(duration) + 1e-9:
                break
            gate = cell if direction == 1 else cell - 1
            if gates_set is None:
                if 0 <= gate <= stations - 2:
                    events.append([t, ki, gate, direction])
            elif gate in gates_set:
                events.append([t, ki, gate, direction])
            cell += direction
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges:
        gro = []
        for tm in gauges.get("times") or []:
            for st in gauges.get("stations") or []:
                gro.append([float(tm), int(st), float(amount.get(int(st), 0.0))])
        out["gauge"] = gro
    return out
