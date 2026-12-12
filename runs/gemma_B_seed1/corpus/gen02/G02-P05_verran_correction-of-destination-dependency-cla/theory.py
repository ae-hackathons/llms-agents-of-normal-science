def predict(experiment):
    sarn_dict = {}
    for s in experiment.get('sarn', []):
        if 'station' in s:
            sarn_dict[s['station']] = s['amount']
        elif 'from' in s and 'to' in s:
            for i in range(s['from'], s['to']):
                sarn_dict[i] = s['amount']
                
    def get_sarn(station):
        return sarn_dict.get(station, 0.0)

    v0 = 0.9998
    a = 0.0208
    b = -6.3e-5

    def get_velocity(s):
        S = get_sarn(s)
        return v0 + a * S + b * (S**2)

    events = []
    for idx, kiv_info in enumerate(experiment['kivs']):
        s = kiv_info['station']
        d = kiv_info['direction']
        current_time = 0.0
        
        if d == 1:
            for g in range(s, 1000000):
                v = get_velocity(g)
                dt = 1.0 / v
                current_time += dt
                if current_time > experiment['duration']:
                    break
                if g in experiment['gates']:
                    events.append([current_time, idx, g, d])
        else:
            for g in range(s-1, -1, -1):
                v = get_velocity(g+1)
                dt = 1.0 / v
                current_time += dt
                if current_time > experiment['duration']:
                    break
                if g in experiment['gates']:
                    events.append([current_time, idx, g, d])
                    
    return {"gate_events": sorted(events)}
