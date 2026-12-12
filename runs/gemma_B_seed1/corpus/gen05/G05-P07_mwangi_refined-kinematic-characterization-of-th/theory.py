def predict(experiment, stations):
    v0 = 1.0004
    a = 0.0189
    b = -8.37e-5
    a_prime = 0.00187
    d = 1.0
    
    sarn_dict = {}
    for s in experiment.get('sarn', []):
        if 'station' in s:
            sarn_dict[s['station']] = s['amount']
        elif 'from' in s:
            for st in range(s['from'], s['to']):
                sarn_dict[st] = s['amount']
    
    def get_sarn(st):
        return sarn_dict.get(st % stations, 0.0)

    gate_events = []
    current_time = 0.0
    
    for i, kiv in enumerate(experiment['kivs']):
        curr_st = kiv['station']
        direction = kiv['direction']
        
        while current_time < experiment['duration']:
            s_start = get_sarn(curr_st)
            s_dest = get_sarn(curr_st + direction)
            
            v = v0 + a * s_start + b * s_start**2 - a_prime * s_dest
            if v <= 0: v = 1e-6
            
            dt = d / v
            if current_time + dt > experiment['duration']:
                break
                
            current_time += dt
            next_st = (curr_st + direction) % stations
            
            if direction == 1:
                gate = curr_st
            else:
                gate = next_st
            
            if gate in experiment['gates']:
                gate_events.append([current_time, i, gate, direction])
            
            curr_st = next_st
            
    return {"gate_events": gate_events}
