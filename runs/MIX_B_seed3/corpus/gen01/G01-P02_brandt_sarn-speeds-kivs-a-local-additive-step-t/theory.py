import math

K = 0.030354563713073726
P = 0.6940885734558104

def _step_time(amount):
    return (1.0 + K * amount) ** (-P)

def predict(experiment):
    stations = int(experiment.get("stations") or 1000000)
    sarn = {}
    for item in experiment.get("sarn") or []:
        amount = float(item.get("amount", 0.0))
        if "station" in item:
            s = int(item["station"]) % stations
            sarn[s] = sarn.get(s, 0.0) + amount
        elif "from" in item and "to" in item:
            a = int(item["from"])
            b = int(item["to"])
            # stations a .. b-1, moving forward (wrapping if needed)
            s = a
            while s != b:
                sarn[s % stations] = sarn.get(s % stations, 0.0) + amount
                s += 1
                if s - a > stations:
                    break
    duration = float(experiment.get("duration", 4000.0))
    wanted = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for kiv_index, entry in enumerate(experiment.get("kivs") or []):
        start = int(entry["station"]) % stations
        direction = int(entry["direction"])
        t = 0.0
        s = start
        # simulate step by step; cap steps to avoid pathological loops
        max_steps = int(duration / min(_step_time(max(sarn.values()) if sarn else 0.0), 1.0)) + 10 if duration > 0 else 0
        max_steps = max(max_steps, 10)
        for _ in range(max_steps):
            t += _step_time(sarn.get(s, 0.0))
            if t > duration:
                break
            ns = (s + direction) % stations
            gate = s if direction == 1 else ns
            if gate in wanted:
                events.append([t, kiv_index, gate, direction])
            s = ns
    events.sort(key=lambda e: e[0])
    result = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        rows = []
        for time in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(time), int(st), float(sarn.get(int(st) % stations, 0.0))])
        result["gauge"] = rows
    return result
