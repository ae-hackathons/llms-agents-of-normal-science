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
    kivs=[(int(k["station"])%N,int(k["direction"])) for k in (exp.get("kivs") or [])]
    gates=set(int(g)%N for g in (exp.get("gates") or []))
    duration=float(exp.get("duration") or 0)
    gg=exp.get("gauges") or {}
    gauge_times=sorted(float(t) for t in (gg.get("times") or []))
    gauge_stations=[int(s)%N for s in (gg.get("stations") or [])]
    max_t=max([duration]+gauge_times) if gauge_times else duration
    if not kivs or max_t<=0:
        return {"gate_events":[],"gauge":[[float(t),st,float(sarn0.get(st,0.0))] for t in gauge_times for st in gauge_stations]}
    steps=max(1,int(max_t*len(kivs)))
    nsim=int(max(24,min(300,2000000//max(1,steps))))
    gate_sum={}; gate_cnt={}; gauge_sum={}
    for sim in range(nsim):
        rng=random.Random(2027001+sim*7919)
        sarn={}
        for st,x in sarn0.items():
            lo=int(math.floor(x)); f=x-lo
            v=lo+(1 if (f>0 and rng.random()<f) else 0)
            if v>0: sarn[st]=v
        sumPhi=float(N)-len(sarn)+sum(_phi(v) for v in sarn.values())
        def tau_st(st):
            return _phi(sarn.get(st,0))/(sumPhi/float(N)) if sumPhi>0 else 1.0
        heap=[]; seq=0
        def push(t,kind,ki,p=None):
            nonlocal seq; heapq.heappush(heap,(t,seq,kind,ki,p)); seq+=1
        states=[]
        for ki,(st,d) in enumerate(kivs):
            tc=tau_st(st); states.append([st,d,0,0.0,0.0,tc,1]); push(tc,"dep",ki,1)
        for t in gauge_times: push(t,"g",-1,None)
        occ={}
        def reschedule(kj,now):
            stt=states[kj]
            prog=stt[4]+(now-stt[3])/stt[5] if stt[5]>0 else 1.0
            if prog<0: prog=0.0
            if prog>=1.0: return
            nt=tau_st(stt[0])
            stt[3]=now; stt[4]=prog; stt[5]=nt; stt[6]+=1
            push(now+(1.0-prog)*nt,"dep",kj,stt[6])
        def reschedule_all(now,exclude=-1):
            for kj in range(len(states)):
                if kj!=exclude: reschedule(kj,now)
        while heap:
            time_,_,kind,ki,pay=heapq.heappop(heap)
            if time_>max_t+1e-9: break
            if kind=="g":
                for st in gauge_stations:
                    key=(float(time_),st); gauge_sum[key]=gauge_sum.get(key,0.0)+float(sarn.get(st,0))
                continue
            stt=states[ki]; st,d=stt[0],stt[1]
            if kind=="deposit":
                old=sarn.get(st,0); new=old+1; sarn[st]=new; sumPhi+=_phi(new)-_phi(old)
                stt[2]=0
                reschedule_all(time_)
                for kj in range(len(states)):
                    if states[kj][0]!=st: continue
                    x=sarn.get(st,0)
                    if x>0 and states[kj][2]==0 and rng.random() < _q(x):
                        nx=x-1; sumPhi+=_phi(nx)-_phi(x)
                        if nx>0: sarn[st]=nx
                        elif st in sarn: del sarn[st]
                        states[kj][2]=1; push(time_+5.5,"deposit",kj,None)
                        reschedule_all(time_)
                continue
            if pay is not None and pay!=stt[6]: continue
            x=sarn.get(st,0); picked=False
            if x>0 and stt[2]==0:
                if rng.random() < _q(x):
                    picked=True; new=x-1; sumPhi+=_phi(new)-_phi(x)
                    if new>0: sarn[st]=new
                    elif st in sarn: del sarn[st]
                    stt[2]=1; push(time_+5.5,"deposit",ki,None)
            if picked:
                reschedule_all(time_,exclude=ki)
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
            events.append([tot/c,ki,gate,kivs[ki][1]])
    events.sort(key=lambda r:(r[0],r[1]))
    gout=[[t,st,gauge_sum.get((t,st),0.0)/float(nsim)] for t in gauge_times for st in gauge_stations]
    gout.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":events,"gauge":gout}
