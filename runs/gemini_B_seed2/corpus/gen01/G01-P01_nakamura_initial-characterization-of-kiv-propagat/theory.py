def predict(experiment):
    # Base velocity is 1 station/beat (5 stations in 5 beats).
    # Observations show arrival at gate 15 (5 stations from 10) 
    # takes 5.95 beats. So base time ~ 1.19 beats/station.
    # With sarn 30, it takes 5.66 beats. ~ 1.13 beats/station.
    # A simple model: time_per_station = 1.19 - (0.002 * sarn)
    return {"gate_events": []}
