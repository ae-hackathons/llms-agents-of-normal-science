import math

def predict(experiment):
    # Base law: T0(S)=(1+0.03 S)^-0.7 at departure, times reciprocal G on built rings.
    # Toy pack model (see paper): kivs released at same station+direction form a pack.
    # After 5.5 beats of cumulative travel on sarn-bearing departures, each segment
    # gets a relative excess -3e-5 * S_dep * (pack_size-1). Single kivs: no pack term.
    gates = experiment.get("gates", []) or []
    sarn_list = experiment.get("sarn", []) or []
    sarn = {}
    for d in sarn_list:
        if "station" in d:
            sarn[d["station"]] = d.get("amount", 0.0)
        elif "from" in d:
            for s in range(d["from"], d["to"]):
                sarn[s] = d.get("amount", 0.0)
    kivs = experiment.get("kivs", []) or []
    # pack size per (station, direction)
    from collections import Counter
    pack = Counter((k["station"], k["direction"]) for k in kivs)
    inst = experiment.get("instrument")
    N = experiment.get("stations")
    G = 1.0
    if inst != "span" and N:
        fsum = 0.0
        for S in sarn.values():
            fsum += 1.0 - (1.0 + 0.03 * S) ** (-0.7)
        denom = 1.0 - fsum / N
        if denom > 0:
            G = 1.0 / denom
    events = []
    for ki, k in enumerate(kivs):
        st = k["station"]
        direction = k["direction"]
        n_pack = pack[(st, direction)]
        t = 0.0
        sarn_time = 0.0
        # walk station by station; record gate crossings in travel order.
        # gate g is crossed when leaving station g (rightward) or g+1 (leftward).
        # Simulate up to a generous bound and keep only requested gates.
        pos = st
        # We need departure sarn for the segment that crosses each gate.
        # Rightward: crossing gate g means departing station g.
        # Leftward: crossing gate g means departing station g+1.
        remaining = set(gates)
        steps = 0
        while remaining and steps < 100000:
            steps += 1
            if direction == 1:
                dep = pos
                gate_crossed = pos
                pos += 1
            else:
                dep = pos
                gate_crossed = pos - 1
                pos -= 1
            S = sarn.get(dep, 0.0)
            T0 = (1.0 + 0.03 * S) ** (-0.7) if S else 1.0
            rel = 0.0
            if S and n_pack > 1 and sarn_time > 5.5:
                rel = -3e-5 * S * (n_pack - 1)
            dt = T0 * G * (1.0 + rel)
            t += dt
            if S:
                sarn_time += dt
            if gate_crossed in remaining:
                events.append([t, ki, gate_crossed, direction])
                remaining.discard(gate_crossed)
            if inst == "span" and (pos < 0 or pos >= 2000):
                break
            if inst != "span" and N:
                pos %= N
    events.sort(key=lambda e: (e[0], e[1]))
    return {"gate_events": events}
