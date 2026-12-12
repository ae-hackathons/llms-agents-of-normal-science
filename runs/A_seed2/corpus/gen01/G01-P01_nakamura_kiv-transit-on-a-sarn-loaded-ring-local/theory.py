import math
N=200
def f(a):
    return 0.307*math.log(1+a/13.9) if a>0 else 0.0
def predict(experiment):
    n=experiment.get("stations",N)
    a=[0.0]*n
    for d in experiment.get("sarn",[]):
        if "station" in d: a[d["station"]%n]+=d["amount"]
        else:
            for s in range(d["from"],d["to"]): a[s%n]+=d["amount"]
    fs=[f(x) for x in a]
    tau=[1-fs[j] for j in range(n)]
    S=sum(tau); tau=[t*n/S for t in tau]
    gates=experiment["gates"]; dur=experiment["duration"]
    ev=[]
    for k in experiment["kivs"]:
        s0=k["station"]; d=k["direction"]
        t=0.0; pos=s0
        for step in range(int(dur*2)+2*n):
            if d==1:
                t_next=t+tau[pos]
                gate=pos
                if gate in gates and t_next<=dur: ev.append([round(t_next,4),k.get("id",0),gate,1])
                pos=(pos+1)%n; t=t_next
            else:
                gate=(pos-1)%n
                t_next=t+tau[pos]
                if gate in gates and t_next<=dur: ev.append([round(t_next,4),k.get("id",0),gate,-1])
                pos=(pos-1)%n; t=t_next
            if t>dur: break
    ev.sort(key=lambda x:x[0])
    return {"gate_events":ev}
