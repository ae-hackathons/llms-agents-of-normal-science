def predict(experiment):
    import numpy as np
    c = 0.026
    s0 = experiment['sarn'][0]['amount']
    k = len(experiment['kivs'])
    s_final = s0 * np.exp(-c * k)
    return {"gauge": [[experiment['duration'], experiment['sarn'][0]['station'], s_final]]}
