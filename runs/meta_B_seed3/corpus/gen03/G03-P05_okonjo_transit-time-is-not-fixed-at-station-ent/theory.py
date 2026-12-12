import heapq, random, math

def _phi(n):
    return (1.0+0.03*float(n))**(-0.7)
def _q(n):
    n=int(n)
    return 0.05*n/(n+1.0) if n>0 else 0.0

def predict(experiment):
    exp=experiment or {}
    N=int(exp.get("stations") or 1000000)
    if N<=0: N=1000000
    sarn0={}
    for e in exp.get("sarn") or []:
        amt=float(e.get("amount",0))
        if "station" in e:
            s=int(e["station"])%N; sarn0[s]=sarn0.get(s,0.0)+amt
        elif "from" in e:
            a=int(e["from"]); b=int(e["to"])
            rng=range(a,b) if b>a else list(range(a,N))+list(range(0,b))
            for s in rng:
                s%=N; sarn0[s]=sarn0.get(s,0.0)+amt
    kivs=[]
    for k in exp.get("kivs") or []:
        kivs.append((int(k["station"])%N, int(k["direction"])))
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration") or 0)
    g=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (g.get("times") or []))
    gauge_stations=[int(s)%N for s in (g.get("stations") or [])]
    max_t=max([duration]+gauge_times) if gauge_times else duration
    if not kivs or max_t<=0:
        gout=[[float(t),st,float(sarn0.get(st,0.0))] for t in gauge_times for st in gauge_stations]
        return {"gate_events":[],"gauge":gout}
    steps_per_sim=max(1,int(max_t*len(kivs)))
    if steps_per_sim>400000:
        return _mf_predict(N,sarn0,kivs,gates,gauge_times,gauge_stations,max_t)
    nsim=int(max(24,min(400, 2500000//max(1,steps_per_sim))))
    gate_sum={}; gate_cnt={}; gauge_sum={}
    for sim in range(nsim):
        rng=random.Random(1234567+sim*100003)
        sarn={}
        for st,x in sarn0.items():
            lo=int(math.floor(x)); f=x-lo
            v=lo+(1 if (f>0 and rng.random()<f) else 0)
            if v>0: sarn[st]=v
        sumPhi=float(N)-len(sarn)+sum(_phi(v) for v in sarn.values())
        heap=[]; seq=0
        def push(t,kind,ki,p=None):
            nonlocal seq; heapq.heappush(heap,(t,seq,kind,ki,p)); seq+=1
        states=[]
        def tau_st(st):
            return _phi(sarn.get(st,0))/(sumPhi/float(N)) if sumPhi>0 else 1.0
        for ki,(st,d) in enumerate(kivs):
            tc=tau_st(st)
            states.append([st,d,0,0.0,0.0,tc,1])
            push(tc,"dep",ki,1)
        for t in gauge_times: push(t,"g",-1,None)
        occ={}
        def reschedule(kj,t):
            stt=states[kj]
            prog=stt[4]+(t-stt[3])/stt[5] if stt[5]>0 else 1.0
            if prog<0: prog=0.0
            if prog>=1.0: return
            newtau=tau_st(stt[0])
            stt[3]=t; stt[4]=prog; stt[5]=newtau; stt[6]+=1
            push(t+(1.0-prog)*newtau,"dep",kj,stt[6])
        while heap:
            time_,_,kind,ki,pay=heapq.heappop(heap)
            if time_>max_t+1e-9: break
            if kind=="g":
                for st in gauge_stations:
                    key=(float(time_),st); gauge_sum[key]=gauge_sum.get(key,0.0)+float(sarn.get(st,0))
                continue
            stt=states[ki]; st,d=stt[0],stt[1]
            if kind=="deposit":
                old=sarn.get(st,0); new=old+pay; sumPhi+=_phi(new)-_phi(old)
                if new>0: sarn[st]=new
                elif st in sarn: del sarn[st]
                stt[2]-=pay
                for kj in range(len(states)):
                    sj=states[kj]
                    if sj[0]==st and sj[3]<=time_ and sj[4]<1.0:
                        reschedule(kj,time_)
                continue
            if pay is not None and pay!=stt[6]:
                continue
            x=sarn.get(st,0); picked=False
            if x>0 and stt[2]==0:
                if rng.random() < _q(x):
                    picked=True
                    sarn[st]=x-1; sumPhi+=_phi(x-1)-_phi(x)
                    if x-1>0: sarn[st]=x-1
                    elif st in sarn: del sarn[st]
                    stt[2]=1; push(time_+5.5,"deposit",ki,1)
            if picked:
                for kj in range(len(states)):
                    if kj==ki: continue
                    sj=states[kj]
                    if sj[0]==st:
                        reschedule(kj,time_)
            gate=(st if d==1 else st-1)%N
            if gate in gates:
                idx=occ.get((ki,gate),0); occ[(ki,gate)]=idx+1
                key=(ki,gate,idx); gate_sum[key]=gate_sum.get(key,0.0)+float(time_); gate_cnt[key]=gate_cnt.get(key,0)+1
            nst=(st+d)%N; stt[0]=nst; stt[3]=time_; stt[4]=0.0; stt[5]=tau_st(nst); stt[6]+=1
            push(time_+stt[5],"dep",ki,stt[6])
    events=[]
    for (ki,gate,idx),tot in gate_sum.items():
        c=gate_cnt[(ki,gate,idx)]
        if c>=max(3,nsim//4):
            d=kivs[ki][1]; events.append([tot/c,ki,gate,d])
    events.sort(key=lambda r:(r[0],r[1]))
    gout=[[t,st,gauge_sum.get((t,st),0.0)/float(nsim)] for t in gauge_times for st in gauge_stations]
    gout.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":events,"gauge":gout}

def _mf_predict(N,sarn0,kivs,gates,gauge_times,gauge_stations,max_t):
    sarn=dict(sarn0)
    def ephi(x):
        if x<=0: return 1.0
        lo=int(math.floor(x)); f=x-lo
        return _phi(lo) if f==0 else (1-f)*_phi(lo)+f*_phi(lo+1)
    def qint(n): return 0.05*int(n)/(int(n)+1.0) if int(n)>0 else 0.0
    def q(x):
        if x<=0: return 0.0
        lo=int(math.floor(x)); f=x-lo
        return qint(lo) if f==0 else (1-f)*qint(lo)+f*qint(lo+1)
    def mean_phi():
        tot=0.0; nnz=0
        for x in sarn.values():
            if x>1e-12: tot+=ephi(x); nnz+=1
        return ((N-nnz)+tot)/float(N)
    def tau_of(st): return ephi(sarn.get(st,0.0))/mean_phi()
    heap=[]; seq=0; states=[]; events=[]; gout=[]
    def push(t,kind,ki,p=None):
        nonlocal seq; heapq.heappush(heap,(t,seq,kind,ki,p)); seq+=1
    for ki,k in enumerate(kivs):
        st,d=k; states.append([st,d,0.0,tau_of(st)]); push(states[ki][3],"dep",ki)
    for t in gauge_times: push(t,"g",-1)
    while heap:
        time_,_,kind,ki,pay=heapq.heappop(heap)
        if time_>max_t+1e-9: break
        if kind=="g":
            for st in gauge_stations: gout.append([float(time_),st,float(sarn.get(st,0.0))])
            continue
        stt=states[ki]; st,d=stt[0],stt[1]
        if kind=="deposit":
            sarn[st]=sarn.get(st,0.0)+pay; stt[2]=max(0.0,stt[2]-pay); continue
        x=sarn.get(st,0.0)
        if x>0:
            amt=q(x)*max(0.0,1.0-stt[2])
            if amt>0:
                sarn[st]=x-amt; stt[2]+=amt; push(time_+5.5,"deposit",ki,amt)
        gate=(st if d==1 else st-1)%N
        if gate in gates: events.append([float(time_),ki,gate,d])
        nst=(st+d)%N; stt[0]=nst; stt[3]=tau_of(nst); push(time_+stt[3],"dep",ki)
    events.sort(key=lambda r:(r[0],r[1])); gout.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":events,"gauge":gout}
