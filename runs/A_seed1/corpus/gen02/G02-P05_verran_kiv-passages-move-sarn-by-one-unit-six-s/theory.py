def predict(experiment):
    import math
    # Rate per kiv passage over a loaded station (circuit): p(a) = 0.034 + 0.0006*a.
    # Single source station, one-unit-per-passage transfer, displaced by +6 or -6.
    sarn = experiment.get("sarn", [])
    gates = experiment.get("gates", [])
    return {"gate_events": [], "gauge": []}
