import heapq, math
C=33.07; P=0.697; K=5.50
_a=[(C+k)**(-P) for k in range(2000)]
_q=[0.05*k/(k+1.0) if k>0 else 0.0 for k in range(2000)]
def _aval(k):
    if k < len(_a): return _a[k]
    while len(_a)<=k: _a.append((C+len(_a))**(-P))
    return _a[k]
def _qval(k):
    if k < len(_q): return _q[k]
    while len(_q)<=k:
        kk=len(_q); _q.append(0.05*kk/(kk+1.0) if kk>0 else 0.0)
    return _q[k]
def _predict_one(experiment):
    N=int(experiment.get("stations") or 0)
    if N<=0:
        N={"circuit":200,"cluster":12,"span":1000000,"highsarn":200}.get(experiment.get("instrument"),200)
    st={}; sums={}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            sx=int(dep["station"])%N; sums[sx]=sums.get(sx,0.0)+float(dep.get("amount",0.0))
        elif "from" in dep and "to" in dep:
            amt=float(dep.get("amount",0.0))
            for i in range(int(dep["from"]),int(dep["to"])):
                sx=i%N; sums[sx]=sums.get(sx,0.0)+amt
    for sx,x in sums.items():
        if x<=0: continue
        n=int(math.floor(x)); f=x-n
        st[sx]=[n,[1.0],float(n)] if f<=1e-12 else [n,[1.0-f,f],float(x)]
    a0=_aval(0); ea={}; total_ea=a0*N
    for sx,state in st.items():
        kmin,pr,mean=state
        e=sum(p*_aval(kmin+i) for i,p in enumerate(pr)); ea[sx]=e; total_ea+=e-a0
    def transit(sx): return ea.get(sx,a0)/(total_ea/N)
    def recompute_ea(sx):
        nonlocal total_ea
        old=ea.get(sx,a0); state=st.get(sx)
        e=a0 if state is None else sum(p*_aval(state[0]+i) for i,p in enumerate(state[1]))
        ea[sx]=e; total_ea+=e-old; return e
    duration=float(experiment.get("duration") or 0.0)
    gates=set(int(g) for g in (experiment.get("gates") or []))
    gauges=experiment.get("gauges") or {}
    g_st=[int(x)%N for x in (gauges.get("stations") or [])]
    g_tm=sorted(float(x) for x in (gauges.get("times") or []))
    gauge_out=[]; gi=0
    def mean_of(sx):
        state=st.get(sx); return state[2] if state is not None else 0.0
    def record_upto(tlim):
        nonlocal gi
        while gi<len(g_tm) and g_tm[gi]<=tlim:
            tm=g_tm[gi]
            for sx in g_st: gauge_out.append([tm,sx,float(mean_of(sx))])
            gi+=1
    heap=[]; seq=0; state_k=[]
    for kiv,rel in enumerate(experiment.get("kivs") or []):
        cur=int(rel["station"])%N; direction=1 if int(rel.get("direction",1))>=0 else -1
        state_k.append([cur,direction,0.0])
        heapq.heappush(heap,(transit(cur),seq,1,kiv,0.0)); seq+=1
    record_upto(0.0); events=[]; steps=0
    while heap:
        t,_,kind,kiv,payload=heapq.heappop(heap)
        if t>duration+1e-9: break
        record_upto(t)
        cur,direction,pending=state_k[kiv]
        if kind==0:
            pd=payload
            if pd>0:
                sstate=st.get(cur)
                if sstate is None:
                    st[cur]=[0,[1.0-pd,pd],pd]; recompute_ea(cur)
                else:
                    kmin,pr,mean=sstate; new=[0.0]*(len(pr)+1); omp=1.0-pd
                    for i,p in enumerate(pr):
                        new[i]+=omp*p; new[i+1]+=pd*p
                    tot=sum(new)
                    if tot>0: new=[p/tot for p in new]
                    sstate[1]=new; sstate[2]=mean+pd; recompute_ea(cur)
                pending-=pd
                if -1e-12<pending<0: pending=0.0
                state_k[kiv]=[cur,direction,pending]
            continue
        gate=cur if direction==1 else (cur-1)%N
        if gate in gates: events.append([t,kiv,gate,direction])
        sstate=st.get(cur)
        if sstate is not None:
            u=1.0-pending
            if u>0:
                kmin,pr,mean=sstate; Eq=0.0
                for i,p in enumerate(pr):
                    if p and kmin+i>0: Eq+=p*_qval(kmin+i)
                if Eq>0:
                    new=[0.0]*len(pr)
                    for i,p in enumerate(pr):
                        if not p: continue
                        k=kmin+i; val=p-u*p*_qval(k)
                        if i+1<len(pr): val+=u*pr[i+1]*_qval(k+1)
                        new[i]=val
                    down=u*pr[0]*_qval(kmin)
                    if down>0: new=[down]+new; kmin-=1
                    tot=sum(new)
                    if tot>0: new=[p/tot for p in new]
                    while len(new)>1 and new[0]<=1e-15: new.pop(0); kmin+=1
                    while len(new)>1 and new[-1]<=1e-15: new.pop()
                    sstate[0]=kmin; sstate[1]=new; sstate[2]=mean-u*Eq; recompute_ea(cur)
                    new_mass=u*Eq
                    if new_mass>0:
                        pending+=new_mass; heapq.heappush(heap,(t+K,seq,0,kiv,float(new_mass))); seq+=1
        cur=(cur+direction)%N; state_k[kiv]=[cur,direction,pending]
        heapq.heappush(heap,(t+transit(cur),seq,1,kiv,0.0)); seq+=1; steps+=1
        if steps>3000000: break
    record_upto(max(duration,g_tm[-1] if g_tm else 0.0)+1.0)
    events.sort(key=lambda e:e[0]); out={"gate_events":events}
    if g_st and g_tm:
        gauge_out.sort(key=lambda r:(r[0],r[1])); out["gauge"]=gauge_out
    return out
import random as _random
def predict(experiment):
    N=int(experiment.get("stations") or 0)
    if N<=0:
        N={"circuit":200,"cluster":12,"span":1000000,"highsarn":200}.get(experiment.get("instrument"),200)
    sums={}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            sx=int(dep["station"])%N; sums[sx]=sums.get(sx,0.0)+float(dep.get("amount",0.0))
        elif "from" in dep and "to" in dep:
            amt=float(dep.get("amount",0.0))
            for i in range(int(dep["from"]),int(dep["to"])):
                sx=i%N; sums[sx]=sums.get(sx,0.0)+amt
    frac=[x for x in sums.values() if abs(x-round(x))>1e-9]
    base=_predict_one(experiment)
    if not frac:
        return base
    NS=64
    rng=_random.Random(12345)
    agg={}
    for _ in range(NS):
        sarn=[]
        for sx,x in sums.items():
            if x<=0: continue
            n=int(x//1); f=x-n
            v=n+(1 if (f>1e-12 and rng.random()<f) else 0)
            if v>0: sarn.append({"station":sx,"amount":float(v)})
        exp2=dict(experiment); exp2["sarn"]=sarn
        out=_predict_one(exp2)
        for row in out.get("gauge",[]):
            key=(float(row[0]),int(row[1])); agg[key]=agg.get(key,0.0)+float(row[2])/NS
    if agg:
        base=dict(base); base["gauge"]=[[t,s,v] for (t,s),v in sorted(agg.items())]
    return base
