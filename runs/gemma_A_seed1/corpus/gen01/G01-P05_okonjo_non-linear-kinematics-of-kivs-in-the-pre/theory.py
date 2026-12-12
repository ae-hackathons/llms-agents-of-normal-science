import heapq

def predict(experiment, stations):
    k = 0.0316
    sarn = experiment.get('sarn', [])
    sarn_at_station = [0.0] * stations
    for entry in sarn:
        if 'station' in entry:
            sarn_at_station[entry['station']] += entry['amount']
        elif 'from' in entry:
            for s in range(entry['from'], entry['to']):
                sarn_at_station[s] += entry['amount']
    
    kivs_info = experiment.get('kivs', [])
    N = stations
    gate_events = []
    pq = []
    
    for i, k_info in enumerate(kivs_info):
        s = k_info['station']
        d = k_info['direction']
        v = (1 + k * sarn_at_station[s])**(2/3)
        arrival_time = 1.0 / v
        heapq.heappush(pq, (arrival_time, i, s, d))
        
    while pq:
        t, i, s, d = heapq.heappop(pq)
        if t > experiment.get('duration', 1000000):
            break
        
        gate = s if d == 1 else (s - 1) % N
        gate_events.append([t, i, gate, d])
        
        new_s = (s + d) % N
        v_next = (1 + k * sarn_at_station[new_s])**(2/3)
        arrival_time_next = t + 1.0 / v_next
        heapq.heappush(pq, (arrival_time_next, i, new_s, d))
        
    gate_events.sort()
    return {"gate_events": gate_events}
