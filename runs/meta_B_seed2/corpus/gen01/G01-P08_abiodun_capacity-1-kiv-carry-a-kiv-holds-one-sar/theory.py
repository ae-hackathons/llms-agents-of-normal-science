import math, heapq
def _F(s):
    s=float(s)
    base=1.0+0.03*s
    if base<0.05: base=0.05
    return base**-0.7
def _p(s):
    s=float(s)
    if s<=0: return 0.0
    return 0.052*(1.0-math.exp(-s/2.5))
_D=6.45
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
            a=int(dep["from"]); b=int(dep["to"])
            if b>=a:
                for st in range(a,b):
                    k=st%N; sarn[k]=sarn.get(k,0.0)+amt
            else:
                for st in range(a,b,-1):
                    k=st%N; sarn[k]=sarn.get(k,0.0)+amt
    sumF=float(N-len(sarn))+sum(_F(v) for v in sarn.values())
    def tau_of(st):
        m=sumF/N if N>0 else 1.0
        if m<=0: m=1.0
        return _F(sarn.get(st%N,0.0))/m
    def set_sarn(st,new):
        nonlocal sumF
        old=sarn.get(st,0.0)
        sumF+=_F(new)-_F(old)
        if new==0.0: sarn.pop(st,None)
        else: sarn[st]=new
    duration=float(exp.get("duration",0.0) or 0.0)
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    gauges=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges.get("times") or [])) if gauges else []
    gauge_stations=[int(s) for s in (gauges.get("stations") or [])] if gauges else []
    max_t=max([duration]+gauge_times) if gauge_times else duration
    kivs=[]; events=[]
    for idx,k in enumerate(exp.get("kivs") or []):
        x=int(k["station"])%N; d=1 if int(k.get("direction",1))>=0 else -1
        kivs.append({"x":x,"d":d,"c":0.0})
        heapq.heappush(events,(0.0,1,idx))
    for gt in gauge_times: heapq.heappush(events,(gt,2,-1))
    gate_events=[]; snapshots={}; deposit_data={}; dep_counter=0
    while events:
        t,kind,idx=heapq.heappop(events)
        if kind==2:
            snapshots[t]=dict(sarn); continue
        if kind==0:
            amt,st,kidx=deposit_data.pop(idx)
            set_sarn(st, sarn.get(st,0.0)+amt)
            kivs[kidx]["c"]=max(0.0, kivs[kidx]["c"]-amt)
            continue
        if t>max_t: continue
        kv=kivs[idx]; x=kv["x"]; d=kv["d"]
        s_x=sarn.get(x,0.0)
        amt=_p(s_x)*(1.0-kv["c"]) if s_x>0 else 0.0
        if amt>0:
            if amt>1.0-kv["c"]: amt=1.0-kv["c"]
            set_sarn(x, s_x-amt); kv["c"]+=amt
            target=x; tt=t; xx=x
            while tt<=t+_D:
                tau=tau_of(xx); tt+=tau; xx=(xx+d)%N
                if tt<=t+_D: target=xx
            deposit_data[dep_counter]=(amt,target,idx)
            heapq.heappush(events,(t+_D,0,dep_counter)); dep_counter+=1
        tau=tau_of(x); t2=t+tau
        if t2<=duration:
            g=x if d==1 else (x-1)%N
            if g in gates: gate_events.append([t2,idx,g,d])
        kv["x"]=(x+d)%N
        if t2<=max_t: heapq.heappush(events,(t2,1,idx))
    gate_events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":gate_events}
    if gauge_times and gauge_stations:
        rows=[]
        for gt in gauge_times:
            if gt>duration: continue
            snap=snapshots.get(gt,sarn)
            for st in gauge_stations: rows.append([gt,st,float(snap.get(st%N,0.0))])
        out["gauge"]=rows
    return out
