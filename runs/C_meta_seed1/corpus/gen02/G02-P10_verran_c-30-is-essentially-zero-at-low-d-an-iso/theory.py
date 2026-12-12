def predict(experiment):
    instrument = str(experiment.get("instrument", "") or "")
    known = {"span": 1000000, "biginst": 20000, "g2n40000": 40000,
             "g2n5000": 5000, "g2n10000": 10000, "g2n20000": 20000,
             "midinst5k": 5000, "testinst2k": 2000, "zofia2000": 2000,
             "zofia10000": 10000, "zofiaspanlike": 2000, "an100k": 100000,
             "henrik500": 500, "amara200": 200}
    stations = int(experiment.get("stations", 0) or 0)
    if stations <= 0:
        stations = known.get(instrument, 2000)
    elif instrument == "span" and stations <= 2000:
        stations = 1000000
    duration = float(experiment.get("duration", 0) or 0)
    amount = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            amount[int(dep["station"])] = amount.get(int(dep["station"]), 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                amount[s] = amount.get(s, 0.0) + float(dep["amount"])
    def seg(a):
        return (1.0 + 0.03 * a) ** (-0.7)
    # Measured low-D co-moving c(A) in beats per kiv (G02-P07 low-D sweeps,
    # G02-P08 m=1 block deltas, and the new A=30 points of this paper).
    cpts = [(0.0, 0.0), (5.0, 2.5e-4), (10.0, 2.98e-4), (20.0, 2.51e-4),
            (30.0, 0.10e-4), (60.0, 1.05e-4)]
    def c_of(a):
        if a <= 0:
            return 0.0
        if a >= cpts[-1][0]:
            return cpts[-1][1]
        for (a1, c1), (a2, c2) in zip(cpts, cpts[1:]):
            if a1 <= a <= a2:
                if a2 == a1:
                    return c1
                return c1 + (c2 - c1) * (a - a1) / (a2 - a1)
        return 0.0
    D = sum(1.0 - seg(a) for a in amount.values() if a) / float(stations)
    factor = 1.0 / (1.0 - D) if D < 0.999999 else 1.0
    kivs = experiment.get("kivs", []) or []
    from collections import Counter
    grp = Counter((int(k["station"]), int(k["direction"])) for k in kivs)
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    events = []
    for idx, kiv in enumerate(kivs):
        x = int(kiv["station"]); d = int(kiv["direction"]); t = 0.0
        m = grp[(x, d)]
        while 0 <= x < stations:
            if (d == 1 and x >= stations - 1) or (d == -1 and x <= 0):
                break
            a = amount.get(x, 0.0)
            hop = seg(a) * factor - m * c_of(a)
            if hop < 0.05:
                hop = 0.05
            t += hop
            if duration > 0 and t > duration:
                break
            g = x if d == 1 else x - 1
            if g in gates:
                events.append([t, idx, g, d])
            x += d
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        rows = []
        for tm in gauges["times"]:
            for st in gauges["stations"]:
                rows.append([float(tm), int(st), float(amount.get(int(st), 0.0))])
        out["gauge"] = rows
    return out
