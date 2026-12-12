import numpy as np

K = 0.030132
P = 0.69857

def _profile(experiment):
    n = int(experiment["stations"])
    a = np.zeros(n)
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            a[int(dep["station"]) % n] += float(dep["amount"])
        else:
            lo, hi = int(dep["from"]), int(dep["to"])
            for s in range(lo, hi):
                a[s % n] += float(dep["amount"])
    return a

def predict(experiment):
    n = int(experiment["stations"])
    a = _profile(experiment)
    phi = (1.0 + K * a) ** (-P)
    tau = phi / phi.mean()
    duration = float(experiment.get("duration", 0) or 0)
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for ki, kiv in enumerate(experiment.get("kivs", []) or []):
        s = int(kiv["station"]) % n
        d = int(kiv["direction"])
        t = 0.0
        while t < duration:
            step = float(tau[s])
            t += step
            if t > duration:
                break
            gate = s if d == 1 else (s - 1) % n
            if gate in gates:
                events.append([t, ki, gate, d])
            s = (s + d) % n
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events}
