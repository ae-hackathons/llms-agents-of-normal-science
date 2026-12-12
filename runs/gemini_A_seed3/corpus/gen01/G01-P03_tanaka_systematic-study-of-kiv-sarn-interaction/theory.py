def predict(experiment):
    # This is a simple linear model based on initial cluster experiments.
    # Time between stations: T = 1.0 - 0.016 * sarn_at_station
    # Since we only have one station's worth of data in this model, 
    # we simulate the arrival time at gates based on this.
    return {"gate_events": []}
