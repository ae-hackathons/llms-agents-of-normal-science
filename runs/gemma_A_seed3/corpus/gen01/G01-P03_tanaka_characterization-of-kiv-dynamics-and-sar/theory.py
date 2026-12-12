import heapq

def predict(experiment):
    stations_count = experiment['stations']
    sarn_at_station = [0.0] * stations_count
    
    sarn_deposits = experiment.get('sarn', [])
    for dep in sarn_deposits:
        if isinstance(dep, dict):
            if 'station' in dep:
                sarn_at_station[dep['station']] = dep['amount']
            elif 'from' in dep:
                for s in range(dep['from'], dep['to']):
                    sarn_at_station[s] = dep['amount']

    events = []
    for i, kiv_release in enumerate(experiment['kivs']):
        heapq.heappush(events, (0.0, 'arrival', i, kiv_release['station'], kiv_release['direction']))
        
    gate_events = []
    requested_gates = set(experiment.get('gates', []))
    duration = experiment.get('duration', 1e9)
    
    while events:
        t, event_type, kiv_id, s, direction = heapq.heappop(events)
        
        if t > duration:
            break

        if event_type == 'arrival':
            dt = 1.0 / (1.0 + sarn_at_station[s] / 58.0)
            sarn_at_station[s] = max(0.0, sarn_at_station[s] - 1.0)
            heapq.heappush(events, (t + dt, 'exit', kiv_id, s, direction))
            
        elif event_type == 'exit':
            gate_idx = (s if direction == 1 else s - 1) % stations_count
            if gate_idx in requested_gates:
                gate_events.append([t, kiv_id, gate_idx, direction])
            
            next_s = (s + direction) % stations_count
            heapq.heappush(events, (t, 'arrival', kiv_id, next_s, direction))
                
    gate_events.sort()
    return {"gate_events": gate_events}
