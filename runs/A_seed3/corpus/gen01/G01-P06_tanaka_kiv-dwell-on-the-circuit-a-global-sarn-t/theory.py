import numpy as np
AL,GAM,EXP,BE=0.017,0.025,1.2,0.0185
def predict(experiment):
    N=int(experiment.get("stations",200))
    a=np.zeros(N)
    for d in experiment.get("sarn",[]):
        if "station" in d: a[d["station"]]+=d["amount"]
        else:
            for s in range(d["from"],d["to"]): a[s]+=d["amount"]
    h=a/(1+GAM*a)
    G=1+AL*(h.sum()/N)**EXP
    D=G/(1+BE*a)
    ev=[]
    gates=set(experiment.get("gates",[]))
    dur=experiment.get("duration",100)
    for k,kv in enumerate(experiment.get("kivs",[])):
        s0=kv["station"]; dr=kv["direction"]
        t=0.0; s=s0
        for step in range(int(dur)*2+N):
            t+=D[s]
            if dr==1:
                g=s; s=(s+1)%N
            else:
                g=(s-1)%N; s=(s-1)%N
            if t>dur: break
            if g in gates:
                ev.append([round(t,5),k,g,dr])
    ev.sort(key=lambda x:x[0])
    return {"gate_events":ev}
