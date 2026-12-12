import math
N=200
K=0.0300
P=0.699
def h(a):
    return (1+K*a)**(-P) if a>0 else 1.0
def predict(experiment):
    n=experiment.get("stations",N)
    a=[0.0]*n
    for d in experiment.get("sarn",[]):
        if "station" in d: a[d["station"]%n]+=d["amount"]
        else:
            for s in range(d["from"],d["to"]): a[s%n]+=d["amount"]
    hs=[h(x) for x in a]
    c=n/sum(hs)
    tau=[c*x for x in hs]
    gates=experiment["gates"]; dur=experiment["duration"]
    ev=[]
    for k in experiment["kivs"]:
        s0=k["station"]; d=k["direction"]; kid=k.get("id",0)
        t=0.0; pos=s0
        for step in range(int(dur*2)+4*n):
            if d==1:
                gate=pos; t_next=t+tau[pos]
                if gate in gates and t_next<=dur: ev.append([round(t_next,4),kid,gate,1])
                pos=(pos+1)%n
            else:
                gate=(pos-1)%n; t_next=t+tau[pos]
                if gate in gates and t_next<=dur: ev.append([round(t_next,4),kid,gate,-1])
                pos=(pos-1)%n
            t=t_next
            if t>dur: break
    ev.sort(key=lambda x:x[0])
    return {"gate_events":ev}
