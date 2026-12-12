import random
K=0.0301643; P=0.69733574; Q=0.045; DELAY=5.0
def _d(a):
    return (1.0+K*a)**(-P) if a>0 else 1.0
def predict(experiment):
    exp=experiment; N=exp.get("stations")
    if not N:
        inst=str(exp.get("instrument",""))
        N=1000000 if inst=="span" else (50 if inst=="ring50" else 20)
    N=int(N)
    base={}
    for dep in exp.get("sarn",[]) or []:
        amt=float(dep.get("amount",0.0))
        sts=range(int(dep["from"]),int(dep["to"])) if "from" in dep and "to" in dep else ([int(dep["station"])] if "station" in dep else [])
        for s in sts: base[s%N]=base.get(s%N,0.0)+amt
    duration=float(exp.get("duration",0) or 0)
    gates_wanted=set(int(g)%N for g in (exp.get("gates",[]) or []))
    gauges=exp.get("gauges") or {}; gt=[]; gs=[]
    if isinstance(gauges,dict) and gauges.get("stations") and gauges.get("times"):
        gt=sorted(float(x) for x in gauges["times"]); gs=[int(s)%N for s in gauges["stations"]]
    specs=[(int(k.get("station",0))%N,int(k.get("direction",1))) for k in (exp.get("kivs",[]) or [])]
    steps_est=duration if duration>0 else 100.0
    replicas=int(max(20,min(300,120000//max(1,int(steps_est)))))
    gate_acc={}; gauge_acc={}
    for rep in range(replicas):
        rng=random.Random(12345+1000003*rep)
        if N<=5000:
            A=[0.0]*N
            for s,a in base.items(): A[s]=a
            sum_d=sum(_d(a) for a in A); isdict=False
        else:
            A=dict(base); sum_d=(N-len(A))*1.0+sum(_d(a) for a in A.values()); isdict=True
        def av(s): return A.get(s,0.0) if isdict else A[s]
        def aset(s,v):
            if isdict: A[s]=v
            else: A[s]=v
        kivs=[{"idx":i,"pos":s,"dir":d,"t":0.0,"carried":[],"done":False,"occ":{}} for i,(s,d) in enumerate(specs)]
        pending=list(gt)
        def record(tlim):
            while pending and pending[0]<=tlim+1e-12:
                x=pending.pop(0)
                for s in gs: gauge_acc[(x,s)]=gauge_acc.get((x,s),0.0)+av(s)
        cnt=0
        while cnt<5000000:
            act=[k for k in kivs if not k["done"]]
            if not act: break
            k=min(act,key=lambda z:(z["t"],z["idx"])); pos=k["pos"]
            record(k["t"])
            apos=av(pos); step=_d(apos)/(sum_d/float(N))
            tn=k["t"]+step
            if duration>0 and tn>duration:
                k["done"]=True; continue
            if apos>=1.0 and rng.random()<Q:
                new=apos-1.0; aset(pos,new); sum_d+=_d(new)-_d(apos); k["carried"].append((k["t"]+DELAY,1.0,apos))
            elif apos>0 and apos<1.0 and rng.random()<Q:
                new=0.0; aset(pos,new); sum_d+=_d(new)-_d(apos); k["carried"].append((k["t"]+DELAY,apos,apos))
            nxt=(pos+k["dir"])%N
            still=[]
            for dt,amt,thr in k["carried"]:
                if dt<=tn+1e-12:
                    a_next=av(nxt); drop=False
                    if a_next < thr-1e-12:
                        drop=True
                    elif abs(a_next-thr)<=1e-12:
                        drop = rng.random()<0.5
                    if drop:
                        old=av(nxt); new=old+amt; aset(nxt,new); sum_d+=_d(new)-_d(old)
                else:
                    still.append((dt,amt,thr))
            k["carried"]=still
            gate=pos if k["dir"]==1 else (pos-1)%N
            if gate in gates_wanted:
                occ=k["occ"].get(gate,0); k["occ"][gate]=occ+1; key=(k["idx"],gate,occ); ss,cc=gate_acc.get(key,(0.0,0)); gate_acc[key]=(ss+tn,cc+1)
            k["t"]=tn; k["pos"]=nxt; cnt+=1
            if duration>0 and k["t"]>=duration: k["done"]=True
        record(duration if duration>0 else 0.0)
    ge=[]
    for (idx,gate,occ),(ss,cc) in gate_acc.items():
        if cc>=max(1,replicas//3): ge.append([ss/cc,idx,gate,specs[idx][1]])
    ge.sort(key=lambda r:(r[0],r[1])); gauge=[[float(a),int(b),c/replicas] for (a,b),c in gauge_acc.items()]; gauge.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":ge,"gauge":gauge}
