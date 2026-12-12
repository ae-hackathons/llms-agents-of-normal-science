import math

def _v(A):
    # empirical fit: speed of a kiv crossing a station holding sarn A
    return 1.0 + 0.02032*A - 4.7e-5*A*A

def predict(experiment):
    N = int(experiment.get("stations", 200))
    A = [0.0]*N
    for d in experiment.get("sarn", []) or []:
        if "from" in d:
            for s in range(int(d["from"]), int(d["to"])):
                A[s % N] += float(d["amount"])
        else:
            A[int(d["station"]) % N] += float(d["amount"])
    tau = [1.0/_v(a) for a in A]
    dur = float(experiment["duration"])
    gates = set(int(g) for g in experiment.get("gates", []))
    events = []
    for kid, k in enumerate(experiment.get("kivs", []) or []):
        s0 = int(k["station"]) % N; d = int(k["direction"])
        t = 0.0; s = s0
        for _ in range(int(dur*2*N) + 10*N):
            t_next = t + tau[s]
            if t_next > dur: break
            g = s if d == 1 else (s - 1) % N
            if g in gates:
                events.append([round(t_next, 6), kid, g, d])
            t = t_next
            s = (s + d) % N
    events.sort(key=lambda e: (e[0], e[1]))
    gauge = []
    g = experiment.get("gauges") or {}
    for tt in g.get("times", []):
        for st in g.get("stations", []):
            gauge.append([float(tt), int(st), A[int(st) % N]])
    return {"gate_events": events, "gauge": gauge}
