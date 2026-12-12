import math, heapq

def _F(s):
    s=float(s)
    return 1.0 if s<=0 else (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    return 0.0 if s<=0 else 0.05*s/(s+1.0)
_D=6.0342
_SIG=0.0036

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
            for st in range(a,b):
                k=st%N; sarn[k]=sarn.get(k,0.0)+amt
    sarn={k:v for k,v in sarn.items() if v!=0}
    sumF=float(N-len(sarn))+sum(_F(v) for v in sarn.values())
    def set_sarn(st, delta):
        nonlocal sumF
        st%=N
        old=sarn.get(st,0.0); new=old+delta
        if new<=1e-15:
            if old==0: return 0.0
            sumF += 1.0-_F(old); sarn.pop(st,None); return -old
        sumF += _F(new)-_F(old); sarn[st]=new; return delta
    initMean=sumF/N
    def tau(st):
        return _F(sarn.get(st%N,0.0))/initMean
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration",0.0) or 0.0)
    gauges=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges.get("times") or [])) if gauges else []
    gauge_stations=[int(s) for s in (gauges.get("stations") or [])] if gauges else []
    max_t=max([duration]+gauge_times) if gauge_times else duration
    kivs=exp.get("kivs") or []
    K=len(kivs); pos=[]; direc=[]
    for kv in kivs:
        pos.append(int(kv["station"])%N); direc.append(-1 if int(kv.get("direction",1))<0 else 1)
    carry=[0.0]*K; pending=[[] for _ in range(K)]
    events=[]; heap=[]; seq=0
    def push(t,kind,kiv,data=None):
        nonlocal seq; heapq.heappush(heap,(t,seq,kind,kiv,data)); seq+=1
    for i in range(K): push(0.0,'depart',i,'init')
    snapshots={}
    for tm in gauge_times: push(tm,'snap',-1,tm)
    while heap:
        t,_,kind,kiv,data=heapq.heappop(heap)
        if t>max_t+1e-12: break
        if kind=='snap':
            snapshots[data]=dict(sarn); continue
        if kind=='deposit':
            st,amt=data; set_sarn(st,amt); carry[kiv]-=amt
            if abs(carry[kiv])<1e-12: carry[kiv]=0.0
            continue
        if kind=='arrive':
            x=pos[kiv]
            amt=_p(sarn.get(x,0.0))*(1.0-carry[kiv])
            if amt>0:
                amt=min(amt, sarn.get(x,0.0))
                if amt>0:
                    set_sarn(x,-amt); carry[kiv]+=amt; pending[kiv].append((t+_D,amt))
            push(t,'depart',kiv); continue
        if kind=='depart':
            x=pos[kiv]; d=direc[kiv]
            if data=='init':
                amt=_p(sarn.get(x,0.0))*(1.0-carry[kiv])
                if amt>0:
                    amt=min(amt, sarn.get(x,0.0))
                    if amt>0:
                        set_sarn(x,-amt); carry[kiv]+=amt; pending[kiv].append((t+_D,amt))
            tt=tau(x); tarr=t+tt
            g = x if d==1 else (x-1)%N
            if g in gates and tarr<=duration: events.append([tarr,kiv,g,d])
            still=[]
            for (td,amt) in pending[kiv]:
                if t-1e-12 <= td < tarr:
                    delta=tarr-td; nxt=(x+d)%N
                    frac_next=0.0
                    if delta < 0.02:
                        z=delta/(_SIG*math.sqrt(2.0)); frac_next=0.5*(1.0-math.erf(z)); frac_next=min(max(frac_next,0.0),1.0)
                    if frac_next>0.001:
                        push(td,'deposit',kiv,(x,amt*(1.0-frac_next))); push(td,'deposit',kiv,(nxt,amt*frac_next))
                    else:
                        push(td,'deposit',kiv,(x,amt))
                else: still.append((td,amt))
            pending[kiv]=still
            if tarr<=max_t:
                pos[kiv]=(x+d)%N; push(tarr,'arrive',kiv)
            continue
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    if gauge_times and gauge_stations:
        rows=[]
        for tm in gauge_times:
            if tm>duration: continue
            snap=snapshots.get(tm, sarn)
            for st in gauge_stations: rows.append([tm,st,float(snap.get(st%N,0.0))])
        out["gauge"]=rows
    return out
