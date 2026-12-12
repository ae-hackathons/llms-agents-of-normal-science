def predict(experiment):
    # instrument size N
    N = experiment.get("stations")
    if N is None:
        inst = experiment.get("instrument")
        N = 10 if inst == "ring10" else 1000000
    N = int(N)

    def f(x):
        if x >= 0:
            den = 1.0 + x / 50.0 - (x ** 3) / 750000.0
            if den < 0.05:
                den = 0.05
            return 1.0 / den
        else:
            return 1.0 - x / 74.0

    # build sarn field
    sarn = [0.0] * N
    for dep in experiment.get("sarn", []):
        a = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]) % N
            sarn[s] += a
        else:
            lo = int(dep["from"])
            hi = int(dep["to"])
            for s in range(lo, hi):
                sarn[s % N] += a
    total = sum(sarn)
    m = total / float(N)

    gates = set(int(g) for g in experiment.get("gates", []))
    duration = float(experiment.get("duration", 0.0))

    events = []
    for ki, kv in enumerate(experiment.get("kivs", [])):
        s = int(kv["station"]) % N
        d = 1 if int(kv["direction"]) >= 0 else -1
        t = 0.0
        # guard against runaway loops
        maxsteps = int(duration / 0.0 if False else 1000000)
        steps = 0
        while steps < maxsteps:
            t += f(sarn[s] - m)
            if t > duration + 1e-12:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([t, ki, g, d])
            s = (s + d) % N
            steps += 1
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": events}
