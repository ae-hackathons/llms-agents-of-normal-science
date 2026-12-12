def predict(experiment):
    instrument=str(experiment.get("instrument","") or "")
    known={"span":1000000,"biginst":20000,"g2n40000":40000,"g2n5000":5000,"g2n10000":10000,"g2n20000":20000,"midinst5k":5000,"testinst2k":2000,"zofia2000":2000,"zofia10000":10000,"zofiaspanlike":2000,"an100k":100000,"henrik500":500,"amara200":200}
    stations=int(experiment.get("stations",0) or 0)
    if stations<=0: stations=known.get(instrument,2000)
    elif instrument=="span" and stations<=2000: stations=1000000
    duration=float(experiment.get("duration",0) or 0)
    amount={}
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep: amount[int(dep["station"])]=amount.get(int(dep["station"]),0.0)+float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]),int(dep["to"])): amount[s]=amount.get(s,0.0)+float(dep["amount"])
    def seg(a): return (1.0+0.03*a)**(-0.7)
    pts=[(2.0,0.35,2.16e-4),(5.0,0.019,2.5e-4),(5.0,0.35,0.67e-4),(10.0,0.034,2.90e-4),(10.0,0.20,4.17e-4),(10.0,0.35,5.15e-4),(20.0,0.056,2.40e-4),(20.0,0.35,0.14e-4),(30.0,0.072,0.14e-4),(30.0,0.145,1.77e-4),(30.0,0.35,1.56e-4),(60.0,0.103,1.00e-4),(60.0,0.35,1.19e-4)]
    pts=[(pa,pd,pc/0.95) for pa,pd,pc in pts]
    pts.append((10.0,0.034,2.70e-4)); pts.append((10.0,0.35,5.90e-4))
    def c_of(a,D):
        if a<=0: return 0.0
        num=0.0; den=0.0
        for pa,pd,pc in pts:
            dist=((a-pa)/20.0)**2+((D-pd)/0.15)**2
            w=1.0/(dist+1e-9); num+=w*pc; den+=w
        return num/den if den>0 else 0.0
    def L_of(a):
        if a<=0: return 0.0
        if a<=10: return 5.0*a/10.0
        if a<=30: return 5.0+5.0*(a-10.0)/20.0
        return 10.0
    D=sum(1.0-seg(a) for a in amount.values() if a)/float(stations)
    factor=1.0/(1.0-D) if D<0.999999 else 1.0
    kivs=experiment.get("kivs",[]) or []
    from collections import Counter
    grp=Counter((int(k["station"]),int(k["direction"])) for k in kivs)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    events=[]
    for idx,kiv in enumerate(kivs):
        x=int(kiv["station"]); d=int(kiv["direction"]); t=0.0; m=grp[(x,d)]
        prev_a=None; a_hop_count=0
        started_in_block = amount.get(x,0.0)>0
        while 0<=x<stations:
            if (d==1 and x>=stations-1) or (d==-1 and x<=0): break
            a=amount.get(x,0.0)
            if a>0:
                if prev_a is not None and abs(a-prev_a)<1e-9:
                    a_hop_count+=1
                elif started_in_block and prev_a is None:
                    a_hop_count=999
                else:
                    a_hop_count=1
            else:
                a_hop_count=0
            prev_a=a if a>0 else None
            meff=m if a_hop_count>L_of(a) else 0
            hop=seg(a)*factor-meff*c_of(a,D)
            if hop<0.05: hop=0.05
            t+=hop
            if duration>0 and t>duration: break
            g=x if d==1 else x-1
            if g in gates: events.append([t,idx,g,d])
            x+=d
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    gauges=experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        rows=[]
        for tm in gauges["times"]:
            for st in gauges["stations"]: rows.append([float(tm),int(st),float(amount.get(int(st),0.0))])
        out["gauge"]=rows
    return out
