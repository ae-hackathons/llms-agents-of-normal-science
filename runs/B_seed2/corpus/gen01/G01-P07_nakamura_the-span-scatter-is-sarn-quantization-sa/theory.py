import math
def predict(experiment):
    k,p=0.03049,0.6909
    def tau_int(n):
        return (1.0+k*n)**(-p) if n>0 else 1.0
    A={}
    for s in experiment.get("sarn",[]):
        if "station" in s: A[s["station"]]=A.get(s["station"],0.0)+s["amount"]
        else:
            for x in range(s["from"],s["to"]): A[x]=A.get(x,0.0)+s["amount"]
    def tau(x):
        a=A.get(x,0.0); n0=int(math.floor(a+1e-12)); f=a-n0
        return (1-f)*tau_int(n0)+f*tau_int(n0+1)
    ev=[]
    for i,kv in enumerate(experiment.get("kivs",[])):
        s0,d=kv["station"],kv["direction"]
        for g in experiment.get("gates",[]):
            if d==1 and g>=s0: t=sum(tau(x) for x in range(s0,g+1))
            elif d==-1 and g<s0: t=sum(tau(x) for x in range(g+1,s0+1))
            else: continue
            ev.append([t,i,g,d])
    ev.sort(key=lambda e:e[0])
    return {"gate_events":ev}
