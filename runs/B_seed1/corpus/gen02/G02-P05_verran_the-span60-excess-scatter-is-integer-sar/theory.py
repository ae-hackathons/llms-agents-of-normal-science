import math

def _tau_k(k):
    return (1.0 + 0.03 * k) ** (-0.7)

def _tau_amount(x):
    lo = math.floor(x + 1e-12)
    f = x - lo
    if abs(f) < 1e-9:
        return _tau_k(lo)
    return (1 - f) * _tau_k(lo) + f * _tau_k(lo + 1)

def predict(experiment):
    stations = experiment.get("stations", None)
    N = stations if stations else 1000000
    amt = [0.0] * N
    for d in experiment.get("sarn", []):
        if "station" in d:
            amt[d["station"]] += d["amount"]
        else:
            for s in range(d["from"], d["to"]):
                amt[s] += d["amount"]
    tau = [1.0 if a == 0 else _tau_amount(a) for a in amt]
    events = []
    gates = experiment.get("gates", [])
    for i, kv in enumerate(experiment.get("kivs", [])):
        s0, dr = kv["station"], kv["direction"]
        if dr == 1:
            t = 0.0
            for j in range(s0, max(gates) + 1 if gates else s0):
                t += tau[j % N]
                if j in gates:
                    events.append([round(t, 6), i, j, 1])
        else:
            t = 0.0
            for j in range(s0, min(gates) if gates else s0, -1):
                t += tau[j % N]
                if (j - 1) in gates:
                    events.append([round(t, 6), i, j - 1, -1])
    events.sort()
    return {"gate_events": events}
