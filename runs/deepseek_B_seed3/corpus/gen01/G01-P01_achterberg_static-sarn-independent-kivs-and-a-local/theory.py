import math

# Empirical law for the sarn-induced change in station-cell traversal time.
# tau(S) = 1 - k(S) + kbar, where kbar is the mean of k over all circuit stations.
def _k(S):
    if S <= 0.0:
        return 0.0
    return math.log(1.0 + S / 15.0) / 3.0

_INSTRUMENT_STATIONS = {"ring20": 20, "span": 1000000}

def predict(experiment):
    # The laboratory passes the instrument's total station count as "stations".
    N = experiment.get("stations")
    if not N:
        N = _INSTRUMENT_STATIONS.get(experiment.get("instrument"), 2000)

    # Accumulate sarn per station.
    dep = {}
    for d in experiment.get("sarn", []):
        if "station" in d:
            s = int(d["station"])
            dep[s] = dep.get(s, 0.0) + float(d["amount"])
        else:
            a = int(d["from"]); b = int(d["to"]); x = float(d["amount"])
            for s in range(a, b):
                dep[s] = dep.get(s, 0.0) + x

    kbar = sum(_k(v) for v in dep.values()) / float(N)

    def tau(s):
        return 1.0 - _k(dep.get(s % N, 0.0)) + kbar

    duration = float(experiment.get("duration", 0.0))
    gates = set(int(g) for g in experiment.get("gates", []))
    events = []

    for ki, kv in enumerate(experiment.get("kivs", [])):
        pos = int(kv["station"])
        d = 1 if kv["direction"] > 0 else -1
        t = 0.0
        while True:
            # Cross the cell centered on station pos % N.
            t += tau(pos % N)
            if t > duration:
                break
            g = (pos % N) if d == 1 else ((pos - 1) % N)
            if g in gates:
                events.append([t, ki, g, d])
            pos += d

    events.sort(key=lambda e: (e[0], e[1], e[2]))

    gauge = []
    gs = experiment.get("gauges", {})
    for st in gs.get("stations", []):
        for tm in gs.get("times", []):
            gauge.append([tm, int(st), dep.get(int(st), 0.0)])

    return {"gate_events": events, "gauge": gauge}
