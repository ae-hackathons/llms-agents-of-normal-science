import random, math
import numpy as np

_ANCH = {0:1.0,1:0.979347,2:0.959904,3:0.94151,4:0.92319,5:0.90638,6:0.89031,
 7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,
 14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,
 21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,
 28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,
 55:0.50566,60:0.48726}
_K = sorted(_ANCH)
_INS = {"span":1000000,"ring10":10,"ring20":20,"ring40b":40,
        "band100":100,"band1000":1000,"ring10h":10}
T_CARRY = 5.49
P_MAX = 0.0444
K_MM = 0.90


def _f(a):
    if a <= 0: return 1.0
    if a >= _K[-1]:
        x0, x1 = _K[-2], _K[-1]
        return _ANCH[x1] + (a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    for j in range(1, len(_K)):
        if _K[j] >= a:
            x0, x1 = _K[j-1], _K[j]
            return _ANCH[x0] + (a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    return 1.0


def _p(a):
    return P_MAX*a/(a+K_MM) if a > 0 else 0.0


def _size(e):
    N = e.get("stations")
    if N is None: N = _INS.get(e.get("instrument"), 10)
    return int(N)


def _one(e, seed):
    rng = random.Random(seed)
    N = _size(e)
    sarn = {}
    for dep in e.get("sarn", []) or []:
        x = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]) % N
            sarn[s] = sarn.get(s, 0.0) + x
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                s %= N
                sarn[s] = sarn.get(s, 0.0) + x

    def mf():
        return (N + sum(_f(v)-1.0 for v in sarn.values() if v > 1e-12))/N

    kivs = []
    for i, kv in enumerate(e.get("kivs", []) or []):
        kivs.append({"i": i, "s": int(kv["station"]) % N,
                     "d": 1 if int(kv["direction"]) >= 0 else -1,
                     "x": 0.0, "cargo": None})
    gates = set(int(g) for g in (e.get("gates", []) or []))
    dur = float(e.get("duration", 0.0))
    events = []
    changes = []
    t = 0.0
    guard = 0
    while t < dur-1e-15 and guard < 3000000:
        guard += 1
        M = mf()
        best = dur
        for k in kivs:
            a = sarn.get(k["s"], 0.0)
            r = M/_f(a) if a > 0 else M
            if r <= 1e-12: r = 1e-12
            te = t + max((1.0-k["x"])/r, 0.0)
            if te < best: best = te
            if k["cargo"] is not None and k["cargo"] < best:
                best = k["cargo"]
        if best >= dur-1e-15:
            break
        dt = best-t
        for k in kivs:
            a = sarn.get(k["s"], 0.0)
            r = M/_f(a) if a > 0 else M
            if r <= 1e-12: r = 1e-12
            k["x"] = min(1.0, k["x"] + r*dt)
        t = best
        for k in kivs:
            if k["cargo"] is not None and abs(k["cargo"]-t) < 1e-9:
                sarn[k["s"]] = sarn.get(k["s"], 0.0)+1.0
                changes.append((t, k["s"], 1.0))
                k["cargo"] = None
        for k in kivs:
            if k["x"] >= 1.0-1e-9:
                s, d = k["s"], k["d"]
                g = s if d == 1 else (s-1) % N
                if g in gates:
                    events.append([t, k["i"], g, d])
                a = sarn.get(s, 0.0)
                if k["cargo"] is None and a >= 1.0 and rng.random() < _p(a):
                    sarn[s] = a-1.0
                    changes.append((t, s, -1.0))
                    k["cargo"] = t + T_CARRY
                k["s"] = (s+d) % N
                k["x"] = 0.0
    return events, changes


def predict(experiment):
    e = experiment
    N = _size(e)
    kivs = e.get("kivs", []) or []
    dur = float(e.get("duration", 0.0) or 0.0)
    R = 80 if dur*max(1, len(kivs)) <= 4000 else 24
    allev, allch = [], []
    for r in range(R):
        ev, ch = _one(e, 12345+r)
        allev.append(ev)
        allch.append(ch)

    out = []
    for i in range(len(kivs)):
        seqs = [[x for x in allev[r] if x[1] == i] for r in range(R)]
        L = min(len(x) for x in seqs) if seqs else 0
        for j in range(L):
            ts = [seqs[r][j][0] for r in range(R)]
            out.append([float(np.mean(ts)), i,
                        int(seqs[0][j][2]), int(seqs[0][j][3])])
    out.sort(key=lambda x: (x[0], x[1], x[2]))

    gg = e.get("gauges") or {}
    times = [float(x) for x in (gg.get("times", []) or [])]
    stations = [int(s) % N for s in (gg.get("stations", []) or [])]
    base = {}
    for dep in e.get("sarn", []) or []:
        x = float(dep.get("amount", 0.0))
        if "station" in dep:
            s = int(dep["station"]) % N
            base[s] = base.get(s, 0.0) + x
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                s %= N
                base[s] = base.get(s, 0.0) + x

    rows = []
    for tt in times:
        for stn in stations:
            vals = []
            for r in range(R):
                v = base.get(stn, 0.0)
                for (tc, sc, dq) in allch[r]:
                    if sc == stn and tc < tt-1e-15:
                        v += dq
                vals.append(max(v, 0.0))
            rows.append([tt, stn, float(np.mean(vals))])
    return {"gate_events": out, "gauge": rows}
