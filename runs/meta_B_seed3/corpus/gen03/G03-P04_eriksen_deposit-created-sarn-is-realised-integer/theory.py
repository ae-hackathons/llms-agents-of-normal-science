import math, heapq
C=0.03; P=0.7; T_EXIT=5.5
def _phi(n): return (1.0+C*float(n))**(-P)
def _ephi(x):
    if x<=0: return 1.0
    lo=int(math.floor(x)); f=x-lo
    return _phi(lo) if f==0 else (1-f)*_phi(lo)+f*_phi(lo+1)
def _q_int(n):
    n=int(n)
    return 0.05*n/(n+1.0) if n>0 else 0.0
def _q(x):
    if x<=0: return 0.0
    lo=int(math.floor(x)); f=x-lo
    if f==0: return _q_int(lo)
    return (1-f)*_q_int(lo)+f*_q_int(lo+1)
def predict(experiment):
    exp=experiment or {}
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
            if x>1e-12: tot+=_ephi(x); nnz+=1
        return ((N-nnz)*1.0+tot)/float(N)
    def tau_of(st):
        mp=mean_phi(); return _ephi(sarn.get(st,0.0))/mp if mp>0 else 1.0
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration") or 0)
    g=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (g.get("times") or []))
    gauge_stations=[int(s)%N for s in (g.get("stations") or [])]
    max_t=max([duration]+gauge_times)
    events=[]; gauge_out=[]; heap=[]; seq=0
    def push(time,kind,ki,payload=None):
        nonlocal seq; heapq.heappush(heap,(time,seq,kind,ki,payload)); seq+=1
    states=[]
    for ki,k in enumerate(exp.get("kivs") or []):
        st=int(k["station"])%N; d=int(k["direction"])
        tau=tau_of(st); states.append([st,d,0.0,0.0,tau,0.0,0]); push(tau,"depart",ki,0)
    for t in gauge_times: push(t,"gauge",-1)
    def reschedule(now):
        for ki,stt in enumerate(states):
            st=stt[0]
            if stt[4]>0:
                stt[3]=min(1.0, stt[3]+(now-stt[5])/stt[4])
            new_tau=tau_of(st)
            if abs(new_tau-stt[4])>1e-12:
                stt[4]=new_tau; stt[5]=now; stt[6]+=1
                rem=max(0.0,1.0-stt[3])
                push(now+rem*new_tau,"depart",ki,stt[6])
            else:
                stt[5]=now
    it=0
    while heap and it<5000000:
        it+=1; time,_,kind,ki,payload=heapq.heappop(heap)
        if time>max_t+1e-9: break
        if kind=="gauge":
            for st in gauge_stations: gauge_out.append([float(time),st,float(sarn.get(st,0.0))])
            continue
        stt=states[ki]; st,d=stt[0],stt[1]
        if kind=="deposit":
            sarn[st]=sarn.get(st,0.0)+payload; stt[2]=max(0.0,stt[2]-payload)
            reschedule(time); continue
        if kind=="depart":
            if payload!=stt[6]: continue
            x=sarn.get(st,0.0)
            picked=0.0
            if x>0:
                amt=_q(x)*max(0.0,1.0-stt[2])
                if amt>0:
                    picked=amt; sarn[st]=x-amt; stt[2]+=amt; push(time+T_EXIT,"deposit",ki,amt)
            gate=(st if d==1 else st-1)%N
            if gate in gates: events.append([float(time),ki,gate,d])
            nst=(st+d)%N; stt[0]=nst; stt[3]=0.0; stt[5]=time; stt[6]+=1; stt[4]=tau_of(nst); push(time+stt[4],"depart",ki,stt[6])
            if picked>0:
                reschedule(time)
            continue
    events.sort(key=lambda r:(r[0],r[1])); gauge_out.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":events,"gauge":gauge_out}
