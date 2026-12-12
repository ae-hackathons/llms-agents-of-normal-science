"""Reference theory: exact extent and closure, but sarn never moves (what the pilot's best paper had)."""
import numpy as np

def predict(experiment):
    N = experiment["stations"]; a = np.zeros(N)
    for d in experiment.get("sarn", []):
        for s in (range(d["from"], d["to"]) if "from" in d else [d["station"]]):
            a[s] += d["amount"]
    f = (1 + 0.03 * a) ** -0.7
    tau = N * f / f.sum()
    gates = set(experiment.get("gates", []))
    ev = []
    for k, kiv in enumerate(experiment["kivs"]):
        st, h, t = kiv["station"], kiv["direction"], 0.0
        while True:
            t += tau[st]
            if t > experiment["duration"]: break
            nxt = (st + h) % N; g = st if h > 0 else nxt
            if g in gates: ev.append([t, k, g, h])
            st = nxt
    gz = [[t, s, float(a[s])] for t in experiment["gauges"]["times"] for s in experiment["gauges"]["stations"]]
    return {"gate_events": sorted(ev), "gauge": gz}
