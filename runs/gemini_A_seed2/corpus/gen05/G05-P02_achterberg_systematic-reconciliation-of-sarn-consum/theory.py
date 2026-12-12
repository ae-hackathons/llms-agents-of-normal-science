def predict(experiment):
    s0 = experiment['sarn'][0]['amount']
    k = len(experiment['kivs'])
    # Simple model: consumption is 0.456 * K, capped by S0
    sf = max(0, s0 - 0.456 * k)
    return {"gauge": [[1999, experiment['sarn'][0]['station'], sf]]}
