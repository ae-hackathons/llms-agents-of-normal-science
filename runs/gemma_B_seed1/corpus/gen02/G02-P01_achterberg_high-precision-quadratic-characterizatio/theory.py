def predict(experiment, stations):
    sarn_dict = {}
    for deposit in experiment['sarn']:
        if 'station' in deposit:
            sarn_dict[deposit['station']] = sarn_dict.get(deposit['station'], 0) + deposit['amount']
        elif 'from' in deposit:
            for s in range(deposit['from'], deposit['to']):
                sarn_dict[s] = sarn_dict.get(s, 0) + deposit.get('amount', 0)
    
    def get_v(s):
        v0 = 0.9998
        a = 0.02078
        b = -0.0000634
        return v0 + a * s + b * (s**2)

    gate_events = []
    N = stations
    requested_gates = set(experiment['gates'])
    
    for i, kiv_release in enumerate(experiment['kivs']):
        s_start = kiv_release['station']
        direction = kiv_release['direction']
        t = 0
        curr_s = s_start
        while t < experiment['duration']:
            if direction == 1:
                g = curr_s
                next_s = (curr_s + 1) % N
            else:
                g = (curr_s - 1) % N
                next_s = (curr_s - 1) % N
            
            v = get_v(curr_s)
            dt = 1.0 / v
            t += dt
            if t > experiment['duration']:
                break
            
            if g in requested_gates:
                gate_events.append([t, i, g, direction])
            curr_s = next_s
    return {"gate_events": gate_events}
