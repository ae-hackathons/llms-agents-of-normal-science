import heapq, math
def _Phi(x):
    return 0.5*(1.0+math.erf(x/math.sqrt(2.0)))
def predict(experiment):
    sarn0={}
    for dep in experiment.get("sarn",[]) or []:
        amt=float(dep.get("amount",0.0))
        if "station" in dep:
            st=int(dep["station"]); sarn0[st]=sarn0.get(st,0.0)+amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]),int(dep["to"])):
                sarn0[st]=sarn0.get(st,0.0)+amt
    dist={}
    def get_dist(cell):
        if cell not in dist:
            x=sarn0.get(cell,0.0)
            if x<=0: dist[cell]={0:1.0}
            else:
                fl=int(math.floor(x+1e-12)); f=x-fl
                dist[cell]={fl:1.0} if f<1e-12 else {fl:1.0-f, fl+1:f}
        return dist[cell]
    for st in sarn0: get_dist(st)
    n=experiment.get("stations")
    try: n=int(n) if n is not None else None
    except Exception: n=None
    duration=experiment.get("duration")
    gates_wanted=set(int(g) for g in (experiment.get("gates",[]) or []))
    gauges=experiment.get("gauges") or {}
    gauge_times=[float(t) for t in (gauges.get("times",[]) or [])] if isinstance(gauges,dict) else []
    max_time=0.0
    if duration is not None: max_time=max(max_time,float(duration))
    if gauge_times: max_time=max(max_time,max(gauge_times))
    if n is None and max_time==0.0: max_time=10000.0
    def tau_int(s): return (1.0+0.03*s)**-0.7 if s>0 else 1.0
    def p_int(s): return 0.0506*s/(s+0.91) if s>0 else 0.0
    def etau_vtau(cell):
        d=get_dist(cell); et=sum(pr*tau_int(s) for s,pr in d.items())
        x0=sarn0.get(cell,0.0); fl=int(math.floor(x0+1e-12)); f0=x0-fl
        vt=(f0*(1.0-f0)*(tau_int(fl)-tau_int(fl+1))**2) if f0>1e-12 else 0.0
        return et, vt
    def expected_s(cell): return sum(s*pr for s,pr in get_dist(cell).items())
    def tau_dist_initial(cell):
        x0=sarn0.get(cell,0.0)
        if x0<=1e-15: return {1.0:1.0}
        fl=int(math.floor(x0+1e-12)); f0=x0-fl
        if f0<1e-12: return {(1.0+0.03*fl)**-0.7:1.0}
        return {(1.0+0.03*fl)**-0.7:1.0-f0, (1.0+0.03*(fl+1))**-0.7:f0}
    events=[]; seq=0
    def push(t,typ,kiv,cell,extra=None,version=0):
        nonlocal seq; heapq.heappush(events,(float(t),typ,seq,int(kiv),int(cell),extra,int(version))); seq+=1
    kivs=[]
    for rel in experiment.get("kivs",[]) or []:
        kivs.append({"dir":int(rel["direction"]),"cell":int(rel["station"]),"active":True,"pending":[],"remaining":1.0,"speed":1.0,"last":0.0,"version":0,"in_cell":False,"cum_mean":0.0,"cum_var":0.0,"cur_etau":1.0,"cur_vtau":0.0,"prev_etau":1.0,"prev_vtau":0.0,"cum_reset":False,"has_prev":False,"hist":[],"entry_t":0.0,"exit_t":0.0})
        push(0.0,1,len(kivs)-1,int(rel["station"]))
    gate_events=[]; contrib=[]; steps=0
    while events and steps<500000:
        steps+=1; t,typ,_,k,cell,extra,version=heapq.heappop(events)
        if n is None and t>max_time+1e-9: continue
        st=kivs[k]
        if typ==1:
            if not st["active"]: continue
            if st["dir"]==1 and n is not None and cell>=n: st["active"]=False; continue
            if st["dir"]==-1 and cell<0: st["active"]=False; continue
            st["cell"]=cell; st["in_cell"]=True; st["remaining"]=1.0; st["entry_t"]=t
            et,vt=etau_vtau(cell); st["cur_etau"]=et; st["cur_vtau"]=vt; st["speed"]=1.0/et if et>0 else 1.0; st["last"]=t; st["version"]+=1
            st["hist"].append((t,cell,tau_dist_initial(cell)))
            if len(st["hist"])>30: st["hist"]=st["hist"][-30:]
            st["exit_t"]=t+et; push(t+et,0,k,cell,None,st["version"])
        elif typ==0:
            if not st["active"] or not st["in_cell"] or version!=st["version"]: continue
            gate=cell if st["dir"]==1 else cell-1
            if gate in gates_wanted and gate>=0 and (duration is None or t<=float(duration)+1e-9): gate_events.append([t,k,gate,st["dir"]])
            st["in_cell"]=False; d=get_dist(cell)
            if expected_s(cell)>1e-15:
                free=1.0-sum(e for (dt,e) in st["pending"] if dt>t+1e-12)
                if free>0:
                    free=min(free,1.0); ep=sum(pr*p_int(s) for s,pr in d.items()); e=free*ep
                    if e>0:
                        nd={}
                        for s,pr in d.items():
                            sh=free*p_int(s) if s>0 else 0.0; nd[s]=nd.get(s,0.0)+pr*(1.0-sh)
                            if s>0: nd[s-1]=nd.get(s-1,0.0)+pr*sh
                        dist[cell]=nd; contrib.append((t,cell,-e)); st["pending"].append((t+5.5,e)); push(t+5.5,2,k,cell,e); st["cum_reset"]=True
            nxt=cell+st["dir"]
            if st["dir"]==-1 and nxt<0: st["active"]=False
            elif st["dir"]==1 and n is not None and nxt>=n: st["active"]=False
            else: push(t,1,k,nxt)
        else:
            e=extra if extra is not None else 0.0
            if not st["active"] or not st["in_cell"]: continue
            dest_mean=st["cell"]; entry_mean=st["entry_t"]
            _win=[td for (tt,cc,td) in st["hist"] if tt>=t-5.5-1e-9 and cc!=dest_mean]
            _sum={0.0:1.0}
            for td in _win:
                _et=sum(tv*tp for tv,tp in td.items())
                _ns={}
                for sv,sp in _sum.items():
                    for tv,tp in td.items():
                        key=round(sv+(tv-_et),10); _ns[key]=_ns.get(key,0.0)+sp*tp
                _sum=_ns
                if len(_sum)>20000: break
            p_prev=sum(sp for sv,sp in _sum.items() if entry_mean+sv>t+1e-12)
            _tdc=tau_dist_initial(dest_mean); _etc=sum(tv*tp for tv,tp in _tdc.items())
            p_next=0.0
            _exit_mean=st.get("exit_t", entry_mean+st["cur_etau"])
            for sv,sp in _sum.items():
                for tv,tp in _tdc.items():
                    if _exit_mean+sv+(tv-_etc)<t-1e-12: p_next+=sp*tp
            p_curr=1.0-p_prev-p_next
            if p_curr<0:
                p_curr=0.0; tot=p_prev+p_next
                if tot>0: p_prev/=tot; p_next/=tot
            for dest,q in [(dest_mean-st["dir"],p_prev),(dest_mean,p_curr),(dest_mean+st["dir"],p_next)]:
                if q<=0: continue
                if st["dir"]==1 and n is not None and dest>=n: continue
                if st["dir"]==-1 and dest<0: continue
                em=e*q
                if em<=0: continue
                contrib.append((t,dest,em)); d=get_dist(dest); nd={}
                for s,pr in d.items(): nd[s]=nd.get(s,0.0)+pr*(1.0-em); nd[s+1]=nd.get(s+1,0.0)+pr*em
                dist[dest]=nd; et,vt=etau_vtau(dest)
                for k2,st2 in enumerate(kivs):
                    if not st2["active"] or not st2["in_cell"] or st2["cell"]!=dest: continue
                    elapsed=max(0.0,t-st2["last"]); st2["remaining"]=max(0.0,st2["remaining"]-st2["speed"]*elapsed); st2["cur_etau"]=et; st2["cur_vtau"]=vt; st2["speed"]=1.0/et if et>0 else 1.0; st2["last"]=t; st2["version"]+=1; st2["exit_t"]=t+st2["remaining"]/st2["speed"] if st2["speed"]>0 else t; push(t+st2["remaining"]/st2["speed"],0,k2,dest,None,st2["version"])
    gate_events.sort(key=lambda ev:(ev[0],ev[1],ev[2])); gauge=[]
    if isinstance(gauges,dict):
        for tt in gauges.get("times",[]) or []:
            for s in gauges.get("stations",[]) or []:
                s=int(s); tt=float(tt); val=float(sarn0.get(s,0.0))
                for ct,cs,dv in contrib:
                    if cs==s and ct<tt: val+=dv
                gauge.append([tt,s,val])
    return {"gate_events":gate_events,"gauge":gauge}
