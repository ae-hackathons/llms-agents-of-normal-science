import math

# Bare local transit time F(s): Ruiz span table (s<=30, meanF~1 there)
# plus highsarn bare values extracted via F = tau*(1-L/N)/(1-tau*L/N), N=2000.
_TABLE = [
    (0.0, 1.0), (0.25, 0.994675), (0.5, 0.989874), (0.75, 0.984362),
    (1.0, 0.979470), (1.5, 0.969444), (2.0, 0.959844), (3.0, 0.941347),
    (4.0, 0.923761), (5.0, 0.906371), (6.0, 0.890169), (7.0, 0.874638),
    (8.0, 0.860044), (9.0, 0.845764), (10.0, 0.831920), (11.0, 0.818888),
    (12.0, 0.806209), (14.0, 0.781990), (15.0, 0.770423), (17.0, 0.749346),
    (20.0, 0.719489), (22.0, 0.701340), (25.0, 0.675799), (27.0, 0.660287),
    (29.0, 0.645211), (30.0, 0.638018), (35.0, 0.605005), (40.0, 0.575728),
    (45.0, 0.549870), (50.0, 0.526382), (55.0, 0.505283), (60.0, 0.486717),
]

def _F(s):
    s = float(s)
    if s <= 0.0:
        return 1.0
    if s >= _TABLE[-1][0]:
        # power-law extrapolation v=(1+s/33.08)^0.6965
        return (1.0 + s / 33.08) ** (-0.6965)
    for i in range(len(_TABLE) - 1):
        x0, y0 = _TABLE[i]
        x1, y1 = _TABLE[i + 1]
        if x0 <= s <= x1:
            if x1 == x0:
                return y0
            t = (s - x0) / (x1 - x0)
            return y0 + t * (y1 - y0)
    return 1.0

def predict(experiment):
    experiment = experiment or {}
    n = int(experiment.get("stations") or 1000000)
    sarn = {}
    for dep in experiment.get("sarn") or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep:
            st = int(dep["station"]) % n
            sarn[st] = sarn.get(st, 0.0) + amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]), int(dep["to"])):
                key = st % n
                sarn[key] = sarn.get(key, 0.0) + amt
    # Ring mean of bare F over ALL n stations (undeposited: F=1)
    sumF = float(n)
    for st, amt in sarn.items():
        sumF += _F(amt) - 1.0
    meanF = sumF / n if n > 0 else 1.0
    if meanF <= 0:
        meanF = 1.0
    gates = set(int(g) % n for g in (experiment.get("gates") or []))
    duration = float(experiment.get("duration", 0.0))
    events = []
    for idx, kiv in enumerate(experiment.get("kivs") or []):
        x = int(kiv["station"]) % n
        d = 1 if int(kiv["direction"]) >= 0 else -1
        t = 0.0
        for _ in range(1000000):
            t += _F(sarn.get(x, 0.0)) / meanF
            if t > duration:
                break
            g = x if d == 1 else (x - 1) % n
            if g in gates:
                events.append([t, idx, g, d])
            x = (x + d) % n
    events.sort(key=lambda e: (e[0], e[1], e[2]))
    gauge = []
    gauges = experiment.get("gauges") or {}
    if gauges:
        for tm in gauges.get("times") or []:
            tm = float(tm)
            if tm > duration:
                continue
            for st in gauges.get("stations") or []:
                st = int(st)
                gauge.append([tm, st, float(sarn.get(st % n, 0.0))])
    return {"gate_events": events, "gauge": gauge}
