def predict(experiment, stations):
    v0 = 1.0
    k = 0.019
    sarn_map = {}
    for deposit in experiment.get('sarn', []):
        if 'station' in deposit:
            sarn_map[deposit['station']] = sarn_map.get(deposit['station'], 0) + deposit['amount']
        elif 'from' in deposit and 'to' in deposit:
            for st in range(deposit['from'], deposit['to']):
                sarn_map[st] = sarn_map.get(st, 0) + deposit['amount']
    gate_events = []
    num_stations = stations
    for idx, kiv in enumerate(experiment.get('kivs', [])):
        s = kiv['station']
        d = kiv['direction']
        curr_s = s
        curr_t = 0.0
        gate_times = {}
        max_steps = min(num_stations, experiment.get('duration', 4000) + 1)
        for _ in range(max_steps):
            amt = sarn_map.get(curr_s, 0)
            v = v0 + k * amt
            dt = 1.0 / v
            curr_t += dt
            if curr_t > experiment.get('duration', 4000):
                break
            if d == 1:
                g = curr_s
            else:
                g = (curr_s - 1) % num_stations
            gate_times[g] = curr_t
            curr_s = (curr_s + d) % num_stations
        for g_req in experiment.get('gates', []):
            if g_req in gate_times:
                gate_events.append([gate_times[g_req], idx, g_req, d])
    gate_events.sort()
    return {"gate_events": gate_events}
