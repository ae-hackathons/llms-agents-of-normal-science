import math
def _F(s):
    s=float(s)
    if s<=0: return 1.0
    return (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    if s<=0: return 0.0
    return 0.05*s/(s+1.0)
_BASE=6.021
_SCALE=0.020
def _S(d):
    if d<=_BASE: return 1.0
    return math.exp(-(d-_BASE)/_SCALE)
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
    max_t=max([duration]+gauge_times) if gauge_times else duration
    events=[]; trajectories=[]
    for idx,kiv in enumerate(exp.get("kivs") or []):
        x=int(kiv["station"])%N; d=1 if int(kiv.get("direction",1))>=0 else -1; t=0.0; traj=[(0.0,x)]
        for _ in range(2000000):
            t+=tau(x)
            if t>max_t: break
            g=x if d==1 else (x-1)%N
            if g in gates and t<=duration: events.append([t,idx,g,d])
            x=(x+d)%N
            traj.append((t,x))
        trajectories.append(traj)
    gauge_rows=[]
    if gauge_times and gauge_stations:
        cur=dict(sarn)
        all_events=[]
        for ki,traj in enumerate(trajectories):
            for i,(t,x) in enumerate(traj):
                all_events.append((t,ki,i,x))
        all_events.sort(key=lambda e:(e[0],e[1]))
        carry=[0.0]*len(trajectories)
        pending=[]
        snapshots={}
        gi=0
        def credit_upto(tt):
            nonlocal pending
            still=[]
            for (td,amt,ki,ds) in pending:
                if td<=tt+1e-12:
                    cur[ds]=cur.get(ds,0.0)+amt
                    carry[ki]-=amt
                    if carry[ki]<0 and carry[ki]>-1e-9: carry[ki]=0.0
                else: still.append((td,amt,ki,ds))
            pending=still
        for (t,ki,i,x) in all_events:
            while gi<len(gauge_times) and gauge_times[gi]<t:
                credit_upto(gauge_times[gi]); snapshots[gauge_times[gi]]=dict(cur); gi+=1
            credit_upto(t)
            amt=_p(cur.get(x,0.0))*(1.0-carry[ki])
            if amt>0:
                if cur.get(x,0.0)-amt<0: amt=max(cur.get(x,0.0),0.0)
                cur[x]=cur.get(x,0.0)-amt; carry[ki]+=amt
                traj=trajectories[ki]
                for j in range(i, min(len(traj)-1, i+30)):
                    d_j=traj[j][0]-t
                    d_next=traj[j+1][0]-t
                    if d_j> _BASE+10*_SCALE and d_next>_BASE+10*_SCALE:
                        break
                    prob=_S(d_j)-_S(d_next)
                    if prob>1e-12:
                        td=t+0.5*(d_j+d_next)
                        pending.append((td, amt*prob, ki, traj[j][1]))
        while gi<len(gauge_times):
            credit_upto(gauge_times[gi]); snapshots[gauge_times[gi]]=dict(cur); gi+=1
        for tm in gauge_times:
            if tm>duration: continue
            snap=snapshots.get(tm,cur)
            for st in gauge_stations: gauge_rows.append([tm,st,float(snap.get(st%N,0.0))])
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    if gauge_rows: out["gauge"]=gauge_rows
    return out
