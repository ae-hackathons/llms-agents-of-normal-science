def predict(experiment):
    import math

    # Coefficients from G02-P11
    v0 = 0.9991
    a = 0.0210
    b = -7.26e-5

    stations_count = experiment['stations']
    sarn_map = [0.0] * stations_count

    # Parse Sarn deposits
    for deposit in experiment['sarn']:
        if 'station' in deposit:
            sarn_map[deposit['station']] += deposit['amount']
        elif 'from' in deposit:
            for s in range(deposit['from'], deposit['to']):
                sarn_map[s % stations_count] += deposit['amount']

    gate_events = []
    
    # Process each Kiv
    for kiv_idx, kiv_req in enumerate(experiment['kivs']):
        t = 0.0
        pos = kiv_req['station']
        direction = kiv_req['direction']
        
        while t < experiment['duration']:
            v = v0 + a * sarn_map[pos] + b * (sarn_map[pos]**2)
            dt = 1.0 / v
            
            if t + dt > experiment['duration']:
                break
            
            t += dt
            if direction == 1:
                gate_to_pass = pos
            else:
                gate_to_pass = (pos - 1) % stations_count
            
            if gate_to_pass in experiment['gates']:
                gate_events.append([float(t), kiv_idx, gate_to_pass, direction])
            
            pos = (pos + direction) % stations_count

    # Process Gauge readings
    gauge_data = []
    if 'gauges' in experiment:
        for t in experiment['gauges']['times']:
            for s in experiment['gauges']['stations']:
                gauge_data.append([float(t), s, float(sarn_map[s])])

    return {
        "gate_events": gate_events,
        "gauge": gauge_data
    }
