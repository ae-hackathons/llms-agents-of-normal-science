import math, heapq
def predict(exp, mode='hard', Q=0.05, N0=1.0, T_EXIT=5.5):
    C=0.03; P=0.7
    def phi(n): return (1.0+C*float(n))**(-P)
    def ephi(x):
        if x<=0: return 1.0
        lo=int(math.floor(x)); f=x-lo
        return phi(lo) if f==0 else (1-f)*phi(lo)+f*phi(lo+1)
    def qint(n):
        n=int(n); return Q*n/(n+N0) if n>0 else 0.0
    def q(x):
        if x<=0: return 0.0
        lo=int(math.floor(x)); f=x-lo
        if f==0: return qint(lo)
        return (1-f)*qint(lo)+f*qint(lo+1)
    N=int(exp.get("stations") or 1000000)
    if N<=0: N=1000000
    sarn={}
    for e in exp.get("sarn") or []:
        amt=float(e.get("amount",0))
        if "station" in e:
            s=int(e["station"])%N; sarn[s]=sarn.get(s,0.0)+amt
        elif "from" in e:
            a=int(e["from"]); b=int(e["to"])
            rng=range(a,b) if b>a else list(range(a,N))+list(range(0,b))
            for s in rng:
                s%=N; sarn[s]=sarn.get(s,0.0)+amt
    def mean_phi():
        tot=0.0; nnz=0
        for x in sarn.values():
            if x>1e-12: tot+=ephi(x); nnz+=1
        return ((N-nnz)*1.0+tot)/float(N)
    def tau_of(st):
        mp=mean_phi(); return ephi(sarn.get(st,0.0))/mp if mp>0 else 1.0
    g=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (g.get("times") or []))
    gauge_stations=[int(s)%N for s in (g.get("stations") or [])]
    max_t=max([float(exp.get("duration") or 0)]+gauge_times)
    gauge_out=[]; events=[]; states=[]; heap=[]; seq=0
    gates=set(int(x)%N for x in (exp.get("gates") or []))
    def push(time,kind,ki,payload=None):
        nonlocal seq; heapq.heappush(heap,(time,seq,kind,ki,payload)); seq+=1
    for ki,k in enumerate(exp.get("kivs") or []):
        st=int(k["station"])%N; d=int(k["direction"])
        states.append([st,d,0.0,tau_of(st)]); push(states[ki][3],"depart",ki)
    for t in gauge_times: push(t,"gauge",-1)
    it=0
    while heap and it<5000000:
        it+=1; time,_,kind,ki,payload=heapq.heappop(heap)
        if time>max_t+1e-9: break
        if kind=="gauge":
            for st in gauge_stations: gauge_out.append([float(time),st,float(sarn.get(st,0.0))])
            continue
        stt=states[ki]; st,d=stt[0],stt[1]
        if kind=="deposit":
            sarn[st]=sarn.get(st,0.0)+payload; stt[2]=max(0.0,stt[2]-payload); continue
        x=sarn.get(st,0.0)
        if x>0:
            base=q(x)
            if mode=='hard': factor=max(0.0,1.0-stt[2])
            elif mode=='graded': factor=1.0/(1.0+stt[2])
            elif mode=='stochgraded': factor=max(0.0,1.0-stt[2]/2.0)
            elif mode=='unlim': factor=1.0
            amt=base*factor
            if amt>0:
                sarn[st]=x-amt; stt[2]+=amt; dt=time+T_EXIT
                if dt<=max_t+1e-9: push(dt,"deposit",ki,amt)
        gate=(st if d==1 else st-1)%N
        if gate in gates: events.append([float(time),ki,gate,d])
        nst=(st+d)%N; stt[0]=nst; stt[3]=tau_of(nst); push(time+stt[3],"depart",ki)
    events.sort(key=lambda r:(r[0],r[1])); gauge_out.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":events,"gauge":gauge_out}
