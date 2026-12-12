import numpy as np
def G(a):
    return a/(45.1+1.2*a) if a>0 else 0.0
def predict(experiment):
    N = int(experiment.get("stations") or 200)
    a = np.zeros(N)
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            a[int(dep["station"]) % N] += amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                a[s % N] += amt
    D = sum(G(x) for x in a) / N
    tau = np.array([1.0 + D - G(a[s]) for s in range(N)])
    gates_wanted = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0.0)
    gate_events = []
    for kiv_idx, kv in enumerate(experiment.get("kivs") or []):
        cur = int(kv.get("station", 0)) % N
        direction = int(kv.get("direction", 1))
        t = 0.0
        for _ in range(int(duration * 3) + 10000):
            t += tau[cur]
            if t > duration:
                break
            nxt = (cur + direction) % N
            gate = cur if direction == 1 else nxt
            if gate in gates_wanted:
                gate_events.append([t, kiv_idx, gate, direction])
            cur = nxt
    gate_events.sort(key=lambda x: x[0])
    return {"gate_events": gate_events}
