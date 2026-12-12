import math
C=0.03040
P=math.log(2)
def tau(a):
    return (1.0+C*a)**(-P)
def predict(experiment):
    N=experiment.get("stations",1000000)
    sarn={}
    for d in experiment.get("sarn",[]):
        if "station" in d:
            sarn[d["station"]]=sarn.get(d["station"],0.0)+d["amount"]
        else:
            for s in range(d["from"],d["to"]):
                sarn[s]=sarn.get(s,0.0)+d["amount"]
    gates=experiment.get("gates",[])
    events=[]
    for k,kv in enumerate(experiment.get("kivs",[])):
        s=kv["station"]; dr=kv["direction"]; t=0.0
        dur=experiment.get("duration",1e9)
        for _ in range(100000):
            t_next=t+tau(sarn.get(s,0.0))
            if t_next>dur: break
            g = s if dr==1 else s-1
            if g in gates and 0<=g and g+1<N:
                events.append([round(t_next,6),k,g,dr])
            t=t_next
            s=(s+dr)%N
    events.sort(key=lambda e:e[0])
    gauge=[]
    for st in experiment.get("gauges",{}).get("stations",[]) or []:
        for tm in experiment.get("gauges",{}).get("times",[]) or []:
            gauge.append([tm,st,sarn.get(st,0.0)])
    return {"gate_events":events,"gauge":gauge}
