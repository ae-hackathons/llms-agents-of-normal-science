import random
K=0.0301643; P=0.69733574; DELAY_END=5.5
def _d(a):
    return (1.0+K*a)**(-P) if a>0 else 1.0
def _q(a):
    return 0.045*float(a)/(float(a)+1.0) if a>0 else 0.0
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
        def add(s,delta):
            old=av(s); new=old+delta; aset(s,new)
            return old,new
        kivs=[{"idx":i,"pos":s,"dir":d,"t":0.0,"carried":None,"done":False,"occ":{}} for i,(s,d) in enumerate(specs)]
        pending=list(gt); cnt=0
        while cnt<5000000:
            act=[k for k in kivs if not k["done"]]
            if not act: break
            k=min(act,key=lambda z:(z["t"],z["idx"])); pos=k["pos"]; t0=k["t"]
            while pending and pending[0]<=t0+1e-12:
                x=pending.pop(0)
                for s in gs: gauge_acc[(x,s)]=gauge_acc.get((x,s),0.0)+av(s)
            apos=av(pos); step=_d(apos)/(sum_d/float(N)); tn=t0+step
            if k["carried"] is not None and k["carried"][0]<=tn+1e-12:
                dt,amt=k["carried"]; k["carried"]=None
                while pending and pending[0]<=dt+1e-12:
                    x=pending.pop(0)
                    for s in gs: gauge_acc[(x,s)]=gauge_acc.get((x,s),0.0)+av(s)
                old,new=add(pos,amt); sum_d+=_d(new)-_d(old)
                step2=_d(new)/(sum_d/float(N)); tn2=t0+step2
                if tn2>dt+1e-12:
                    tn=tn2
            if duration>0 and tn>duration:
                while pending and pending[0]<=duration+1e-12:
                    x=pending.pop(0)
                    for s in gs: gauge_acc[(x,s)]=gauge_acc.get((x,s),0.0)+av(s)
                k["done"]=True; continue
            while pending and pending[0]<=tn+1e-12:
                x=pending.pop(0)
                for s in gs: gauge_acc[(x,s)]=gauge_acc.get((x,s),0.0)+av(s)
            apos_eff=av(pos)
            if k["carried"] is None and apos_eff>=1.0 and rng.random()<_q(apos_eff):
                new=apos_eff-1.0; aset(pos,new); sum_d+=_d(new)-_d(apos_eff); k["carried"]=(tn+DELAY_END,1.0)
            elif k["carried"] is None and 0<apos_eff<1.0 and rng.random()<_q(apos_eff):
                new=0.0; aset(pos,new); sum_d+=_d(new)-_d(apos_eff); k["carried"]=(tn+DELAY_END,float(apos_eff))
            gate=pos if k["dir"]==1 else (pos-1)%N
            if gate in gates_wanted:
                occ=k["occ"].get(gate,0); k["occ"][gate]=occ+1; key=(k["idx"],gate,occ); ss,cc=gate_acc.get(key,(0.0,0)); gate_acc[key]=(ss+tn,cc+1)
            k["t"]=tn; k["pos"]=(pos+k["dir"])%N; cnt+=1
            if duration>0 and k["t"]>=duration: k["done"]=True
        while pending:
            x=pending.pop(0)
            for s in gs: gauge_acc[(x,s)]=gauge_acc.get((x,s),0.0)+av(s)
    ge=[]
    for (idx,gate,occ),(ss,cc) in gate_acc.items():
        if cc>=max(1,replicas//3): ge.append([ss/cc,idx,gate,specs[idx][1]])
    ge.sort(key=lambda r:(r[0],r[1])); gauge=[[float(a),int(b),c/replicas] for (a,b),c in gauge_acc.items()]; gauge.sort(key=lambda r:(r[0],r[1]))
    return {"gate_events":ge,"gauge":gauge}
