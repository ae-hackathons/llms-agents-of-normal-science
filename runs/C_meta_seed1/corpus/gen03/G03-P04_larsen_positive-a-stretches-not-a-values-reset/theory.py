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
    pts=[(2.0,0.35,2.27e-4),(4.0,0.35,1.23e-4),(5.0,0.019,2.63e-4),(5.0,0.35,0.71e-4),(6.0,0.35,8.26e-4),(10.0,0.034,2.70e-4),(10.0,0.20,4.27e-4),(10.0,0.35,5.35e-4),(15.0,0.35,2.36e-4),(20.0,0.056,2.53e-4),(20.0,0.35,0.21e-4),(25.0,0.35,3.92e-4),(30.0,0.072,0.15e-4),(30.0,0.145,1.86e-4),(30.0,0.35,1.66e-4),(60.0,0.103,1.05e-4),(60.0,0.35,1.25e-4)]
    def c_of(a,D):
        if a<=0: return 0.0
        num=0.0; den=0.0
        for pa,pd,pc in pts:
            dist=((a-pa)/20.0)**2+((D-pd)/0.15)**2
            w=1.0/(dist+1e-9); num+=w*pc; den+=w
        return num/den if den>0 else 0.0
    D=sum(1.0-seg(a) for a in amount.values() if a)/float(stations)
    factor=1.0/(1.0-D) if D<0.999999 else 1.0
    kivs=experiment.get("kivs",[]) or []
    from collections import Counter
    grp=Counter((int(k["station"]),int(k["direction"])) for k in kivs)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    events=[]
    for idx,kiv in enumerate(kivs):
        x=int(kiv["station"]); d=int(kiv["direction"]); t=0.0; m=grp[(x,d)]
        hist=[]; stretch_pos=0; bare_pos=0
        while 0<=x<stations:
            if (d==1 and x>=stations-1) or (d==-1 and x<=0): break
            a=amount.get(x,0.0)
            if a>0:
                stretch_pos=stretch_pos+1 if stretch_pos>0 else 1
                bare_pos=0
                if stretch_pos<=5: shift=0.0
                else:
                    prev=hist[-5:]
                    shift=m*(sum(prev)/len(prev)) if prev else 0.0
            else:
                bare_pos=bare_pos+1 if bare_pos>0 else 1
                stretch_pos=0
                prev=hist[-5:]
                mean_c=(sum(prev)/len(prev)) if prev else 0.0
                decay=1.0 if bare_pos<=3 else (0.25 if bare_pos<=6 else 0.0)
                shift=m*mean_c*decay
            hop=seg(a)*factor-shift
            if hop<0.05: hop=0.05
            t+=hop
            hist.append(c_of(a,D))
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
