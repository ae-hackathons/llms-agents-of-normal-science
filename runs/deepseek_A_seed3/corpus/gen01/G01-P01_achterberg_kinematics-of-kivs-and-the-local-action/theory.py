import numpy as np

_K = 32.2
_P = 0.681

def _w(a):
    return (1.0 + a/_K)**(-_P)

def predict(experiment):
    N = int(experiment["stations"])
    sarn = experiment.get("sarn", []) or []
    deposits = {}
    for d in sarn:
        amt = float(d["amount"])
        if "station" in d:
            deposits[d["station"]] = deposits.get(d["station"],0.0)+amt
        else:
            for s in range(int(d["from"]), int(d["to"])):
                deposits[s] = deposits.get(s,0.0)+amt
    w_over = {s:_w(a) for s,a in deposits.items()}
    W = float(N) + sum(w-1.0 for w in w_over.values())
    def T(s):
        s = s % N
        return w_over.get(s,1.0)*N/W
    dur = float(experiment["duration"])
    gset = set(int(g) for g in experiment.get("gates",[]))
    events = []
    for i,kv in enumerate(experiment.get("kivs",[])):
        s0 = int(kv["station"]) % N
        d = int(kv["direction"])
        t = 0.0
        if d == 1:
            g = s0 % N
            while t <= dur:
                t += T(g)
                if g in gset and t <= dur + 1e-9:
                    events.append([t, i, g, 1])
                g = (g+1) % N
        else:
            g = (s0-1) % N
            cur = s0
            while t <= dur:
                t += T(cur)
                if g in gset and t <= dur + 1e-9:
                    events.append([t, i, g, -1])
                g = (g-1) % N
                cur = (cur-1) % N
    events.sort(key=lambda e:(e[0],e[1]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges",{}) or {}
    stations = gauges.get("stations",[]) or []
    times = gauges.get("times",[]) or []
    if stations and times:
        g = []
        for tt in times:
            for s in stations:
                g.append([tt, s, deposits.get(int(s),0.0)])
        out["gauge"] = g
    return out
