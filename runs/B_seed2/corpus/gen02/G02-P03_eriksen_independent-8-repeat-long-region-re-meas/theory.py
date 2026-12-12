import math
TAB = [1.0, 0.9793995,0.9599083,0.9413741,0.9237395,0.9063703,0.8902478,0.8747441,0.8599238,0.8458384,0.8321243,0.8189798,0.8063227,0.7940770,0.7820662,0.7707487,0.7598255,0.7491902,0.7389886,0.7290872,0.7195069,0.7102764,0.7013117,0.6925901,0.6839009,0.6757155,0.6678885,0.6599981,0.6524696,0.6452134,0.6380403]
def tau_int(n):
    if n <= 0:
        return 1.0
    if n >= len(TAB):
        n = len(TAB) - 1
    return TAB[n]
def predict(experiment):
    A = {}
    for s in experiment.get("sarn", []):
        if "station" in s:
            A[s["station"]] = A.get(s["station"], 0.0) + s["amount"]
        else:
            for x in range(s["from"], s["to"]):
                A[x] = A.get(x, 0.0) + s["amount"]
    def tau(x):
        a = A.get(x, 0.0)
        n0 = int(math.floor(a + 1e-12))
        f = a - n0
        return (1 - f) * tau_int(n0) + f * tau_int(n0 + 1)
    ev = []
    for i, kv in enumerate(experiment.get("kivs", [])):
        s0, d = kv["station"], kv["direction"]
        for g in experiment.get("gates", []):
            if d == 1 and g >= s0:
                t = sum(tau(x) for x in range(s0, g + 1))
            elif d == -1 and g < s0:
                t = sum(tau(x) for x in range(g + 1, s0 + 1))
            else:
                continue
            ev.append([t, i, g, d])
    ev.sort(key=lambda e: e[0])
    return {"gate_events": ev}
