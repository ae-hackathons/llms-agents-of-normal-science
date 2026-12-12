import math
def predict(experiment):
    k,p=0.03030,0.6948
    tau=lambda A:(1+k*A)**(-p)
    A={}
    for s in experiment.get("sarn",[]):
        if "station" in s: A[s["station"]]=A.get(s["station"],0)+s["amount"]
        else:
            for x in range(s["from"],s["to"]): A[x]=A.get(x,0)+s["amount"]
    ev=[]
    for i,kv in enumerate(experiment.get("kivs",[])):
        s0,d=kv["station"],kv["direction"]
        for g in experiment.get("gates",[]):
            if d==1 and g>=s0: t=sum(tau(A.get(x,0.0)) for x in range(s0,g+1))
            elif d==-1 and g<s0: t=sum(tau(A.get(x,0.0)) for x in range(g+1,s0+1))
            else: continue
            ev.append([t,i,g,d])
    ev.sort(key=lambda e:e[0])
    return {"gate_events":ev}
