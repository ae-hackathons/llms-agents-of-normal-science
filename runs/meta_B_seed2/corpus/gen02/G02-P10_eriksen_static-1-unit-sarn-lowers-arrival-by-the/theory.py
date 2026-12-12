import math, heapq

def _F(s):
    s=float(s)
    if s<=0: return 1.0
    return (1.0+s/33.023156)**-0.695318
def _p(s):
    s=float(s)
    if s<=0: return 0.0
    return 0.05*s/(s+1.0)
_D=6.034
_SIG=0.005
def _Phi(x):
    return 0.5*(1.0+math.erf(x/(math.sqrt(2.0))))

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
    meanF0=sumF/N if N>0 else 1.0
    if meanF0<=0: meanF0=1.0
    cur=dict(sarn)
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration",0.0) or 0.0)
    gauges=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gauges.get("times") or [])) if gauges else []
    gauge_stations=[int(s) for s in (gauges.get("stations") or [])] if gauges else []
    max_t=max([duration]+gauge_times) if gauge_times else duration
    kivs=exp.get("kivs") or []
    nk=len(kivs)
    pos=[]; dirs=[]
    for kiv in kivs:
        pos.append(int(kiv["station"])%N); dirs.append(1 if int(kiv.get("direction",1))>=0 else -1)
    carry=[0.0]*nk
    last_arr=[0.0]*nk
    last_station=list(pos)
    next_arr=[None]*nk
    events=[]
    seq=0
    def push(t,typ,k,data):
        nonlocal seq; heapq.heappush(events,(t,seq,typ,k,data)); seq+=1
    for k in range(nk): push(0.0,0,k,0.0)
    gate_events=[]
    snapshots={}
    gi=0
    ev_count=0
    while events and ev_count<5000000:
        t,_,typ,k,data = heapq.heappop(events)
        ev_count+=1
        while gi<len(gauge_times) and gauge_times[gi] < t-1e-12:
            snapshots[gauge_times[gi]]=dict(cur); gi+=1
        if t>max_t+1e-9:
            break
        if typ==0:
            x=pos[k]; d=dirs[k]
            if t>0:
                g=(x-1)%N if d==1 else x%N
                if g in gates and t<=duration+1e-12:
                    gate_events.append([t,k,g,d])
            last_arr[k]=t; last_station[k]=x
            if carry[k]<0.999:
                s_here=cur.get(x,0.0)
                amt=_p(s_here)*(1.0-carry[k])
                if amt>0:
                    if s_here-amt<0: amt=max(s_here,0.0)
                    if amt>0:
                        cur[x]=s_here-amt; carry[k]+=amt
                        push(t+_D,1,k,amt)
            if t>=max_t:
                next_arr[k]=None
                continue
            tau=_F(cur.get(x,0.0))/meanF0
            nt=t+tau
            next_arr[k]=nt
            pos[k]=(x+d)%N
            push(nt,0,k,0.0)
        elif typ==1:
            amt=data
            carry[k]-=amt
            if carry[k]<0 and carry[k]>-1e-9: carry[k]=0.0
            curr=last_station[k]
            d=dirs[k]
            prev_st=(curr-d)%N; next_st=(curr+d)%N
            frac_prev=0.0; frac_next=0.0
            if next_arr[k] is not None:
                frac_next=_Phi((t-next_arr[k])/_SIG)
            frac_prev=_Phi((last_arr[k]-t)/_SIG)
            frac_prev=min(max(frac_prev,0.0),0.95); frac_next=min(max(frac_next,0.0),0.95)
            frac_curr=1.0-frac_prev-frac_next
            if frac_curr<0:
                tot=frac_prev+frac_next
                if tot>0:
                    frac_prev/=tot; frac_next/=tot; frac_curr=0.0
            if frac_prev>0.001:
                push(t,2,k,(prev_st,amt*frac_prev))
            if frac_curr>0.001:
                push(t,2,k,(curr,amt*frac_curr))
            if frac_next>0.001 and next_arr[k] is not None:
                push(next_arr[k],2,k,(next_st,amt*frac_next))
            elif frac_next>0.001:
                push(t,2,k,(next_st,amt*frac_next))
        elif typ==2:
            st,amt=data
            cur[st]=cur.get(st,0.0)+amt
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
