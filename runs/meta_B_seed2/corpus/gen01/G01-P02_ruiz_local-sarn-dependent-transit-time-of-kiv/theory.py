import numpy as np

_A = np.array([0.0,0.25,0.5,0.75,1.0,1.5,2.0,3.0,4.0,5.0,6.0,7.0,8.0,9.0,10.0,11.0,12.0,14.0,15.0,17.0,20.0,22.0,25.0,27.0,29.0,30.0])
_TAU = np.array([0.999970,0.994675,0.989874,0.984362,0.979470,0.969444,0.959844,0.941347,0.923761,0.906372,0.890169,0.874638,0.860044,0.845764,0.831913,0.818888,0.806209,0.781990,0.770602,0.749346,0.719558,0.701340,0.675712,0.660287,0.645211,0.638152])

def _slopes(x, y):
    h = np.diff(x); d = np.diff(y) / h; m = np.zeros_like(y)
    m[0] = d[0]; m[-1] = d[-1]
    for i in range(1, len(y) - 1):
        if d[i-1] * d[i] <= 0:
            m[i] = 0.0
        else:
            w1 = 2 * h[i] + h[i-1]; w2 = h[i] + 2 * h[i-1]
            m[i] = (w1 + w2) / (w1 / d[i-1] + w2 / d[i])
    if len(x) > 2:
        m[0] = ((2*h[0]+h[1])*d[0] - h[0]*d[1]) / (h[0]+h[1])
        m[-1] = ((2*h[-1]+h[-2])*d[-1] - h[-1]*d[-2]) / (h[-1]+h[-2])
    return m

_M = _slopes(_A, _TAU)

def _tau(a):
    a = float(a)
    if a <= _A[0]:
        return float(_TAU[0])
    if a >= _A[-1]:
        # linear extrapolation with final segment slope, floored
        slope = (_TAU[-1] - _TAU[-2]) / (_A[-1] - _A[-2])
        return float(max(0.05, _TAU[-1] + slope * (a - _A[-1])))
    i = int(np.searchsorted(_A, a) - 1)
    i = min(max(i, 0), len(_A) - 2)
    h = _A[i+1] - _A[i]; t = (a - _A[i]) / h
    h00 = 2*t**3 - 3*t**2 + 1; h10 = t**3 - 2*t**2 + t
    h01 = -2*t**3 + 3*t**2; h11 = t**3 - t**2
    return float(h00*_TAU[i] + h10*h*_M[i] + h01*_TAU[i+1] + h11*h*_M[i+1])

def predict(experiment):
    exp = experiment or {}
    N = int(exp.get("stations") or 1000000)
    sarn = {}
    for dep in exp.get("sarn") or []:
        if "station" in dep:
            s = int(dep["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
        elif "from" in dep and "to" in dep:
            amt = float(dep["amount"])
            for s in range(int(dep["from"]), int(dep["to"])):
                ss = s % N
                sarn[ss] = sarn.get(ss, 0.0) + amt
    gates_wanted = set(int(g) % N for g in (exp.get("gates") or []))
    duration = exp.get("duration")
    events = []
    for kiv_index, kiv in enumerate(exp.get("kivs") or []):
        start = int(kiv["station"]) % N
        direction = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        pos = start; t = 0.0; seen = set(); steps = 0
        max_steps = 4 * N + 10000
        while steps < max_steps:
            t += _tau(sarn.get(pos, 0.0))
            gate = pos if direction == 1 else (pos - 1) % N
            if gate in gates_wanted:
                events.append([float(t), int(kiv_index), int(gate), int(direction)])
                seen.add(gate)
            pos = (pos + direction) % N; steps += 1
            if duration is not None and t >= float(duration):
                break
            if duration is None and gates_wanted and seen >= gates_wanted:
                break
            if duration is None and not gates_wanted:
                break
    events.sort(key=lambda r: (r[0], r[1]))
    out = {"gate_events": events}
    gauges = exp.get("gauges") or {}
    if gauges:
        rows = []
        for tt in gauges.get("times") or []:
            for ss in gauges.get("stations") or []:
                rows.append([float(tt), int(ss), float(sarn.get(int(ss) % N, 0.0))])
        out["gauge"] = rows
    return out
