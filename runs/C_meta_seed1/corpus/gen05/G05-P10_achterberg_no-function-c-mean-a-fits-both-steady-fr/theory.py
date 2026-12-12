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
    def _interp(pl,a):
        if a<=pl[0][0]: return pl[0][1]
        for i in range(len(pl)-1):
            x0,y0=pl[i]; x1,y1=pl[i+1]
            if x0<=a<=x1: return y0+(y1-y0)*(a-x0)/(x1-x0)
        return pl[-1][1]
    smooth=[(0.0,0.0),(2.0,2.16e-4),(4.0,1.23e-4),(5.0,0.67e-4),(5.5,3.92e-4),(6.0,8.26e-4),(7.0,7.11e-4),(8.0,6.73e-4),(9.0,6.49e-4),(10.0,5.35e-4),(11.0,4.70e-4),(12.0,4.35e-4),(15.0,2.36e-4),(18.0,1.06e-4),(20.0,0.20e-4),(20.5,3.70e-4),(21.0,5.14e-4),(22.0,4.57e-4),(25.0,3.92e-4),(30.0,1.66e-4),(35.0,0.36e-4),(60.0,1.19e-4)]
    def c_smooth(a):
        if a<=0: return 0.0
        return _interp(smooth,a)
    def c_step(a):
        if a<=0: return 0.0
        if a<6.0:
            return _interp([(0.0,0.0),(2.0,2.16e-4),(4.0,1.23e-4),(5.0,0.67e-4)], min(a,5.0))
        if a<20.8:
            return _interp([(6.0,8.26e-4),(7.0,7.11e-4),(8.0,6.73e-4),(9.0,6.49e-4),(10.0,5.35e-4),(11.0,4.70e-4),(12.0,4.35e-4),(15.0,2.36e-4),(18.0,1.06e-4),(20.0,0.20e-4)], min(max(a,6.0),20.0))
        return _interp([(21.0,5.14e-4),(22.0,4.57e-4),(25.0,3.92e-4),(30.0,1.66e-4),(35.0,0.36e-4),(60.0,1.19e-4)], a)
    def bstar(a):
        if a<8: return 1
        if a<20: return 2
        return 1
    DELTA=5.5; W=7.5
    D=sum(1.0-seg(a) for a in amount.values() if a)/float(stations)
    factor=1.0/(1.0-D) if D<0.999999 else 1.0
    from collections import Counter
    kivs=experiment.get("kivs",[]) or []
    grp=Counter((int(k["station"]),int(k["direction"])) for k in kivs)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    events=[]
    for idx,kiv in enumerate(kivs):
        x=int(kiv["station"]); d=int(kiv["direction"]); t=0.0; m=grp[(x,d)]
        hist=[]; bare_run=0; had_A=False; bc_hops_left=0; prev_a=None
        reset_block=True; block_start=0.0
        while 0<=x<stations:
            if (d==1 and x>=stations-1) or (d==-1 and x<=0): break
            a=amount.get(x,0.0)
            gap_bare=bare_run
            new_block = (prev_a is None) or (a!=prev_a) or (a>0 and gap_bare>0)
            if a>0 and new_block:
                block_start=t
                if (not had_A) or (gap_bare>0 and had_A and gap_bare>=bstar(a)):
                    reset_block=True
                else:
                    reset_block=False
                bare_run=0
            src_A=0.0; src_found=False; target=t-DELTA
            for ct,sa in hist:
                if abs(ct-target)<1.2: src_A=sa; src_found=True
            if a>0:
                had_A=True
                if reset_block:
                    if src_found and src_A>0:
                        shift=m*c_smooth(a)
                        if bc_hops_left>0: shift+=m*1.8e-4
                        if (t-block_start)>DELTA: reset_block=False
                    else: shift=0.0
                else:
                    if prev_a is not None and prev_a>0 and gap_bare==0:
                        _nom=seg(a)*factor; _end=t+_nom; _w0=_end-W
                        _segs=[]; _prev=0.0
                        for _ct,_sa in hist:
                            _segs.append((_prev,_ct,_sa)); _prev=_ct
                        _segs.append((_prev,_end,a))
                        _num=0.0; _den=0.0
                        for _s,_e,_sa in _segs:
                            _lo=max(_s,_w0); _hi=min(_e,_end)
                            if _hi>_lo: _num+=_sa*(_hi-_lo); _den+=(_hi-_lo)
                        _aeff=_num/_den if _den>0 else a
                        if _w0>=0:
                            shift=m*c_smooth(a)
                        else:
                            shift=m*c_step(_aeff)
                    else:
                        shift=m*c_smooth(a)
                if bc_hops_left>0: bc_hops_left-=1
            else:
                bare_run+=1
                if had_A and bc_hops_left==0 and bare_run==1: bc_hops_left=5
                shift=m*1.8e-4 if (src_found and src_A>0) else 0.0
                if bc_hops_left>0: bc_hops_left-=1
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
        rows=[]
        for tm in gauges["times"]:
            for st in gauges["stations"]: rows.append([float(tm),int(st),float(amount.get(int(st),0.0))])
        out["gauge"]=rows
    return out
