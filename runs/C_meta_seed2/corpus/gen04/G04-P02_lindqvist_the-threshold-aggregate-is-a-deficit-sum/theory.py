def predict(experiment):
    exp = experiment or {}
    inst = str(exp.get("instrument","")).strip().lower()
    n = int(exp.get("stations", 2000) or 2000)
    sarn = {}
    for dep in exp.get("sarn", []) or []:
        amt = float(dep.get("amount", 0.0))
        if "station" in dep: sarn[int(dep["station"])] = sarn.get(int(dep["station"]),0.0)+amt
        elif "from" in dep:
            for st in range(int(dep["from"]), int(dep["to"])): sarn[st]=sarn.get(st,0.0)+amt
    tau = lambda s: (1+0.03*s)**-0.70
    built = inst != "span"
    M = sum(tau(sarn.get(st,0.0)) for st in range(n))/n if built else 1.0
    X = sum(1.0-tau(v) for v in sarn.values())*(n/2000.0)
    tab = {35.0:[(0,0.0),(19,0.00283),(20.1,0.0),(68,0.00104)],40.0:[(0,0.0),(21,0.00191),(106,0.00281),(116,0.0),(155,0.00057)],45.0:[(0,0.0),(12,0.00039),(90,0.00121),(140,0.00222)],55.0:[(0,0.0),(13,0.00051),(106,0.00220)],60.0:[(0,0.0),(42,0.00216),(55.2,0.0),(75,0.00033)]}
    def interp(pts,x):
        if x<=pts[0][0]: return pts[0][1]
        for i in range(len(pts)-1):
            x0,y0=pts[i]; x1,y1=pts[i+1]
            if x0<=x<=x1: return y0+(y1-y0)*(x-x0)/(x1-x0) if x1!=x0 else y0
        return pts[-1][1]
    def frac10(s):
        ks=sorted(tab)
        if s<=ks[0]: return interp(tab[ks[0]],X)
        if s>=ks[-1]: return interp(tab[ks[-1]],X)
        for i in range(len(ks)-1):
            if ks[i]<=s<=ks[i+1]:
                w=(s-ks[i])/(ks[i+1]-ks[i]); return interp(tab[ks[i]],X)*(1-w)+interp(tab[ks[i+1]],X)*w
    from collections import Counter
    kivs=exp.get("kivs",[]) or []
    grp=Counter((int(kv["station"]),int(kv["direction"])) for kv in kivs)
    gates=set(int(g) for g in (exp.get("gates",[]) or [])); duration=float(exp.get("duration",1e18))
    wake=[0.01175,0.0085,0.0055,0.0035,0.0025,0.0016,0.0010,0.0006,0.00035,0.0002]
    out=[]
    for idx,kv in enumerate(kivs):
        x=int(kv["station"]); d=int(kv["direction"]); m=grp[(x,d)]
        if built: x%=n
        t=0.0; acc=0.0; act=False; ws=0; last=0.0; step=0
        while 0<=x<n and step<1000000:
            step+=1; s=sarn.get(x,0.0); tb=tau(s)/M if built else tau(s); st=tb
            if m>1:
                if s>=0.5:
                    ws=0; aper=frac10(s)/9.0; last=aper/2.6e-4 if aper>0 else 0.0
                    fr=aper*(m-1) if m<=10 else aper*9+aper*0.5*(m-10)
                    if act: st=tb*(1-fr)
                    else:
                        rem=5.5-acc
                        if tb>rem: st=rem+(tb-rem)*(1-fr); act=True; acc=5.5
                        else: acc+=tb
                elif act and ws<len(wake):
                    ws+=1; st=tb*(1-wake[ws-1]*last*(m-1)/9.0)
            t+=st
            if t>duration: break
            gate=x if d==1 else x-1
            if built: gate%=n
            if gate in gates: out.append([t,idx,gate,d])
            x=(x+d)%n if built else x+d
    out.sort(key=lambda e:e[0])
    return {"gate_events":out,"gauge":[]}
