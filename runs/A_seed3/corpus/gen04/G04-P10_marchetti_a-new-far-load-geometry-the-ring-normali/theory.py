import numpy as np

def _tau(a):
    return (1.0 + 0.029 * a) ** -0.72

def predict(experiment):
    N = int(experiment.get("stations", 200))
    amt = np.zeros(N)
    for dep in experiment.get("sarn", []):
        if "from" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                amt[s] += float(dep["amount"])
        else:
            amt[int(dep["station"])] += float(dep["amount"])
    t_arr = np.array([_tau(a) for a in amt])
    dwell = t_arr / t_arr.mean()
    duration = float(experiment["duration"])
    gates = set(experiment.get("gates", []))
    events = []
    for k, kv in enumerate(experiment.get("kivs", [])):
        s = int(kv["station"]); d = int(kv["direction"])
        t = 0.0
        while True:
            leave = t + dwell[s]
            if leave > duration:
                break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([float(round(leave, 5)), k + 1, int(g), d])
            t = leave
            s = (s + d) % N
    events.sort(key=lambda e: e[0])
    return {"gate_events": events}
