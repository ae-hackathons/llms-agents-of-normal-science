import heapq
def predict(experiment):
    def f(s): return (1.0+0.03*float(s))**(-0.7)
    n=int(experiment.get("stations") or 1000000)
    raw={}
    for dep in experiment.get("sarn") or []:
        amt=float(dep.get("amount",0.0))
        if "station" in dep:
            st=int(dep["station"])%n; raw[st]=raw.get(st,0.0)+amt
        elif "from" in dep and "to" in dep:
            for st in range(int(dep["from"]),int(dep["to"])):
                raw[st%n]=raw.get(st%n,0.0)+amt
    dist={}; Ef={}; sumEf=float(n)*f(0.0)
    def mk(a):
        if a<=0: return {0:1.0}
        lo=int(a//1); fr=a-lo
        return {lo:1.0} if fr<1e-12 else ({lo+1:1.0} if fr>1-1e-12 else {lo:1-fr,lo+1:fr})
    def ef(d): return sum(pr*f(s) for s,pr in d.items())
    for st,a in raw.items():
        d=mk(a)
        if d!={0:1.0}: dist[st]=d; Ef[st]=ef(d); sumEf+=Ef[st]-f(0.0)
    gates=set(int(g)%n for g in (experiment.get("gates") or []))
    dur=float(experiment.get("duration") or 0.0); kivs=experiment.get("kivs") or []
    gz=experiment.get("gauges") or {}; gt=sorted(float(t) for t in (gz.get("times") or [])); gs=[int(s)%n for s in (gz.get("stations") or [])]
    gevents=[]; gauge=[]; heap=[]; seq=[0]
    def push(t,kind,ki,cell,d,delta=0.0,tok=0):
        heapq.heappush(heap,(t,kind,seq[0],ki,cell,d,delta,tok)); seq[0]+=1
    cur={}; carried={}; tok={}; tau={}; start={}; exitt={}; prog={}
    for ki,k in enumerate(kivs):
        cur[ki]=int(k["station"])%n; carried[ki]=0.0; tok[ki]=0; push(0.0,2,ki,cur[ki],int(k["direction"]))
    gi=[0]
    def exp_s(st):
        d=dist.get(st); return 0.0 if d is None else sum(s*pr for s,pr in d.items())
    def flush(up):
        while gi[0]<len(gt) and gt[gi[0]]<up:
            for st in gs: gauge.append([gt[gi[0]],st,float(exp_s(st))])
            gi[0]+=1
    def rescale(t,exclude=None):
        for ki in list(cur.keys()):
            if ki==exclude or ki not in exitt or exitt[ki]<=t or t>dur: continue
            cell=cur[ki]; nt=(Ef.get(cell,f(0.0))/(sumEf/n)) if sumEf>0 else 1.0; ot=tau.get(ki,nt)
            if ot<=0: continue
            prog[ki]=min(1.0,max(0.0,prog.get(ki,0.0)+(t-start[ki])/ot))
            if abs(nt-ot)<1e-15: continue
            ne=t+(1-prog[ki])*nt; tau[ki]=nt; start[ki]=t; exitt[ki]=ne; tok[ki]+=1
            push(ne,1,ki,cell,int(kivs[ki]["direction"]),0.0,tok[ki])
    while heap:
        t,kind,_,ki,cell,d,delta,tk=heapq.heappop(heap)
        if kind==1 and tk!=tok.get(ki,0): continue
        if t>dur and kind!=0: break
        flush(t)
        if kind==2:
            cur[ki]=cell; tv=Ef.get(cell,f(0.0))/(sumEf/n) if sumEf>0 else 1.0
            tau[ki]=tv; start[ki]=t; prog[ki]=0.0; exitt[ki]=t+tv; tok[ki]+=1; push(t+tv,1,ki,cell,d,0.0,tok[ki])
        elif kind==1:
            if t<=dur:
                gate=cell if d==1 else (cell-1)%n
                if gate in gates: gevents.append([t,ki,gate,d])
            exitt.pop(ki,None)
            if t<=dur:
                dc=dist.get(cell)
                if dc and carried.get(ki,0.0)<1.0:
                    supp=max(0.0,1-carried[ki]); hp=0.0; nd={}
                    for s,pr in dc.items():
                        if s>0:
                            ph=0.050*s/(s+1.0)*supp; hp+=pr*ph; nd[s]=nd.get(s,0.0)+pr*(1-ph); nd[s-1]=nd.get(s-1,0.0)+pr*ph
                        else: nd[s]=nd.get(s,0.0)+pr
                    if hp>1e-15:
                        nd={s:pr for s,pr in nd.items() if pr>1e-12}; tot=sum(nd.values()); nd={s:pr/tot for s,pr in nd.items()}
                        oe=Ef.get(cell,f(0.0)); ne=ef(nd)
                        if nd=={0:1.0}: dist.pop(cell,None); Ef.pop(cell,None)
                        else: dist[cell]=nd; Ef[cell]=ne
                        sumEf+=ne-oe; carried[ki]+=hp; push(t+5.5,0,ki,cell,d,hp); rescale(t,exclude=ki)
            push(t,2,ki,(cell+d)%n,d)
        elif kind==0:
            if t<=dur and delta>0:
                carried[ki]-=delta; dest=cur.get(ki,cell); dd=dist.get(dest,{0:1.0}); nd={}
                for s,pr in dd.items(): nd[s]=nd.get(s,0.0)+pr*(1-delta); nd[s+1]=nd.get(s+1,0.0)+pr*delta
                oe=Ef.get(dest,f(0.0)); ne=ef(nd); dist[dest]=nd; Ef[dest]=ne; sumEf+=ne-oe; rescale(t)
    while gi[0]<len(gt):
        if gt[gi[0]]<=dur or dur==0:
            for st in gs: gauge.append([gt[gi[0]],st,float(exp_s(st))])
        gi[0]+=1
    gevents.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":gevents,"gauge":gauge}
