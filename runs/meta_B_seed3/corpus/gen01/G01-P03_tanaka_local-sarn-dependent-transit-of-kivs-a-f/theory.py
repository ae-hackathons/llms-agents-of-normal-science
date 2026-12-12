def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sarn = {}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s = int(dep["station"]); amt = float(dep.get("amount", 0.0))
            sarn[s % N] = sarn.get(s % N, 0.0) + amt
        elif "from" in dep and "to" in dep:
            amt = float(dep.get("amount", 0.0))
            a = int(dep["from"]); b = int(dep["to"])
            for s in range(a, b):
                sarn[s % N] = sarn.get(s % N, 0.0) + amt
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for kiv_id, kiv in enumerate(experiment.get("kivs") or []):
        s = int(kiv["station"]) % N
        d = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0
        while t < duration:
            S = sarn.get(s, 0.0)
            t += (1.0 + 0.0318 * S) ** (-2.0/3.0)
            if t > duration:
                break
            gate = s if d == 1 else (s - 1) % N
            if gate in gates_wanted:
                events.append([t, kiv_id, gate, d])
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": events}
