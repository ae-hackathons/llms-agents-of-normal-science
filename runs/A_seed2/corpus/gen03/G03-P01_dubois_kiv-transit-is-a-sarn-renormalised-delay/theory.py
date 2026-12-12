import math

def f_adv(a):
    return 0.861*a/(a+41.2) if a>0 else 0.0

def predict(experiment):
    inst = experiment["instrument"]
    N = experiment.get("stations")
    if N is None:
        N = {"span": None, "circuit": 200, "cluster": 12}[inst]
    sarn = {}
    for dep in experiment.get("sarn", []):
        if "station" in dep:
            sarn[dep["station"]] = sarn.get(dep["station"], 0) + dep["amount"]
        else:
            for s in range(dep["from"], dep["to"]):
                sarn[s] = sarn.get(s, 0) + dep["amount"]
    def dstn(s):
        return f_adv(sarn.get(s % N if N else s, 0.0))
    D = sum(dstn(s) for s in range(N)) if N else 0.0
    gates = set(experiment.get("gates", []))
    dur = experiment["duration"]
    ev = []
    for kid, k in enumerate(experiment["kivs"]):
        s0, dr = k["station"], k["direction"]
        S = 0.0
        j = 0
        while True:
            j += 1
            dep_st = s0 + dr*(j-1)
            S += dstn(dep_st)
            t = j - S + (j*D/N if N else 0.0)
            if t > dur or j > 100000:
                break
            g = (s0 + j - 1) if dr == 1 else (s0 - j)
            if N:
                g = g % N
            if g in gates:
                ev.append([round(t, 5), kid, g, dr])
            if N is None and j > dur + 5:
                break
    ev.sort(key=lambda r: r[0])
    return {"gate_events": ev}
