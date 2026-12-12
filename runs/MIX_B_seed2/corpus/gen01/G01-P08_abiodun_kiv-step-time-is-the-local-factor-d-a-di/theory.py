import math

K = 0.0301643
P = 0.69733574

def predict(experiment):
    exp = experiment
    N = exp.get("stations")
    if not N:
        inst = str(exp.get("instrument", ""))
        if inst == "span":
            N = 1000000
        elif inst == "compact20":
            N = 20
        elif inst == "ring50":
            N = 50
        else:
            # infer from deposits / kivs if possible
            N = 20
    N = int(N)
    amounts = {}
    for dep in exp.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "from" in dep and "to" in dep:
            stations = range(int(dep["from"]), int(dep["to"]))
        elif "station" in dep:
            stations = [int(dep["station"])]
        else:
            stations = []
        for s in stations:
            s %= N
            amounts[s] = amounts.get(s, 0.0) + amt
    def d_of(a):
        return (1.0 + K * a) ** (-P) if a > 0 else 1.0
    # mean of d over all N stations: unloaded stations have d=1
    sum_d_loaded = 0.0
    for a in amounts.values():
        sum_d_loaded += d_of(a)
    n_loaded = len(amounts)
    mean_d = ((N - n_loaded) * 1.0 + sum_d_loaded) / float(N)
    def step_time(station):
        return d_of(amounts.get(station % N, 0.0)) / mean_d
    duration = float(exp.get("duration", 0) or 0)
    gates_wanted = set()
    for g in exp.get("gates", []) or []:
        gates_wanted.add(int(g) % N)
    gate_events = []
    for kiv_index, kiv in enumerate(exp.get("kivs", []) or []):
        pos = int(kiv.get("station", 0)) % N
        direction = int(kiv.get("direction", 1))
        t = 0.0
        # upper bound on steps to avoid infinite loops
        for _ in range(2000000):
            t += step_time(pos)
            if t > duration and duration > 0:
                break
            if direction == 1:
                gate = pos
                pos = (pos + 1) % N
            else:
                gate = (pos - 1) % N
                pos = (pos - 1) % N
            if gate in gates_wanted:
                gate_events.append([t, kiv_index, gate, direction])
            if duration > 0 and t >= duration:
                break
    gate_events.sort(key=lambda r: (r[0], r[1]))
    gauge = []
    gauges = exp.get("gauges") or {}
    if isinstance(gauges, dict) and gauges.get("stations") and gauges.get("times"):
        for tt in gauges["times"]:
            for s in gauges["stations"]:
                gauge.append([float(tt), int(s) % N, float(amounts.get(int(s) % N, 0.0))])
    return {"gate_events": gate_events, "gauge": gauge}
