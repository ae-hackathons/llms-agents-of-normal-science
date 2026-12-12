import math
def _F(s):
    s=float(s)
    if s<=0: return 1.0
    return (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    if s<=0: return 0.0
    return 0.060*(1.0-math.exp(-s/4.0))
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
    orig=dict(sarn)
    sumF=float(N-len(orig))+sum(_F(v) for v in orig.values())
    meanF=sumF/N if N>0 else 1.0
    if meanF<=0: meanF=1.0
    def tau(st): return _F(orig.get(st%N,0.0))/meanF
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration",0.0) or 0.0)
    gauges=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges.get("times") or [])) if gauges else []
    gauge_stations=[int(s) for s in (gauges.get("stations") or [])] if gauges else []
    events=[]; trajectories=[]
    max_t=max([duration]+gauge_times) if gauge_times else duration
    for idx,kiv in enumerate(exp.get("kivs") or []):
        x=int(kiv["station"])%N; d=1 if int(kiv.get("direction",1))>=0 else -1; t=0.0; traj=[]
        for _ in range(2000000):
            t+=tau(x)
            if t>max_t: break
            traj.append((t,x))
            g=x if d==1 else (x-1)%N
            if g in gates and t<=duration: events.append([t,idx,g,d])
            x=(x+d)%N
        trajectories.append(traj)
    gauge_rows=[]
    if gauge_times and gauge_stations:
        cur=dict(sarn); all_events=[]
        for traj in trajectories:
            for i,(t,x) in enumerate(traj):
                if t>max_t: break
                all_events.append((t,x,i,traj))
        all_events.sort(key=lambda e:e[0])
        snapshots={}; gi=0; pending=[]
        for (t,x,i,traj) in all_events:
            still=[]
            for (dt,ds,amt) in pending:
                if dt<=t: cur[ds]=cur.get(ds,0.0)+amt
                else: still.append((dt,ds,amt))
            pending=still
            amt=_p(cur.get(x,0.0))
            if amt>0:
                cur[x]=cur.get(x,0.0)-amt
                target=None
                for j in range(i,len(traj)):
                    if traj[j][0]-tau(traj[j][1])>=t+5.0:
                        target=traj[j][1]; break
                if target is not None: pending.append((t+5.0,target,amt))
            while gi<len(gauge_times) and gauge_times[gi]<t:
                snapshots[gauge_times[gi]]=dict(cur); gi+=1
        while gi<len(gauge_times):
            gt=gauge_times[gi]
            still=[]
            for (dt,ds,amt) in pending:
                if dt<=gt: cur[ds]=cur.get(ds,0.0)+amt
                else: still.append((dt,ds,amt))
            pending=still; snapshots[gt]=dict(cur); gi+=1
        for tm in gauge_times:
            if tm>duration: continue
            snap=snapshots.get(tm,cur)
            for st in gauge_stations: gauge_rows.append([tm,st,float(snap.get(st%N,0.0))])
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    if gauge_rows: out["gauge"]=gauge_rows
    return out
