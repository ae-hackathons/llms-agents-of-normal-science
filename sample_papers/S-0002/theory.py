"""Executable theory for paper S-0002: the local boost law.

A kiv spends 1 / v(s) beats in a station holding sarn s, where
    v(s) = V0 * (1 + BETA * s - EPS * s**2)
and nothing else affects it. Sarn stays where it was deposited.

predict(experiment) takes an experiment in the lab's request format (plus
"stations", the instrument's size) and returns the expected gate events.
"""
V0, BETA, EPS = 1.0, 0.02081, 6.385e-05  # fitted to the public data of S-0001


def speed(s):
    return V0 * (1 + BETA * s - EPS * s * s)


def predict(experiment):
    N = experiment["stations"]
    sarn = {}
    for d in experiment.get("sarn", []):
        for st in (range(d["from"], d["to"]) if "from" in d else [d["station"]]):
            sarn[st] = sarn.get(st, 0.0) + d["amount"]
    gates = set(experiment.get("gates", []))
    events = []
    for k, kiv in enumerate(experiment.get("kivs", [])):
        st, h, t = kiv["station"], kiv["direction"], 0.0
        while True:
            t += 1.0 / speed(sarn.get(st, 0.0))
            if t > experiment["duration"]:
                break
            nxt = (st + h) % N
            g = st if h > 0 else nxt
            if g in gates:
                events.append([round(t, 5), k, g, h])
            st = nxt
    events.sort()
    return {"gate_events": events}
