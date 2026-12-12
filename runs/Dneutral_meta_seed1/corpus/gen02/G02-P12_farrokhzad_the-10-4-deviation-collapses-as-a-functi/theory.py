import math
_F = {1.10:5.2e-05,1.08:0.000345,1.06:0.000568,1.04:0.000426,1.02:0.000337,1.00:0.000285,0.98:0.000262,0.96:0.000162,0.94:9.8e-05,0.92:3.7e-05,0.90:0.000501,0.88:0.000475,0.86:0.000303,0.84:0.000276,0.82:0.000207,0.80:7.1e-05,0.78:0.000251,0.76:0.000375,0.74:0.000326,0.72:0.00016,0.70:7.7e-05,0.68:0.000214,0.66:0.000243,0.64:0.000184,0.62:6.2e-05,0.60:0.000149,0.58:0.000167,0.54:-9.9e-05,0.52:0.000361}
_CENTERS = sorted((k+0.01, v) for k, v in _F.items())
def _Fval(tau):
    if tau <= _CENTERS[0][0]:
        return _CENTERS[0][1]
    if tau >= _CENTERS[-1][0]:
        return _CENTERS[-1][1]
    for i in range(len(_CENTERS)-1):
        x0, y0 = _CENTERS[i]; x1, y1 = _CENTERS[i+1]
        if x0 <= tau <= x1:
            return y0 + (y1-y0)*(tau-x0)/(x1-x0) if x1 != x0 else y0
    return 0.0
def _tau0(a):
    if a <= 0:
        return 1.0
    import math
    n = math.floor(a); f = a-n
    if f < 1e-12:
        return 1.0/((1.0+0.03*a)**0.7)
    tn = 1.0 if n == 0 else 1.0/((1.0+0.03*n)**0.7)
    tn1 = 1.0/((1.0+0.03*(n+1))**0.7)
    return (1.0-f)*tn + f*tn1
_KNOWN_STATIONS = {"span":2000,"hi3000":2000,"twinspan":2000,"win500":2000,"big4000":4000,"halfwindow2000":2000,"mid1000full":1000,"offset2000":2000,"dense500":500,"strong500":500,"verran500":500}
def predict(experiment):
    instrument = experiment.get("instrument")
    stations = experiment.get("stations")
    if stations is None:
        stations = _KNOWN_STATIONS.get(instrument, 2000)
    stations = int(stations or 2000)
    sarn = [0.0]*stations
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if dep.get("station") is not None:
            st = int(dep["station"])
            if 0 <= st < stations:
                sarn[st] += amt
        elif dep.get("from") is not None:
            a = int(dep["from"]); b = int(dep["to"])
            for st in range(max(a,0), min(b, stations)):
                sarn[st] += amt
    tau0 = [_tau0(x) for x in sarn]
    native_span = (instrument is None or instrument == "span")
    if native_span:
        M = 1.0
    else:
        M = sum(tau0)/float(stations) if stations else 1.0
    tau = []
    for x in sarn:
        if x <= 0:
            tau.append(_tau0(x)/M if not native_span else _tau0(x))
        else:
            n = math.floor(x); f = x-n
            if f < 1e-12:
                tp = _tau0(x)/M if not native_span else _tau0(x)
                tau.append(tp*(1.0-_Fval(tp)))
            else:
                total = 0.0
                for nn, w in ((n,1.0-f),(n+1,f)):
                    if nn == 0:
                        tp = 1.0/M if not native_span else 1.0
                        total += w*tp
                    else:
                        tp = _tau0(nn)/M if not native_span else _tau0(nn)
                        total += w*tp*(1.0-_Fval(tp))
                tau.append(total)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = experiment.get("duration", None)
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]); direction = int(kiv["direction"])
        t = 0.0; st = start
        while 0 <= st < stations:
            t += tau[st]
            if duration is not None and t > float(duration)+1e-9:
                break
            if direction > 0:
                if st in gates:
                    events.append([t, kiv_idx, st, 1])
                st += 1
                if st >= stations:
                    if native_span:
                        break
                    st = 0
            else:
                gate = (st-1) % stations if not native_span else st-1
                if gate in gates:
                    events.append([t, kiv_idx, gate, -1])
                st -= 1
                if st < 0:
                    if native_span:
                        break
                    st = stations-1
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges", None)
    if gauges:
        rows = []
        for tm in gauges.get("times", []):
            for st in gauges.get("stations", []):
                st_i = int(st)
                rows.append([float(tm), st_i, float(sarn[st_i]) if 0 <= st_i < stations else 0.0])
        out["gauge"] = rows
    return out
