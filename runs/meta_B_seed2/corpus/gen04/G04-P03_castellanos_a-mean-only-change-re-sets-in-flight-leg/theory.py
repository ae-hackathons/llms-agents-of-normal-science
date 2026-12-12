import heapq, random
def _F(s):
    s=float(s)
    return 1.0 if s<=0 else (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    return 0.0 if s<=0 else 0.05*s/(s+1.0)
_D=5.499
def _simulate_one(exp, rng):
    N=int(exp.get("stations") or 60)
    if N<=0: N=60
    cur={}
    for dep in exp.get("sarn") or []:
        amt=float(dep.get("amount",0.0))
        if "station" in dep:
            st=int(dep["station"])%N; cur[st]=cur.get(st,0.0)+amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]),int(dep["to"])):
                k=st%N; cur[k]=cur.get(k,0.0)+amt
    def mean_from(profile):
        return (float(N-len(profile))+sum(_F(v) for v in profile.values()))/N
    meanF=mean_from(cur)
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration",0.0) or 0.0)
    gauges=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges.get("times") or [])) if gauges else []
    gauge_stations=[int(s)%N for s in (gauges.get("stations") or [])] if gauges else []
    max_t=max([duration]+gauge_times) if gauge_times else duration
    kivs=exp.get("kivs") or []; nk=len(kivs)
    dirs=[]; origin=[]; nxt=[]; leg_start=[]; base=[]; speed=[]; arrival=[]; version=[]; carry=[-1.0]*nk; pending=[0.0]*nk; pend_org=[-1]*nk
    for kiv in kivs:
        x=int(kiv["station"])%N; d=1 if int(kiv.get("direction",1))>=0 else -1
        dirs.append(d); origin.append(x); nxt.append(x); leg_start.append(0.0); base.append(0.0)
        speed.append(meanF/_F(cur.get(x,0.0))); arrival.append(0.0); version.append(0)
    heap=[]; seq=0
    def push(t,typ,k,data):
        nonlocal seq; heapq.heappush(heap,(t,seq,typ,k,data)); seq+=1
    for k in range(nk): push(0.0,0,k,0)
    gate_events=[]; snapshots={}; gi=0
    def apply_change(t, st, delta):
        nonlocal meanF
        cur[st]=cur.get(st,0.0)+delta
        meanF=mean_from(cur)
        for kk in range(nk):
            if arrival[kk] is not None and arrival[kk]>t+1e-12:
                dist=min(max(base[kk]+(t-leg_start[kk])*speed[kk],0.0),1.0)
                vnew=meanF/_F(cur.get(origin[kk],0.0)); speed[kk]=vnew; leg_start[kk]=t; base[kk]=dist
                arrival[kk]=t+(1.0-dist)/vnew; version[kk]+=1; push(arrival[kk],0,kk,version[kk])
    while heap:
        t,_,typ,k,data=heapq.heappop(heap)
        while gi<len(gauge_times) and gauge_times[gi] < t-1e-12:
            snapshots[gauge_times[gi]]=dict(cur); gi+=1
        if t>max_t+1e-9: break
        if typ==1:
            apply_change(t, origin[k], +data); carry[k]=-1.0; continue
        if data!=version[k] or abs(t-arrival[k])>1e-9: continue
        x=nxt[k]; d=dirs[k]
        if t>0 and t<=duration+1e-12:
            g=(x-1)%N if d==1 else x%N
            if g in gates: gate_events.append([t,k,g,d])
        if pending[k]>0:
            amt=pending[k]; org=pend_org[k]; pending[k]=0.0; pend_org[k]=-1
            actual=min(amt, cur.get(org,0.0))
            if actual>0:
                apply_change(t, org, -actual); push(t+_D,1,k,actual)
            else:
                carry[k]=-1.0
        if t>=max_t:
            arrival[k]=None; continue
        s_here=cur.get(x,0.0)
        if carry[k]<=t and s_here>0 and rng.random() < _p(s_here):
            amt=1.0 if s_here>=1.0 else s_here; pending[k]=amt; pend_org[k]=x; carry[k]=t+1000000.0
        origin[k]=x; nxt[k]=(x+d)%N; leg_start[k]=t; base[k]=0.0
        speed[k]=meanF/_F(cur.get(x,0.0)); arrival[k]=t+1.0/speed[k]; version[k]+=1; push(arrival[k],0,k,version[k])
    while gi<len(gauge_times):
        snapshots[gauge_times[gi]]=dict(cur); gi+=1
    gauge_rows=[]
    for tm in gauge_times:
        if tm>duration: continue
        snap=snapshots.get(tm,cur)
        for st in gauge_stations: gauge_rows.append([tm,st,float(snap.get(st,0.0))])
    return gate_events, gauge_rows
def predict(experiment):
    exp=experiment or {}; duration=float(exp.get("duration",0.0) or 0.0); nk=len(exp.get("kivs") or [])
    work=max(1.0,duration)*(1+nk)
    R=200 if work<=200 else 100 if work<=1000 else 40 if work<=5000 else 15
    rng=random.Random(12345); gate_acc={}; gate_cnt={}; gauge_acc={}; gauge_cnt={}
    for r in range(R):
        ge,gr=_simulate_one(exp,rng); occ={}
        for t,k,g,d in ge:
            idx=occ.get((k,g),0); occ[(k,g)]=idx+1; kk=(k,g,idx,d); gate_acc[kk]=gate_acc.get(kk,0.0)+t; gate_cnt[kk]=gate_cnt.get(kk,0)+1
        for t,st,val in gr:
            kk=(t,st); gauge_acc[kk]=gauge_acc.get(kk,0.0)+val; gauge_cnt[kk]=gauge_cnt.get(kk,0)+1
    gate_events=[[gate_acc[kk]/gate_cnt[kk],kk[0],kk[1],kk[3]] for kk in gate_acc]; gate_events.sort(key=lambda e:(e[0],e[1],e[2])); out={"gate_events":gate_events}
    if gauge_acc: out["gauge"]=[[kk[0],kk[1],gauge_acc[kk]/gauge_cnt[kk]] for kk in sorted(gauge_acc)]
    return out
