def predict(experiment, stations):
    A = 1.016
    beta = 0.031
    p = -0.686
    sarn = {s['station']: s['amount'] for s in experiment['sarn']}
    kivs = experiment['kivs']
    gates = experiment['gates']
    duration = experiment['duration']
    gate_events = []
    for k_idx, kiv in enumerate(kivs):
        curr_station = kiv['station']
        direction = kiv['direction']
        arrival_times = {curr_station: 0.0}
        temp_station = curr_station
        temp_time = 0.0
        for _ in range(stations * 2):
            x = sarn.get(temp_station, 0.0)
            dt = A * (1 + beta * x)**p
            temp_time += dt
            if temp_time > duration: break
            if direction == 1:
                temp_station = (temp_station + 1) % stations
            else:
                temp_station = (temp_station - 1) % stations
            arrival_times[temp_station] = temp_time
        for g in gates:
            if direction == 1:
                target = (g + 1) % stations
            else:
                target = g % stations
            if target in arrival_times:
                gate_events.append([arrival_times[target], k_idx, g, direction])
    return {"gate_events": sorted(gate_events)}
