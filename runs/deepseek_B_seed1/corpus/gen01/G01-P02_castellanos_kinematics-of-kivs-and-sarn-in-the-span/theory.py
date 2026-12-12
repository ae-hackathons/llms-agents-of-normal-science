import math
B=0.04235785
C=0.00020789
def _f(a):
    if a<=0: return 1.0
    v2=1.0+B*a+C*a*a
    return 1.0/math.sqrt(v2)
def predict(experiment):
    sarn={}
    for d in experiment.get("sarn",[]) or []:
        x=d["amount"]
        if "station" in d: sarn[int(d["station"])]=sarn.get(int(d["station"]),0.0)+x
        else:
            for s in range(int(d["from"]),int(d["to"])): sarn[s]=sarn.get(s,0.0)+x
    gates=list(experiment.get("gates",[]) or [])
    ev=[]
    for k,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"]); dr=int(kv["direction"])
        for g in gates:
            g=int(g)
            if dr==1 and g>=s:
                t=sum(_f(sarn.get(j,0.0)) for j in range(s,g+1))
            elif dr==-1 and g<s:
                t=sum(_f(sarn.get(j,0.0)) for j in range(g+1,s+1))
            else:
                continue
            ev.append([t,k,g,dr])
    ev.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":ev}
    gg=experiment.get("gauges") or {}
    rows=[]
    for t in gg.get("times",[]) or []:
        for st in gg.get("stations",[]) or []:
            rows.append([t,int(st),sarn.get(int(st),0.0)])
    out["gauge"]=rows
    return out
