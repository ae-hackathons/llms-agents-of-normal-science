K = 0.03035
P = 0.694

def _s(amount):
    return (1.0 + K * float(amount)) ** (-P)

def predict(experiment):
    # Short-time static-field form of tau_i = s(A_i)/<s(A_j)>.
    # Sarn itself follows the unit zero-range rule (p=0.04 per kiv
    # passage, jump +6 in the direction of travel, integer occupancy,
    # stochastic rounding of fractional deposits); realised jumps are
    # stochastic, so over long runs this static-field prediction drifts
    # from the realised integer field. It is the noise-free expected
    # gate record while expected transfers per station are << 1.
    stations = int(experiment.get("stations") or 1000000)
    sarn = {}
    for item in experiment.get("sarn") or []:
        amount = float(item.get("amount", 0.0))
        if "station" in item:
            s = int(item["station"]) % stations
            sarn[s] = sarn.get(s, 0.0) + amount
        elif "from" in item and "to" in item:
            a = int(item["from"]); b = int(item["to"])
            s = a; guard = 0
            while s != b and guard <= stations + 1:
                sarn[s % stations] = sarn.get(s % stations, 0.0) + amount
                s += 1; guard += 1
    mean_s = 1.0 + sum(_s(a) - 1.0 for a in sarn.values()) / stations
    if mean_s <= 0:
        mean_s = 1.0
    duration = float(experiment.get("duration", 4000.0))
    wanted = set(int(g) for g in (experiment.get("gates") or []))
    events = []
    for kiv_index, entry in enumerate(experiment.get("kivs") or []):
        start = int(entry["station"]) % stations
        direction = int(entry["direction"])
        t = 0.0; s = start
        min_s = min([_s(a) for a in sarn.values()] + [1.0])
        min_step = min_s / mean_s
        max_steps = int(duration / min_step) + 10 if duration > 0 else 0
        max_steps = max(max_steps, 10)
        for _ in range(max_steps):
            t += _s(sarn.get(s, 0.0)) / mean_s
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
