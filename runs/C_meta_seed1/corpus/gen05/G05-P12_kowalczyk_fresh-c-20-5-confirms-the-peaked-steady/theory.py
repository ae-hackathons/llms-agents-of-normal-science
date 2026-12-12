def predict(experiment):
    known={"span":1000000,"biginst":20000,"g2n40000":40000,"g2n5000":5000,"g2n10000":10000,"g2n20000":20000,"midinst5k":5000,"testinst2k":2000,"zofia2000":2000,"zofia10000":10000,"zofiaspanlike":2000,"an100k":100000,"henrik500":500,"amara200":200}
    stations=int(experiment.get("stations",0) or 0) or known.get(str(experiment.get("instrument","")),2000)
    duration=float(experiment.get("duration",0) or 0)
    amount={}
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep: amount[int(dep["station"])]=amount.get(int(dep["station"]),0.0)+float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]),int(dep["to"])): amount[s]=amount.get(s,0.0)+float(dep["amount"])
    def seg(a): return (1.0+0.03*a)**(-0.7)
    def interp(pl,a):
        if a<=pl[0][0]: return pl[0][1]
        for i in range(len(pl)-1):
            x0,y0=pl[i]; x1,y1=pl[i+1]
            if x0<=a<=x1: return y0+(y1-y0)*(a-x0)/(x1-x0)
        return pl[-1][1]
    smooth=[(0.0,0.0),(2.0,2.16e-4),(4.0,1.23e-4),(5.0,0.67e-4),(5.5,3.92e-4),(6.0,8.26e-4),(7.0,7.11e-4),(8.0,6.73e-4),(9.0,6.49e-4),(10.0,5.35e-4),(11.0,4.70e-4),(12.0,4.35e-4),(15.0,2.36e-4),(18.0,1.06e-4),(20.0,0.20e-4),(20.5,4.07e-4),(21.0,5.14e-4),(22.0,4.57e-4),(25.0,3.92e-4),(30.0,1.66e-4),(35.0,0.36e-4),(60.0,1.19e-4)]
    def c_fresh(a): return interp(smooth,a) if a>0 else 0.0
    def c_step(a):
        if a<=0: return 0.0
        if a<6.0: return interp([(0.0,0.0),(2.0,2.16e-4),(4.0,1.23e-4),(5.0,0.67e-4)],min(a,5.0))
        if a<20.8: return interp([(6.0,8.26e-4),(7.0,7.11e-4),(8.0,6.73e-4),(9.0,6.49e-4),(10.0,5.35e-4),(11.0,4.70e-4),(12.0,4.35e-4),(15.0,2.36e-4),(18.0,1.06e-4),(20.0,0.20e-4)],min(max(a,6.0),20.0))
        return interp([(21.0,5.14e-4),(22.0,4.57e-4),(25.0,3.92e-4),(30.0,1.66e-4),(35.0,0.36e-4),(60.0,1.19e-4)],a)
    def bstar(a): return 1 if a<8 or a>=20 else 2
    D=sum(1.0-seg(a) for a in amount.values() if a)/float(stations)
    factor=1.0/(1.0-D) if D<0.999999 else 1.0
    from collections import Counter
    kivs=experiment.get("kivs",[]) or []
    grp=Counter((int(k["station"]),int(k["direction"])) for k in kivs)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    events=[]
    for idx,kiv in enumerate(kivs):
        x=int(kiv["station"]); d=int(kiv["direction"]); t=0.0; m=grp[(x,d)]
        hist=[]; bare_run=0; had_A=False; prev_a=None; mode="fresh"; block_t=0.0
        while 0<=x<stations:
            if (d==1 and x>=stations-1) or (d==-1 and x<=0): break
            a=amount.get(x,0.0)
            src_found=False; src_A=0.0
            for ct,sa in hist:
                if abs(ct-(t-5.5))<1.2: src_found=True; src_A=sa
            if a>0:
                if not had_A:
                    mode="fresh"; block_t=t
                elif bare_run>0:
                    if bare_run>=bstar(a): mode="fresh"; block_t=t
                    else: mode="steady"
                    bare_run=0
                elif prev_a is not None and prev_a>0 and a!=prev_a:
                    mode="change"; block_t=t
                if mode=="change" and t-block_t>=7.5: mode="steady"
                if mode=="fresh":
                    shift=m*c_fresh(a) if (src_found and src_A>0) else 0.0
                elif mode=="change":
                    nom=seg(a)*factor; end=t+nom; w0=end-7.5; num=0.0; den=0.0; prevt=0.0
                    segs=[]
                    for ct,sa in hist: segs.append((prevt,ct,sa)); prevt=ct
                    segs.append((prevt,end,a))
                    for s0,e0,sa in segs:
                        lo=max(s0,w0); hi=min(e0,end)
                        if hi>lo: num+=sa*(hi-lo); den+=(hi-lo)
                    shift=m*c_step(num/den if den>0 else a)
                else:
                    shift=m*c_fresh(a)
                had_A=True
            else:
                bare_run+=1
                shift=m*1.8e-4 if (src_found and src_A>0) else 0.0
            prev_a=a
            hop=seg(a)*factor-shift
            if hop<0.05: hop=0.05
            t+=hop; hist.append((t,a))
            if duration>0 and t>duration: break
            gg=x if d==1 else x-1
            if gg in gates: events.append([t,idx,gg,d])
            x+=d
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    gauges=experiment.get("gauges") or {}
    if gauges.get("stations") and gauges.get("times"):
        out["gauge"]=[[float(tm),int(st),float(amount.get(int(st),0.0))] for tm in gauges["times"] for st in gauges["stations"]]
    return out
