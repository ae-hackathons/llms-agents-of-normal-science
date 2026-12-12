def predict(experiment):
    # Local law: tau(s) = 1 / (1 + k*a_s)**p, k=0.02995, p=0.7015 (free fit; round form 0.030, 0.70)
    k = 0.02995
    p = 0.7015
    stations = experiment.get("stations", 2000)
    try:
        stations = int(stations)
    except Exception:
        stations = 2000
    a = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            a[int(dep["station"])] = float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]), int(dep["to"])):
                a[s] = float(dep["amount"])
    def tau(s):
        av = a.get(s, 0.0)
        if av <= 0:
            return 1.0
        return 1.0 / ((1.0 + k * av) ** p)
    gates = [int(g) for g in (experiment.get("gates", []) or [])]
    events = []
    for idx, kiv in enumerate(experiment.get("kivs", []) or []):
        s = int(kiv["station"])
        d = int(kiv["direction"])
        t = 0.0
        pos = s
        # walk cell by cell; gate g (rightward) is crossed after traversing cell g,
        # gate g (leftward) after traversing cell g+1
        # Precompute crossing times for all gates ahead in the direction of travel.
        if d == 1:
            # cells s, s+1, ...
            remaining = sorted([g for g in gates if g >= s])
            cell = s
            for g in remaining:
                while cell <= g:
                    if cell < 0 or cell >= stations:
                        break
                    t += tau(cell)
                    cell += 1
                if cell > g:
                    events.append([round(t, 10), idx, g, 1])
        elif d == -1:
            remaining = sorted([g for g in gates if g < s], reverse=True)
            cell = s
            for g in remaining:
                # traverse cells down to g+1
                while cell >= g + 1:
                    if cell < 0 or cell >= stations:
                        break
                    t += tau(cell)
                    cell -= 1
                if cell == g:
                    events.append([round(t, 10), idx, g, -1])
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    return {"gate_events": events}
