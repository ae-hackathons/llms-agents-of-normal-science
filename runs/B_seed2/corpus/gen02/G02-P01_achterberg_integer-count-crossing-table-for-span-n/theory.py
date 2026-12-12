import math

TAB = [1.0, 0.9794188, 0.9599161, 0.9413351, 0.9237505, 0.9063148, 0.8902703, 0.8747435, 0.8599901, 0.8458436, 0.8320997, 0.819013, 0.8064143, 0.7940929, 0.7820593, 0.770728, 0.759925, 0.7491216, 0.7389778, 0.7291276, 0.7194894, 0.7103453, 0.7013339, 0.6926196, 0.6837886, 0.6757014, 0.6678001, 0.6600922, 0.6524736, 0.645273, 0.6382373]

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
