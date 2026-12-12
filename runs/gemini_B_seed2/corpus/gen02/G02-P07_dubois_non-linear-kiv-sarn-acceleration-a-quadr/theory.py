def predict(experiment):
    s = experiment.get('sarn', [{}])[0].get('amount', 0)
    v = 1.000 + 0.0205 * s - 0.000054 * (s**2)
    return {"gate_events": []}
