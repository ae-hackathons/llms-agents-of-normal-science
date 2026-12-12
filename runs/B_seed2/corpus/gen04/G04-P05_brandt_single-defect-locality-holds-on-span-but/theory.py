import math
K=0.03034; P=0.694
def tau(n):
    return (1.0+K*n)**(-P) if n>0 else 1.0
def predict(experiment):
    sarn={}
    for d in experiment.get("sarn",[]):
        if "station" in d:
            sarn[d["station"]]=sarn.get(d["station"],0)+d["amount"]
        else:
            for s in range(int(d["from"]),int(d["to"])):
                sarn[s]=sarn.get(s,0)+d["amount"]
    ev=[]
    gates=experiment.get("gates",[])
    for ki,k in enumerate(experiment.get("kivs",[])):
        s0=k["station"]; dirn=k["direction"]
        if dirn!=1:
            continue
        t=1.0
        for g in range(s0, s0+2000):
            if g in gates:
                ev.append([round(t,6),ki,g,dirn])
            t+=tau(int(round(sarn.get(g+1,0))))
            if g+1>max(gates+[s0]): break
    return {"gate_events":ev}
