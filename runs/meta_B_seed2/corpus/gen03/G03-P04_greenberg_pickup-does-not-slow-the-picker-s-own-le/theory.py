import heapq, random
def _F(s):
    s=float(s)
    return 1.0 if s<=0 else (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    return 0.0 if s<=0 else 0.05*s/(s+1.0)
_D=6.034
def _simulate_one(exp, rng):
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
    gauge_stations=[int(s)%N for s in (gauges.get("stations") or [])] if gauges else []
    max_t=max([duration]+gauge_times) if gauge_times else duration
    kivs=exp.get("kivs") or []
    nk=len(kivs)
    dirs=[]; leg_origin=[]; next_station=[]; leg_start=[]; base_dist=[]; speed=[]; arrival=[]; carry_end=[-1.0]*nk
    for kiv in kivs:
        x=int(kiv["station"])%N
        d=1 if int(kiv.get("direction",1))>=0 else -1
        dirs.append(d); leg_origin.append(x); next_station.append(x); leg_start.append(0.0); base_dist.append(0.0)
        v=meanF/_F(cur.get(x,0.0)); speed.append(v); arrival.append(0.0)
    heap=[]; seq=0
    def push(t,typ,k):
        nonlocal seq; heapq.heappush(heap,(t,seq,typ,k)); seq+=1
    for k in range(nk): push(0.0,0,k)
    gate_events=[]; snapshots={}; gi=0
    while heap:
        t,_,typ,k=heapq.heappop(heap)
        while gi<len(gauge_times) and gauge_times[gi] < t-1e-12:
            snapshots[gauge_times[gi]]=dict(cur); gi+=1
        if t>max_t+1e-9: break
        if typ==1:
            dep_st=leg_origin[k]
            cur[dep_st]=cur.get(dep_st,0.0)+1.0; carry_end[k]=-1.0
            for kk in range(nk):
                if leg_origin[kk]==dep_st and arrival[kk]>t:
                    dist=base_dist[kk]+(t-leg_start[kk])*speed[kk]
                    dist=min(max(dist,0.0),1.0)
                    vnew=meanF/_F(cur[dep_st]); speed[kk]=vnew; leg_start[kk]=t; base_dist[kk]=dist
                    arrival[kk]=t+(1.0-dist)/vnew; push(arrival[kk],0,kk)
            continue
        if abs(t-arrival[k])>1e-9: continue
        x=next_station[k]; d=dirs[k]
        if t>0 and t<=duration+1e-12:
            g=(x-1)%N if d==1 else x%N
            if g in gates: gate_events.append([t,k,g,d])
        if t>=max_t: continue
        leg_origin[k]=x; next_station[k]=(x+d)%N; leg_start[k]=t; base_dist[k]=0.0
        speed[k]=meanF/_F(cur.get(x,0.0)); arrival[k]=t+1.0/speed[k]; push(arrival[k],0,k)
        if carry_end[k]<=t:
            s_here=cur.get(x,0.0)
            if s_here>0 and rng.random() < _p(s_here):
                amt=1.0 if s_here>=1.0 else s_here
                cur[x]=s_here-amt; carry_end[k]=t+_D; push(t+_D,1,k)
    while gi<len(gauge_times):
        snapshots[gauge_times[gi]]=dict(cur); gi+=1
    gauge_rows=[]
    for tm in gauge_times:
        if tm>duration: continue
        snap=snapshots.get(tm,cur)
        for st in gauge_stations: gauge_rows.append([tm,st,float(snap.get(st,0.0))])
    return gate_events, gauge_rows
def predict(experiment):
    exp=experiment or {}
    duration=float(exp.get("duration",0.0) or 0.0)
    nk=len(exp.get("kivs") or [])
    work=max(1.0,duration)*(1+nk)
    if work<=200: R=200
    elif work<=1000: R=100
    elif work<=5000: R=40
    else: R=15
    rng=random.Random(12345)
    gate_acc={}; gate_cnt={}; gauge_acc={}; gauge_cnt={}
    for r in range(R):
        ge,gr=_simulate_one(exp, rng)
        occ={}
        for t,k,g,d in ge:
            key=(k,g); idx=occ.get(key,0); occ[key]=idx+1
            kk=(k,g,idx,d); gate_acc[kk]=gate_acc.get(kk,0.0)+t; gate_cnt[kk]=gate_cnt.get(kk,0)+1
        for t,st,val in gr:
            kk=(t,st); gauge_acc[kk]=gauge_acc.get(kk,0.0)+val; gauge_cnt[kk]=gauge_cnt.get(kk,0)+1
    gate_events=[[gate_acc[kk]/gate_cnt[kk], kk[0], kk[1], kk[3]] for kk in gate_acc]
    gate_events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":gate_events}
    if gauge_acc:
        out["gauge"]=[[kk[0],kk[1],gauge_acc[kk]/gauge_cnt[kk]] for kk in sorted(gauge_acc)]
    return out
