import heapq, random
D=5.499
def F(s):
    s=float(s); return 1.0 if s<=0 else (1.0+0.03*s)**-0.7
def P(s):
    s=float(s); return 0.0 if s<=0 else 0.05*s/(s+1.0)
def _sim(exp,rng):
    N=int(exp.get("stations") or 60)
    if N<=0: N=60
    cur={}
    for d in exp.get("sarn") or []:
        a=float(d.get("amount",0.0))
        if "station" in d: cur[int(d["station"])%N]=cur.get(int(d["station"])%N,0.0)+a
        elif "from" in d and "to" in d:
            for st in range(int(d["from"]),int(d["to"])): cur[st%N]=cur.get(st%N,0.0)+a
    # stochastic quantisation of fractional deposits to integer units, per repeat
    for st in list(cur.keys()):
        v=float(cur[st]); base=int(v//1.0); frac=v-base
        if frac>1e-12:
            cur[st]=float(base+1 if rng.random()<frac else base)
        else:
            cur[st]=float(base)
    def mean():
        return (float(N-len(cur))+sum(F(v) for v in cur.values()))/N
    meanF=mean(); gates=set(int(g)%N for g in (exp.get("gates") or [])); dur=float(exp.get("duration",0.0) or 0.0)
    gz=exp.get("gauges") or {}; gt=sorted(float(t) for t in (gz.get("times") or [])); gs=[int(s)%N for s in (gz.get("stations") or [])]
    maxt=max([dur]+gt) if gt else dur
    kivs=exp.get("kivs") or []; nk=len(kivs)
    org=[]; nxt=[]; dirc=[]; ls=[]; base=[]; spd=[]; arr=[]; ver=[]; carry_until=[-1.0]*nk; begun=[False]*nk
    for kv in kivs:
        x=int(kv["station"])%N; d=-1 if int(kv.get("direction",1))<0 else 1
        org.append(x); nxt.append(x); dirc.append(d); ls.append(0.0); base.append(0.0); spd.append(meanF/F(cur.get(x,0.0))); arr.append(0.0); ver.append(0)
    heap=[]; seq=[0]
    def push(t,typ,k,data):
        heapq.heappush(heap,(t,seq[0],typ,k,data)); seq[0]+=1
    for k in range(nk): push(0.0,0,k,0)
    events=[]; snaps={}; gi=0
    def change(t,st,delta):
        nonlocal meanF
        cur[st]=cur.get(st,0.0)+delta; meanF=mean()
        for kk in range(nk):
            if arr[kk] is not None and arr[kk]>t+1e-12:
                dist=min(max(base[kk]+(t-ls[kk])*spd[kk],0.0),1.0); v=meanF/F(cur.get(org[kk],0.0)); spd[kk]=v; ls[kk]=t; base[kk]=dist; arr[kk]=t+(1.0-dist)/v; ver[kk]+=1; push(arr[kk],0,kk,ver[kk])
    while heap:
        t,_,typ,k,data=heapq.heappop(heap)
        while gi<len(gt) and gt[gi]<t-1e-12: snaps[gt[gi]]=dict(cur); gi+=1
        if t>maxt+1e-9: break
        if typ==1: change(t,org[k],+data); carry_until[k]=-1.0; continue
        if data!=ver[k] or abs(t-arr[k])>1e-9: continue
        x=nxt[k]; d=dirc[k]
        if 0<t<=dur+1e-12:
            g=(x-1)%N if d==1 else x%N
            if g in gates: events.append([t,k,g,d])
        if begun[k]:
            o=org[k]; s=cur.get(o,0.0)
            if carry_until[k]<=t+1e-12 and s>0 and rng.random()<P(s):
                amt=1.0 if s>=1.0 else s
                change(t,o,-amt); carry_until[k]=t+D; push(t+D,1,k,amt)
        begun[k]=True
        if t>=maxt: arr[k]=None; continue
        s=cur.get(x,0.0)
        org[k]=x; nxt[k]=(x+d)%N; ls[k]=t; base[k]=0.0; spd[k]=meanF/F(s); arr[k]=t+1.0/spd[k]; ver[k]+=1; push(arr[k],0,k,ver[k])
    while gi<len(gt): snaps[gt[gi]]=dict(cur); gi+=1
    grows=[]
    for tm in gt:
        if tm<=dur:
            sn=snaps.get(tm,cur)
            for st in gs: grows.append([tm,st,float(sn.get(st,0.0))])
    return events,grows
def predict(exp):
    exp=exp or {}; dur=float(exp.get("duration",0.0) or 0.0); nk=len(exp.get("kivs") or [])
    work=max(1.0,dur)*(1+nk); R=200 if work<=200 else 100 if work<=1000 else 40 if work<=5000 else 15
    rng=random.Random(12345); ga={}; gc={}; za={}; zc={}
    for _ in range(R):
        ge,gr=_sim(exp,rng); occ={}
        for t,k,g,d in ge:
            i=occ.get((k,g),0); occ[(k,g)]=i+1; key=(k,g,i,d); ga[key]=ga.get(key,0.0)+t; gc[key]=gc.get(key,0)+1
        for t,st,v in gr: key=(t,st); za[key]=za.get(key,0.0)+v; zc[key]=zc.get(key,0)+1
    out={"gate_events":sorted([[ga[k]/gc[k],k[0],k[1],k[3]] for k in ga],key=lambda e:(e[0],e[1],e[2]))}
    if za: out["gauge"]=[[k[0],k[1],za[k]/zc[k]] for k in sorted(za)]
    return out
