def _v(a): return 1.0+0.02032*a-4.7e-5*a*a
def predict(experiment, vfun=None):
    vf = vfun or _v
    N=int(experiment.get("stations",200))
    A=[0.0]*N
    for d in experiment.get("sarn",[]) or []:
        if "from" in d:
            for s in range(int(d["from"]),int(d["to"])): A[s%N]+=float(d["amount"])
        else: A[int(d["station"])%N]+=float(d["amount"])
    Z=sum(1.0/vf(a) for a in A)
    fac=N/Z
    tau=[fac/vf(a) for a in A]
    dur=float(experiment["duration"]); gates=set(int(g) for g in experiment.get("gates",[]))
    ev=[]
    for kid,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=int(kv["direction"]); t=0.0
        for _ in range(int(dur*2*N)+10*N):
            t_next=t+tau[s]
            if t_next>dur: break
            g=s if d==1 else (s-1)%N
            if g in gates: ev.append([round(t_next,6),kid,g,d])
            t=t_next; s=(s+d)%N
    ev.sort(key=lambda e:(e[0],e[1]))
    return {"gate_events":ev}
