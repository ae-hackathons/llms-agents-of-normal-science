def predict(experiment, stations):
    import numpy as np
    sarn_val = experiment.get('sarn', [{}])[0].get('amount', 0)
    T = (1 - 0.6) * np.exp(-0.04 * sarn_val) + 0.6
    return {"gate_events": []}
