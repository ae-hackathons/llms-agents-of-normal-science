import math
def _tau0(s):
    return (1.0+0.03*s)**-0.7
def predict(experiment):
    stations = experiment.get("stations")
    if experiment.get("instrument") == "span" or not stations:
        N = 10**9
    else:
        N = int(stations)
    use_dict = N >= 10**7
    sarn = {} if use_dict else [0.0]*N
    def add(st, amt):
        if use_dict:
            sarn[st] = sarn.get(st, 0.0) + amt
        elif 0 <= st < N:
            sarn[st] += amt
    for d in experiment.get("sarn", []) or []:
        if "station" in d:
            add(int(d["station"]), float(d["amount"]))
        elif "from" in d:
            for st in range(int(d["from"]), int(d["to"])):
                add(st, float(d["amount"]))
    if use_dict:
        mean_tau0 = 1.0 - sum(1.0-_tau0(v) for v in sarn.values())/N
        def get(st):
            return sarn.get(st, 0.0)
    else:
        mean_tau0 = sum(_tau0(v) for v in sarn)/N
        def get(st):
            return sarn[st] if 0 <= st < N else 0.0
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = experiment.get("duration", 1000000)
    events = []
    for ki, kv in enumerate(experiment.get("kivs", []) or []):
        cur = int(kv["station"]); direction = int(kv["direction"]); t = 0.0
        for _ in range(100000):
            if cur < 0 or cur >= N:
                break
            t += _tau0(get(cur))/mean_tau0
            if t > duration:
                break
            nxt = cur + direction
            gate = min(cur, nxt)
            if gate in gates:
                events.append([t, ki, gate, direction])
            cur = nxt
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events}
