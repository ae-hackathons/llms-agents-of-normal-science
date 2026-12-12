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
    pts=[(2.0,0.35,2.16e-4),(4.0,0.35,1.23e-4),(5.0,0.019,2.63e-4),(5.0,0.35,0.67e-4),(6.0,0.35,8.26e-4),(7.0,0.35,7.11e-4),(8.0,0.35,6.73e-4),(9.0,0.35,6.49e-4),(10.0,0.034,2.70e-4),(10.0,0.20,4.27e-4),(10.0,0.35,5.35e-4),(11.0,0.35,4.70e-4),(12.0,0.35,4.35e-4),(15.0,0.35,2.36e-4),(18.0,0.35,1.06e-4),(20.0,0.056,2.53e-4),(20.0,0.35,0.20e-4),(22.0,0.35,4.57e-4),(25.0,0.35,3.92e-4),(30.0,0.072,0.14e-4),(30.0,0.145,1.86e-4),(30.0,0.35,1.66e-4),(35.0,0.35,0.36e-4),(60.0,0.103,1.05e-4),(60.0,0.35,1.19e-4)]
    def c_of(a,D):
        if a<=0: return 0.0
        num=0.0; den=0.0
        for pa,pd,pc in pts:
            dist=((a-pa)/20.0)**2+((D-pd)/0.15)**2
            w=1.0/(dist+1e-9); num+=w*pc; den+=w
        return num/den if den>0 else 0.0
    def f35(a,b):
        if b<=0: return 1.0
        if b>=4: return 0.0
        tables={1:[(0.0,0.0),(6.0,0.0),(10.0,1.0),(15.0,0.97),(22.0,0.31),(25.0,0.31),(60.0,0.31)],2:[(0.0,0.0),(6.0,0.0),(10.0,0.0),(15.0,0.98),(22.0,0.31),(25.0,0.31),(60.0,0.31)],3:[(0.0,0.0),(6.0,0.0),(10.0,0.0),(15.0,0.0),(22.0,0.0),(25.0,0.0),(60.0,0.0)]}
        tab=tables.get(int(b), tables[3])
        if a<=tab[0][0]: return tab[0][1]
        for i in range(len(tab)-1):
            x0,y0=tab[i]; x1,y1=tab[i+1]
            if x0<=a<=x1: return y0+(y1-y0)*(a-x0)/(x1-x0) if x1>x0 else y0
        return tab[-1][1]
    def ssat(a):
        return 5.0 if a>0 else 0.0
    D=sum(1.0-seg(a) for a in amount.values() if a)/float(stations)
    factor=1.0/(1.0-D) if D<0.999999 else 1.0
    kivs=experiment.get("kivs",[]) or []
    from collections import Counter
    grp=Counter((int(k["station"]),int(k["direction"])) for k in kivs)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    events=[]
    T_FULL=2.0; D_BARE=2.0
    for idx,kiv in enumerate(kivs):
        x=int(kiv["station"]); d=int(kiv["direction"]); t=0.0; m=grp[(x,d)]
        hist=[]; S=0.0; Bc=0.0; kA=0; bare_run=0; gap_f=0.0; gap_b=0; settled=True
        while 0<=x<stations:
            if (d==1 and x>=stations-1) or (d==-1 and x<=0): break
            a=amount.get(x,0.0)
            if a>0:
                if bare_run>0:
                    gap_f=f35(a,bare_run); gap_b=bare_run; bare_run=0; kA=0; settled=False
                kA+=1
                cur=c_of(a,D); hist.append(cur)
                window=hist[-5:]; mean_c=sum(window)/len(window)
                if settled and kA<=5 and gap_b==0 and S==0.0: f=0.0
                elif kA<=5:
                    f=gap_f if not settled else 1.0
                    if settled: f=1.0
                else: f=1.0
                shift=m*mean_c*f
                if (not settled) and kA<=2 and gap_b>=2: shift+=m*2.0e-4*(D/0.35 if D>0 else 0.0)
                sa=ssat(a); g=sa/20.0 if sa>0 else 0.0
                S=min(sa, S+g) if sa>0 else S
                Bc=min(12.0,Bc+1.0)
            else:
                bare_run+=1
                shift=m*1.13e-4*Bc
                hist.append(hist[-1] if hist else 0.0)
                S=max(0.0,S-D_BARE); Bc*=0.7
            hop=seg(a)*factor-shift
            if hop<0.05: hop=0.05
            t+=hop
            if duration>0 and t>duration: break
            gg=x if d==1 else x-1
            if gg in gates: events.append([t,idx,gg,d])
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
