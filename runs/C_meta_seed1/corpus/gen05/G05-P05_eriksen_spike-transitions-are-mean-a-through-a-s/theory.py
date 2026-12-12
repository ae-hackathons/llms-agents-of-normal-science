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
    pts=[(2.0,0.35,2.16e-4),(4.0,0.35,1.23e-4),(5.0,0.019,2.63e-4),(5.0,0.35,0.67e-4),(6.0,0.35,8.26e-4),(7.0,0.35,7.11e-4),(8.0,0.35,6.73e-4),(9.0,0.35,6.49e-4),(10.0,0.034,2.70e-4),(10.0,0.20,4.27e-4),(10.0,0.35,5.35e-4),(11.0,0.35,4.70e-4),(12.0,0.35,4.35e-4),(15.0,0.35,2.36e-4),(18.0,0.35,1.06e-4),(20.0,0.056,2.53e-4),(20.0,0.35,0.20e-4),(21.0,0.35,5.14e-4),(22.0,0.35,4.57e-4),(25.0,0.35,3.92e-4),(30.0,0.072,0.14e-4),(30.0,0.145,1.86e-4),(30.0,0.35,1.66e-4),(35.0,0.35,0.36e-4),(60.0,0.103,1.05e-4),(60.0,0.35,1.19e-4)]
    def c_of(a,D):
        if a<=0: return 0.0
        use=[]
        for pa,pd,pc in pts:
            if a<21.0 and pa>=21.0: continue
            if a>=21.0 and pa<=20.0: continue
            use.append((pa,pd,pc))
        if not use: use=pts
        num=0.0; den=0.0
        for pa,pd,pc in use:
            dist=((a-pa)/20.0)**2+((D-pd)/0.15)**2
            w=1.0/(dist+1e-9); num+=w*pc; den+=w
        return num/den if den>0 else 0.0
    def bstar(a):
        if a<8: return 1
        if a<20: return 2
        return 1
    DELTA=5.5
    D=sum(1.0-seg(a) for a in amount.values() if a)/float(stations)
    factor=1.0/(1.0-D) if D<0.999999 else 1.0
    from collections import Counter
    kivs=experiment.get("kivs",[]) or []
    grp=Counter((int(k["station"]),int(k["direction"])) for k in kivs)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    events=[]
    for idx,kiv in enumerate(kivs):
        x=int(kiv["station"]); d=int(kiv["direction"]); t=0.0; m=grp[(x,d)]
        hist=[]; bare_run=0; had_A=False; interrupted=False; bc_hops_left=0
        a_hist=[]; prev_a=None
        while 0<=x<stations:
            if (d==1 and x>=stations-1) or (d==-1 and x<=0): break
            a=amount.get(x,0.0)
            gap_bare=bare_run
            if a>0 and bare_run>0 and had_A:
                if bare_run>=bstar(a): interrupted=True
                bare_run=0
            src_A=0.0; src_found=False
            target=t-DELTA
            for ct,sa in hist:
                if abs(ct-target)<1.2:
                    src_A=sa; src_found=True
            had_before=had_A
            if a>0:
                had_A=True
                a_hist.append(a)
                if had_before and not interrupted:
                    if gap_bare==0 and prev_a is not None and prev_a>0:
                        window=a_hist[-6:]
                        meanA=sum(window)/len(window)
                        shift=m*c_of(meanA,D)
                    else:
                        shift=m*c_of(a,D)
                else:
                    if src_found and src_A>0:
                        shift=m*c_of(a,D)
                        if interrupted and bc_hops_left>0: shift+=m*0.6e-4
                    else:
                        shift=0.0
                if bc_hops_left>0: bc_hops_left-=1
            else:
                bare_run+=1
                if had_A and bc_hops_left==0 and bare_run==1: bc_hops_left=5
                shift=m*1.8e-4 if (src_found and src_A>0) else 0.0
                if bc_hops_left>0: bc_hops_left-=1
            prev_a=a
            hop=seg(a)*factor-shift
            if hop<0.05: hop=0.05
            t+=hop
            hist.append((t,a))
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
