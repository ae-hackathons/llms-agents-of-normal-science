def predict(experiment):
    s_val = 0
    if 'sarn' in experiment and len(experiment['sarn']) > 0:
        s_val = experiment['sarn'][0].get('amount', 0)
    
    T_s = 1.0 / (1 + 0.015 * s_val)
    events = []
    for gate in experiment.get('gates', []):
        time = gate * T_s
        events.append([time, 0, gate, 1])
    
    return {"gate_events": events}
