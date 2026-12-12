import heapq, math
C=33.07; P=0.697; K=5.45
def _qmax(s):
    return 0.047*(1.0-math.exp(-s/1.5)) if s>0 else 0.0
def _r(dt):
    return (dt/(dt+0.5))**0.5 if dt<1e17 else 1.0
def predict(experiment):
    N=int(experiment.get("stations") or 0)
    if N<=0:
        N={"circuit":200,"cluster":12,"span":1000000,"highsarn":200}.get(experiment.get("instrument"),200)
    s={}
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            st=int(dep["station"])%N; s[st]=s.get(st,0.0)+float(dep.get("amount",0.0))
        elif "from" in dep and "to" in dep:
            amt=float(dep.get("amount",0.0))
            for i in range(int(dep["from"]),int(dep["to"])):
                st=i%N; s[st]=s.get(st,0.0)+amt
    a0=C**(-P)
    def aval(v): return (C+v)**(-P)
    total_a=a0*N+sum(aval(v)-a0 for v in s.values())
    def transit(st): return aval(s.get(st,0.0))/(total_a/N)
    duration=float(experiment.get("duration") or 0.0)
    gates=set(int(g) for g in (experiment.get("gates") or []))
    gauges=experiment.get("gauges") or {}
    g_st=[int(x)%N for x in (gauges.get("stations") or [])]
    g_tm=sorted(float(x) for x in (gauges.get("times") or []))
    gauge_out=[]; gi=0
    def record_upto(tlim):
        nonlocal gi
        while gi<len(g_tm) and g_tm[gi]<=tlim:
            tm=g_tm[gi]
            for st in g_st: gauge_out.append([tm,st,float(s.get(st,0.0))])
            gi+=1
    heap=[]; seq=0; state=[]
    for kiv,rel in enumerate(experiment.get("kivs") or []):
        cur=int(rel["station"])%N; direction=1 if int(rel.get("direction",1))>=0 else -1
        state.append([cur,direction,0.0,-1e18])
        heapq.heappush(heap,(transit(cur),seq,1,kiv,0.0)); seq+=1
    record_upto(0.0); events=[]; steps=0
    while heap:
        t,_,kind,kiv,payload=heapq.heappop(heap)
        if t>duration+1e-9: break
        record_upto(t)
        cur,direction,carry,last_big=state[kiv]
        if kind==0:
            amt=payload
            if amt>0:
                old=s.get(cur,0.0); s[cur]=old+amt; total_a+=aval(s[cur])-aval(old)
                carry=max(0.0,carry-amt); state[kiv]=[cur,direction,carry,last_big]
            continue
        gate=cur if direction==1 else (cur-1)%N
        if gate in gates: events.append([t,kiv,gate,direction])
        sv=s.get(cur,0.0); qm=_qmax(sv)
        if qm>0 and carry<1.0:
            dt=t-last_big; r=_r(dt) if dt<1e17 else 1.0
            delta=(1.0-carry)*qm*r
            if delta>0:
                s[cur]=sv-delta; total_a+=aval(s[cur])-aval(sv); carry+=delta
                heapq.heappush(heap,(t+K,seq,0,kiv,float(delta))); seq+=1
        if sv>=1.0: last_big=t
        cur=(cur+direction)%N; state[kiv]=[cur,direction,carry,last_big]
        heapq.heappush(heap,(t+transit(cur),seq,1,kiv,0.0)); seq+=1; steps+=1
        if steps>2000000: break
    record_upto(max(duration,g_tm[-1] if g_tm else 0.0)+1.0)
    events.sort(key=lambda e:e[0]); out={"gate_events":events}
    if g_st and g_tm:
        gauge_out.sort(key=lambda r:(r[0],r[1])); out["gauge"]=gauge_out
    return out
