import heapq

def _F(s):
    s=float(s)
    return 1.0 if s<=0 else (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    return 0.0 if s<=0 else 0.05*s/(s+1.0)
_D=6.034

def predict(experiment):
    exp=experiment or {}
    N=int(exp.get("stations") or 1000000)
    if N<=0: N=1000000
    sarn={}
    for dep in exp.get("sarn") or []:
        amt=float(dep.get("amount",0.0))
        if "station" in dep:
            st=int(dep["station"])%N; sarn[st]=sarn.get(st,0.0)+amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]),int(dep["to"])):
                k=st%N; sarn[k]=sarn.get(k,0.0)+amt
    sumF=float(N-len(sarn))+sum(_F(v) for v in sarn.values())
    meanF=sumF/N if N>0 else 1.0
    if meanF<=0: meanF=1.0
    cur=dict(sarn)
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration",0.0) or 0.0)
    gauges=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges.get("times") or [])) if gauges else []
    gauge_stations=[int(s) for s in (gauges.get("stations") or [])] if gauges else []
    max_t=max([duration]+gauge_times) if gauge_times else duration
    kivs=exp.get("kivs") or []
    nk=len(kivs)
    dirs=[]; leg_origin=[]; next_station=[]; leg_start=[]; base_dist=[]; speed=[]; arrival=[]; version=[]; sref=[]; cum=[]
    carry=[0.0]*nk
    for kiv in kivs:
        x=int(kiv["station"])%N
        dirs.append(1 if int(kiv.get("direction",1))>=0 else -1)
        leg_origin.append(x); next_station.append(x)
        leg_start.append(0.0); base_dist.append(0.0); speed.append(meanF/_F(cur.get(x,0.0))); arrival.append(None); version.append(0)
        sref.append(cur.get(x,0.0)); cum.append(0.0)
    events=[]; seq=0
    def push(t,typ,k,data):
        nonlocal seq; heapq.heappush(events,(t,seq,typ,k,data)); seq+=1
    for k in range(nk): push(0.0,0,k,0)
    gate_events=[]; snapshots={}; gi=0; ev_count=0
    while events and ev_count<5000000:
        t,_,typ,k,data=heapq.heappop(events); ev_count+=1
        while gi<len(gauge_times) and gauge_times[gi] < t-1e-12:
            snapshots[gauge_times[gi]]=dict(cur); gi+=1
        if t>max_t+1e-9: break
        if typ==0:
            if data!=version[k]: continue
            x=next_station[k]; d=dirs[k]
            if t>0:
                g=(x-1)%N if d==1 else x%N
                if g in gates and t<=duration+1e-12: gate_events.append([t,k,g,d])
            s_pre=cur.get(x,0.0)
            if carry[k]<0.999:
                amt=_p(s_pre)*(1.0-carry[k])
                if amt>0:
                    if s_pre-amt<0: amt=max(s_pre,0.0)
                    if amt>0:
                        cur[x]=s_pre-amt; carry[k]+=amt; push(t+_D,1,k,amt)
            if t>=max_t:
                arrival[k]=None; continue
            leg_origin[k]=x; next_station[k]=(x+d)%N
            leg_start[k]=t; base_dist[k]=0.0; sref[k]=s_pre; cum[k]=0.0
            speed[k]=meanF/_F(s_pre)
            arrival[k]=t+1.0/speed[k]; version[k]+=1; push(arrival[k],0,k,version[k])
        elif typ==1:
            amt=data; carry[k]-=amt
            if carry[k]<0 and carry[k]>-1e-9: carry[k]=0.0
            dep_st=leg_origin[k]
            cur[dep_st]=cur.get(dep_st,0.0)+amt
            for kk in range(nk):
                if leg_origin[kk]==dep_st and arrival[kk] is not None:
                    dist_done=base_dist[kk]+(t-leg_start[kk])*speed[kk]
                    dist_done=min(max(dist_done,0.0),1.0)
                    cum[kk]+=amt
                    v_new=meanF/_F(sref[kk]+cum[kk])
                    speed[kk]=v_new; leg_start[kk]=t; base_dist[kk]=dist_done
                    arrival[kk]=t+(1.0-dist_done)/v_new if v_new>0 else None
                    version[kk]+=1
                    if arrival[kk] is not None: push(arrival[kk],0,kk,version[kk])
    while gi<len(gauge_times):
        snapshots[gauge_times[gi]]=dict(cur); gi+=1
    gate_events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":gate_events}
    if gauge_times and gauge_stations:
        rows=[]
        for tm in gauge_times:
            if tm>duration: continue
            snap=snapshots.get(tm,cur)
            for st in gauge_stations: rows.append([tm,st,float(snap.get(st%N,0.0))])
        out["gauge"]=rows
    return out
