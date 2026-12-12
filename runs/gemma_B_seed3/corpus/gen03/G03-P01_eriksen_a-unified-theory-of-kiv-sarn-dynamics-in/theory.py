def predict(experiment, stations):
    import numpy as np
    
    # Parameters
    V0 = 1.00
    k = 0.021
    a = 0.0037
    
    # Get sarn at each station
    sarn_per_station = np.zeros(stations)
    for deposit in experiment.get('sarn', []):
        if 'station' in deposit:
            sarn_per_station[deposit['station']] += deposit['amount']
        elif 'from' in deposit and 'to' in deposit:
            for s in range(deposit['from'], deposit['to']):
                sarn_per_station[s] += deposit['amount']
                
    # Velocity at each station
    V = V0 + (k * sarn_per_station) / (1 + a * sarn_per_station)
    
    # Simulation
    gate_events = []
    
    # To avoid infinite loop, limit the number of steps.
    N = stations
    
    for i, kiv in enumerate(experiment.get('kivs', [])):
        s = kiv['station']
        d = kiv['direction']
        
        current_time = 0
        current_station = s
        
        # Simulate for a reasonable number of steps
        for _ in range(N * 3):
            # Time to cross current_station
            dt = 1.0 / V[current_station]
            current_time += dt
            
            if current_time > experiment.get('duration', 1000):
                break
                
            # After crossing current_station, we pass a gate.
            if d == 1:
                gate = current_station
                next_station = (current_station + 1) % N
            else:
                gate = (current_station - 1) % N
                next_station = (current_station - 1) % N
            
            gate_events.append([current_time, i, gate, d])
            current_station = next_station

    # Sort gate events by time
    gate_events.sort()
    return {"gate_events": gate_events}
