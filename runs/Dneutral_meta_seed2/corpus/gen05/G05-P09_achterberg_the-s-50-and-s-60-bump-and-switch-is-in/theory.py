def predict(experiment):
    import math
    exp = experiment or {}
    inst = str(exp.get("instrument", ""))
    known_n = {"span60": 2000, "highsarn": 2000, "highsarn2": 2500, "spanlike": 4000, "full300": 300, "winring4000": 4000}
    n = known_n.get(inst, int(exp.get("stations") or 2000))
    sarn = {}
    for e in exp.get("sarn", []) or []:
        if not isinstance(e, dict): continue
        amt = float(e.get("amount", 0.0))
        if e.get("station") is not None: sarn[int(e["station"])] = sarn.get(int(e["station"]), 0.0) + amt
        elif e.get("from") is not None:
            for st in range(int(e["from"]), int(e["to"])): sarn[st] = sarn.get(st, 0.0) + amt
    def tau0(s): return (1.0 + 0.03*s) ** -0.7
    def etau0(s):
        lo = math.floor(s); f = s-lo
        return tau0(float(lo)) if f <= 0 else (1-f)*tau0(float(lo)) + f*tau0(float(lo+1))
    amounts = {st: sv for st, sv in sarn.items() if 0 <= st < n}
    deficit = sum(1.0 - etau0(sv) for sv in amounts.values())
    mean_tau = max(1.0 - deficit/n, 1e-12); dn = deficit/n
    keys = [1,2,3,4,5,6,8,10,15,20,30,40,50,60]
    def dev_pred(sv):
        if sv == 0.0: return 0.0
        k = min(keys, key=lambda x: abs(x-sv)); tl = etau0(sv)
        dn1 = 0.11*tl; dn2 = 1.0-tl/1.10; dn3 = 1.0-tl/1.38
        if k == 1:
            return -min(300.0, 2250.0*(dn-dn3)) if dn >= dn3 else (-360.0*min(1.0, dn/0.05) if dn < dn2 else -min(210.0, 4500.0*(dn-dn2)))
        if k == 2:
            return -min(450.0, 4000.0*(dn-dn3)) if dn >= dn3 else (-397.0*min(1.0, dn/0.05) if dn < dn2 else -min(230.0, 4500.0*(dn-dn2)))
        if k == 3:
            return -min(600.0, 2800.0*(dn-dn3)) if dn >= dn3 else (-415.0*min(1.0, dn/0.05) if dn < dn2 else -min(600.0, 2800.0*(dn-dn2)))
        if k in (4,5,6,8):
            b = {4:4128.0,5:3050.0,6:2741.0,8:2778.0}[k]
            return -min(600.0, 4000.0*(dn-dn3)) if dn >= dn3 else (-b*dn if dn < dn2 else -min(600.0, 4000.0*(dn-dn2)))
        if k == 10:
            if dn >= dn3: return -min(600.0, 4000.0*(dn-dn3))
            if dn < dn1: return -410.0*min(1.0, dn/0.05)
            if dn < dn2: return -min(490.0, 3800.0*(dn-dn1))
            return -min(600.0, 4000.0*(dn-dn2))
        if k == 15:
            if dn < 0.155: return -2395.0*dn
            if dn < dn2: return -min(250.0, 2500.0*(dn-0.155))
            if dn < dn3: return -min(250.0, 3500.0*(dn-dn2))
            return -min(250.0, 4000.0*(dn-dn3))
        if k == 20:
            if dn < dn1: return -301.0*min(1.0, dn/0.05)
            if dn < 0.42: return -min(210.0, 2800.0*(dn-dn1))
            return -110.0
        if k == 30: return -216.0*min(1.0, dn/0.05) if dn < dn1 else -180.0
        if k == 40:
            if dn >= dn2: return -min(120.0, 550.0*(dn-dn2))
            if dn < dn1: return -59.0*min(1.0, dn/0.05)
            if dn < 0.30: return -min(240.0, 550.0*(dn-dn1))
            return -120.0
        if k == 50:
            sw = 1.0 - tl/0.92
            if dn < 0.075: return -19.0*min(1.0, dn/0.05)
            if dn < 0.37: return -min(80.0, 700.0*(dn-0.075))
            if dn < sw: return -min(160.0, 80.0+2000.0*(dn-0.37))
            return -min(140.0, 2500.0*(dn-sw))
        if k == 60:
            sw = 1.0 - tl/0.92
            if dn < 0.108: return -73.0*min(1.0, dn/0.05)
            if dn < 0.42: return -70.0
            if dn < sw: return -min(160.0, 70.0+1800.0*(dn-0.42))
            return -min(60.0, 2500.0*(dn-sw))
        return 0.0
    def tau(st):
        sv = amounts.get(int(st), 0.0)
        return (etau0(sv) + dev_pred(sv)*1e-6) / mean_tau if sv != 0.0 else etau0(sv)/mean_tau
    duration = float(exp["duration"]) if exp.get("duration") is not None else None
    gates = {int(g) for g in exp.get("gates", []) or []}
    events = []
    for kk, kiv in enumerate(exp.get("kivs", []) or []):
        s0 = int(kiv.get("station", 0)); d = 1 if int(kiv.get("direction", 1)) >= 0 else -1
        t = 0.0; x = s0; steps = 0
        while True:
            t += tau(x); steps += 1
            if duration is not None and t > duration + 1e-9: break
            g = x if d > 0 else (x-1) % n
            if g in gates: events.append([t, kk, g, d])
            x = (x+d) % n
            if duration is None and steps >= n: break
    events.sort(key=lambda r: (r[0], r[1], r[2]))
    return {"gate_events": events}
