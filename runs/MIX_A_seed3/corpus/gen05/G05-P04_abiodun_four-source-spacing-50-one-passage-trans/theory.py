def predict(experiment):
    N = int(experiment.get("stations") or {"circuit":200,"cluster":12,"span":1000000,"wide_circuit_1000":1000,"cluster60":12}.get(experiment.get("instrument"),200))
    duration = float(experiment.get("duration",0) or 0)
    A=0.048; K=0.90; H=1.20; KH=K**H
    def p_of(n):
        if n<=0: return 0.0
        return A*(n**H)/((n**H)+KH)
    P1=p_of(1.0)
    E={}
    for d in experiment.get("sarn") or []:
        amt=float(d.get("amount",0))
        if "station" in d:
            st=int(d["station"])%N; E[st]=E.get(st,0.0)+amt
        elif "from" in d:
            a=int(d["from"]); b=int(d["to"])
            for j in range(a,b):
                st=j%N; E[st]=E.get(st,0.0)+amt
    def g(s):
        return (1.0+0.03*s)**-0.7 if s>=0 else 1.0
    def sum_g():
        return N+sum(g(v)-1.0 for v in E.values())
    def tau(st):
        return g(E.get(st,0.0))/(sum_g()/N)
    def landing(st,dirn):
        cum=0.0; cur=st
        for _ in range(max(1,int(N))):
            cur=(cur+dirn)%N; cum+=tau(cur)
            if cum>=5.5: break
        return cur
    gates=set(int(x) for x in (experiment.get("gates") or []))
    events=[]; kivs=[]
    for ki,kv in enumerate(experiment.get("kivs") or []):
        st=int(kv["station"])%N; dirn=int(kv["direction"])
        kivs.append({"ki":ki,"st":st,"dir":dirn,"t":0.0,"arr":tau(st)})
    gauges=experiment.get("gauges") or {}
    gauge_times=sorted(set(float(t) for t in (gauges.get("times") or []))) if gauges else []
    gauge_stations=[int(s) for s in (gauges.get("stations") or [])] if gauges else []
    grows=[]; gi=0
    def record_until(tlim):
        nonlocal gi
        while gi < len(gauge_times) and gauge_times[gi] <= tlim+1e-9:
            tm=gauge_times[gi]
            for st in gauge_stations:
                grows.append([float(tm), int(st), float(E.get(st%N,0.0))])
            gi+=1
    while kivs:
        k=min(kivs, key=lambda x: x["arr"])
        if k["arr"]>duration+1e-9: break
        record_until(k["arr"])
        st=k["st"]; dirn=k["dir"]; t=k["arr"]
        gate=st if dirn==1 else (st-1)%N
        if gate in gates:
            events.append([float(t),int(k["ki"]),int(gate),int(dirn)])
        ei=E.get(st,0.0)
        if ei>1e-12:
            delta=p_of(ei) if ei>=1.0 else ei*P1
            dest=landing(st,dirn)
            before={s:tau(s) for s in (st,dest)}
            E[st]=ei-delta
            E[dest]=E.get(dest,0.0)+delta
            after={s:tau(s) for s in (st,dest)}
            for other in kivs:
                if other is k: continue
                if other["st"] in (st,dest):
                    other["arr"]+=(after[other["st"]]-before[other["st"]])
        k["t"]=t; k["st"]=(st+dirn)%N; k["arr"]=t+tau(k["st"])
        if N==0: break
    record_until(float("inf"))
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    if grows:
        grows_sorted=sorted(grows, key=lambda r:(r[0], gauge_stations.index(r[1]) if r[1] in gauge_stations else 0))
        out["gauge"]=grows_sorted
    return out
