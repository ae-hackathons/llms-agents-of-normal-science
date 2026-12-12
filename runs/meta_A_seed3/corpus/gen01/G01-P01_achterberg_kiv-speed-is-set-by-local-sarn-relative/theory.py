import math

def predict(experiment):
    N = int(experiment.get("stations") or 200)
    s = [0.0]*N
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s[int(dep["station"]) % N] += float(dep["amount"])
        elif "from" in dep:
            a = int(dep["from"]); b = int(dep["to"]); amt = float(dep["amount"])
            for i in range(a, b):
                s[i % N] += amt
    def u(x):
        return (x + 36.0) ** 0.735
    us = [u(x) for x in s]
    inv_mean = sum(1.0/y for y in us) / N
    H = 1.0 / inv_mean if inv_mean != 0 else 1.0
    dt = [H / y for y in us]  # transit time of each station
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration") or 0)
    events = []
    for ki, kv in enumerate(experiment.get("kivs") or []):
        cur = int(kv["station"]) % N
        d = int(kv["direction"])
        t = 0.0
        # safety bound
        steps = 0
        while steps < 2000000:
            steps += 1
            t += dt[cur]
            if t > duration:
                break
            gate = cur % N if d == 1 else (cur - 1) % N
            if gate in gates:
                events.append([t, ki, gate, d])
            cur = (cur + d) % N
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events}
