import math
TAB = [1.0,0.9793895,0.9599076,0.9413313,0.9237506,0.9063361,0.8902448,0.8747947,0.8599563,0.8457869,0.8320839,0.8190414,0.8063792,0.794089,0.7820433,0.7706776,0.7598953,0.7491267,0.7389765,0.7291179,0.7195048,0.7102689,0.7013017,0.6925679,0.6838044,0.6757805,0.6678049,0.6601004,0.6524057,0.6452339,0.6381672]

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
