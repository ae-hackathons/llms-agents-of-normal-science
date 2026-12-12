"""Reference theory: kivs move one station per beat whatever the sarn (no gauge predictions)."""
def predict(experiment):
    N, gates, ev = experiment["stations"], set(experiment.get("gates", [])), []
    for k, kiv in enumerate(experiment["kivs"]):
        st, h, t = kiv["station"], kiv["direction"], 0.0
        while t + 1 <= experiment["duration"]:
            t += 1.0; nxt = (st + h) % N; g = st if h > 0 else nxt
            if g in gates: ev.append([t, k, g, h])
            st = nxt
    return {"gate_events": sorted(ev)}
