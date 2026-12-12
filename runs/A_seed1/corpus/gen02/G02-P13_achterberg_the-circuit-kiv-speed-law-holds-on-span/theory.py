import math

def _v(a):
    return 1.0 + 0.02032*a - 4.7e-5*a*a

def _tau(a):
    return 1.0 if a <= 0 else 1.0/_v(a)

def predict(experiment):
    stations = experiment.get("stations", None)
    N = 1000000
    if isinstance(stations, int):
        N = stations
    sarn = {}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            sarn[dep["station"]] = sarn.get(dep["station"], 0.0) + float(dep["amount"])
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                sarn[s] = sarn.get(s, 0.0) + float(dep["amount"])
    rows = []
    gates = set(experiment.get("gates", []) or [])
    dur = float(experiment.get("duration", 0))
    for kidx, kv in enumerate(experiment.get("kivs", []) or []):
        s0 = int(kv["station"]); d = int(kv["direction"])
        t = 0.0
        if d == 1:
            for j in range(s0, s0 + N):
                jj = j % N
                t += _tau(sarn.get(jj, 0.0))
                if jj in gates and t <= dur:
                    rows.append([t, kidx + 1, jj, 1])
                if t > dur:
                    break
        else:
            for j in range(s0, s0 - N, -1):
                jj = j % N
                t += _tau(sarn.get(jj, 0.0))
                g = (jj - 1) % N
                if g in gates and t <= dur:
                    rows.append([t, kidx + 1, g, -1])
                if t > dur:
                    break
    rows.sort(key=lambda r: r[0])
    return {"gate_events": rows}
