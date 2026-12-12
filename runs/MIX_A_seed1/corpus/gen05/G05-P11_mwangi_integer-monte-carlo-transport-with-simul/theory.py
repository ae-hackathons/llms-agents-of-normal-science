import heapq, random
def _phi(x):
    return 1.0 - x/(48.05+1.158*x) if x>0 else 1.0
def _simulate(exp, rng, N, a0, total_phi0):
    a=dict(a0); total_phi=total_phi0
    def phi(x): return _phi(x)
    def set_a(st,new):
        nonlocal total_phi
        old=a.get(st,0.0)
        if new!=old:
            total_phi+=phi(new)-phi(old)
            if new==0: a.pop(st,None)
            else: a[st]=new
    duration=float(exp.get("duration") or 0.0)
    gates_wanted=set(int(g) for g in (exp.get("gates") or []))
    gate_events=[]; kivs=[]
    for kv in exp.get("kivs") or []:
        kivs.append({"cur":int(kv.get("station",0))%N,"dir":int(kv.get("direction",1)),"f":0.0,"t_last":0.0,"tau":1.0,"carry":0.0,"pending":0.0,"token":0})
    def tau_of(k): return phi(a.get(k["cur"],0.0))/(total_phi/N) if N else 1.0
    heap=[]; seq=[0]
    def push(t,kind,idx,token=0):
        heapq.heappush(heap,(t,seq[0],kind,idx,token)); seq[0]+=1
    def schedule(k,idx,t_now):
        k["token"]+=1; k["tau"]=tau_of(k); push(t_now+max(0.0,1.0-k["f"])*k["tau"],"step",idx,k["token"])
    def advance_others(t_now,except_idx):
        for j,kk in enumerate(kivs):
            if j==except_idx: continue
            if t_now>kk["t_last"]:
                kk["f"]+=(t_now-kk["t_last"])/kk["tau"] if kk["tau"]>0 else 0.0
                if kk["f"]>1.0: kk["f"]=1.0
                kk["t_last"]=t_now
            schedule(kk,j,t_now)
    for i,k in enumerate(kivs):
        k["tau"]=tau_of(k); schedule(k,i,0.0)
    gauges=exp.get("gauges") or {}
    g_times=sorted(float(x) for x in (gauges.get("times") or []))
    g_stations=[int(x)%N for x in (gauges.get("stations") or [])]
    gauge_vals={}; gi=0
    while heap:
        t,_,kind,idx,token=heap[0]
        while gi<len(g_times) and g_times[gi]<t:
            gt=g_times[gi]
            for st in g_stations: gauge_vals[(gt,st)]=a.get(st,0.0)
            gi+=1
        if t>duration: break
        heapq.heappop(heap); k=kivs[idx]
        if kind=="deposit":
            amt=k["pending"]
            if amt==0: continue
            k["pending"]=0.0; st=k["cur"]; set_a(st,a.get(st,0.0)+amt); k["carry"]-=amt
            advance_others(t,idx)
            if t>k["t_last"]:
                k["f"]+=(t-k["t_last"])/k["tau"] if k["tau"]>0 else 0.0
                if k["f"]>1.0: k["f"]=1.0
                k["t_last"]=t
            schedule(k,idx,t); continue
        if token!=k["token"]: continue
        nxt=(k["cur"]+k["dir"])%N; gate=k["cur"] if k["dir"]==1 else nxt
        if gate in gates_wanted: gate_events.append([t,idx,gate,k["dir"]])
        picked=False; aval=a.get(k["cur"],0.0)
        if aval>0 and k["carry"]<1.0-1e-12:
            p=0.05*aval/(aval+1.0)
            if rng.random()<p:
                amt=1.0 if aval>=1.0 else aval
                set_a(k["cur"],aval-amt); k["carry"]+=amt; k["pending"]=amt; picked=True; push(t+5.5,"deposit",idx,0)
        k["cur"]=nxt; k["f"]=0.0; k["t_last"]=t
        if picked: advance_others(t,idx)
        schedule(k,idx,t)
    while gi<len(g_times):
        gt=g_times[gi]
        for st in g_stations: gauge_vals[(gt,st)]=a.get(st,0.0)
        gi+=1
    return gate_events, gauge_vals
def predict(experiment):
    exp=experiment; inst=str(exp.get("instrument","circuit"))
    N=int(exp.get("stations") or {"circuit":200,"cluster":12,"span":1000000}.get(inst,200))
    a0={}
    for dep in exp.get("sarn") or []:
        amt=float(dep.get("amount",0.0))
        if "station" in dep:
            st=int(dep["station"])%N; a0[st]=a0.get(st,0.0)+amt
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]),int(dep["to"])):
                st=s%N; a0[st]=a0.get(st,0.0)+amt
    total_phi0=float(N)+sum(_phi(x)-1.0 for x in a0.values())
    nk=len(exp.get("kivs") or []); dur=float(exp.get("duration") or 0.0)
    work=max(1.0,nk*max(1.0,dur))
    M=int(max(20,min(300,900000.0/work)))
    if nk==0: M=1
    from collections import defaultdict
    gate_acc=defaultdict(float); gate_cnt=defaultdict(int); gauge_acc=defaultdict(float)
    dirs=[int(kv.get("direction",1)) for kv in (exp.get("kivs") or [])]
    for m in range(M):
        rng=random.Random(20240501+m)
        ge,gv=_simulate(exp,rng,N,a0,total_phi0)
        occ=defaultdict(int)
        for t,idx,gate,d in ge:
            key=(idx,gate,occ[(idx,gate)]); occ[(idx,gate)]+=1; gate_acc[key]+=t; gate_cnt[key]+=1
        for kk,v in gv.items(): gauge_acc[kk]+=v
    gate_events=[[gate_acc[k]/gate_cnt[k],k[0],k[1],dirs[k[0]]] for k in gate_acc]
    gate_events.sort(key=lambda x:x[0])
    gauges=exp.get("gauges") or {}; gauge=[]
    for tm in (gauges.get("times") or []):
        for st in (gauges.get("stations") or []):
            key=(float(tm),int(st)%N); gauge.append([float(tm),int(st),gauge_acc.get(key,0.0)/M])
    return {"gate_events":gate_events,"gauge":gauge}
