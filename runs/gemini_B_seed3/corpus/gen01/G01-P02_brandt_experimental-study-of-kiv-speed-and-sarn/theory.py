def predict(experiment):
    import numpy as np
    # Extract sarn and kivs from the experiment
    sarn_amount = 0
    if 'sarn' in experiment and len(experiment['sarn']) > 0:
        sarn_amount = experiment['sarn'][0].get('amount', 0)
    
    # Velocity model derived: v = 0.833 + 0.0157 * s
    v = 0.8333 + 0.0157 * sarn_amount
    
    # Only support 1 kiv
    kivs = experiment.get('kivs', [])
    if not kivs:
        return {"gate_events": []}
    
    kiv = kivs[0]
    direction = kiv.get('direction', 1)
    
    # Calculate time to cross each gate
    # gate g is between station g and g+1.
    # If starting at station 0, direction 1, distance to gate g is g+1.
    events = []
    for g in experiment.get('gates', []):
        distance = g + 1 if direction == 1 else 1 # This model only covers forward
        time = distance / v
        events.append([time, 0, g, direction])
        
    return {"gate_events": events}
