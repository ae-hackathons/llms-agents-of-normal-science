import math
_P = 0.181819875
_T0 = 0.90907025
_B = 2.14422663e-06
_C = 5.16304966e-04
_MU = 2.04444998
_SIG = 2.63369616
_ALPHA = 3.22818501e-06
_BETA = -1.67135356e-05
_D = 6.14814417e-06
_DC = 181.86304813
_S = 3.38426511e-07
_M1 = 3.1911239467942636
_M2 = 0.20999156118143458
_KNOWN_STATIONS = {"span":2000,"hi3000":2000,"twinspan":2000,"win500":2000,"big4000":4000,"halfwindow2000":2000,"mid1000full":1000,"offset2000":2000,"dense500":500,"strong500":500,"verran500":500,"farrokhzad750":750}
_nodes = [(-3.0,0.00443185),(-2.5,0.017528),(-2.0,0.053991),(-1.5,0.129518),(-1.0,0.241971),(-0.5,0.352065),(0.0,0.398942),(0.5,0.352065),(1.0,0.241971),(1.5,0.129518),(2.0,0.053991),(2.5,0.017528),(3.0,0.00443185)]
_wsum = sum(w for _,w in _nodes)
_nodes = [(x,w/_wsum) for x,w in _nodes]
def _tau0(a):
    if a <= 0:
        return 1.0
    n = math.floor(a); f = a - n
    if f < 1e-12:
        return 1.0/((1.0+0.03*a)**0.7)
    tn = 1.0 if n == 0 else 1.0/((1.0+0.03*n)**0.7)
    return (1.0-f)*tn + f*(1.0/((1.0+0.03*(n+1))**0.7))
def _A(n):
    return _C * math.exp(-((math.log(float(n))-_MU)**2)/(2.0*_SIG*_SIG))
def _shape(v):
    total = 0.0
    for x,w in _nodes:
        total += w * (1.0 - (((v + x*_S - _T0)/_P) % 1.0))
    return total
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
            for st in range(max(int(dep["from"]),0), min(int(dep["to"]), stations)):
                sarn[st] += amt
    tau0 = [_tau0(x) for x in sarn]
    native = (instrument is None or instrument == "span")
    M = 1.0 if native else (sum(tau0)/float(stations) if stations else 1.0)
    frac = {}
    for x in sarn:
        if x <= 0:
            frac[0] = frac.get(0,0.0) + 1.0/stations
        else:
            n = math.floor(x); f = x-n
            if f < 1e-12:
                frac[int(n)] = frac.get(int(n),0.0) + 1.0/stations
            else:
                frac[int(n)] = frac.get(int(n),0.0) + (1.0-f)/stations
                frac[int(n)+1] = frac.get(int(n)+1,0.0) + f/stations
    def speed_corr(n, d):
        if n == 0:
            return M if not native else 1.0
        tp = _tau0(n) if native else _tau0(n)/M
        v = 1.0/tp
        shift = _ALPHA*(math.log(float(n))-_M1) + _BETA*(frac.get(int(n),0.0)-_M2)
        vshape = v - shift + (_D if d >= _DC else 0.0)
        dv = _B + _A(n)*_shape(vshape)
        return v + dv
    def tau_at(st, d):
        x = sarn[st]
        if x <= 0:
            return 1.0/M if not native else 1.0
        n = math.floor(x); f = x-n
        if f < 1e-12:
            return 1.0/speed_corr(int(n), d)
        s_lo = speed_corr(int(n), d); s_hi = speed_corr(int(n)+1, d)
        return 1.0/((1.0-f)*s_lo + f*s_hi)
    gates = set(int(g) for g in (experiment.get("gates") or []))
    duration = experiment.get("duration", None)
    events = []
    for kiv_idx, kiv in enumerate(experiment.get("kivs") or []):
        start = int(kiv["station"]); direction = int(kiv["direction"])
        t = 0.0; st = start; d = 0
        while 0 <= st < stations:
            t += tau_at(st, d); d += 1
            if duration is not None and t > float(duration)+1e-9:
                break
            if direction > 0:
                if st in gates:
                    events.append([t, kiv_idx, st, 1])
                st += 1
                if st >= stations:
                    if native:
                        break
                    st = 0
            else:
                gate = (st-1) % stations if not native else st-1
                if gate in gates:
                    events.append([t, kiv_idx, gate, -1])
                st -= 1
                if st < 0:
                    if native:
                        break
                    st = stations-1
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out = {"gate_events": events}
    gauges = experiment.get("gauges", None)
    if gauges:
        rows=[]
        for tm in gauges.get("times",[]):
            for st in gauges.get("stations",[]):
                st_i=int(st); rows.append([float(tm), st_i, float(sarn[st_i]) if 0<=st_i<stations else 0.0])
        out["gauge"]=rows
    return out
