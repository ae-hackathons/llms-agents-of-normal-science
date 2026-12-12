import numpy as np
_T=[0,500,1000,2000,2520,4000.]; _H=[1,1.0435,1.0749,1.1185,1.1541,1.2701]
def _h(T): return float(np.interp(T,_T,_H))
def predict(experiment):
    N=experiment.get("stations",200)
    sarn=np.zeros(N)
    for d in experiment.get("sarn",[]):
        if "station" in d: sarn[d["station"]%N]+=d["amount"]
        else:
            for s in range(d["from"],d["to"]): sarn[s%N]+=d["amount"]
    h=_h(sarn.sum())
    step=h/(1+0.0185*sarn)
    lap=float(step.sum()); dur=experiment["duration"]; ev=[]
    for k,kv in enumerate(experiment.get("kivs",[])):
        s0=kv["station"]; dr=kv["direction"]
        for g in experiment.get("gates",[]):
            if dr==1:
                t=sum(step[(s0+j)%N] for j in range((g-s0)%N+1))
            else:
                t=sum(step[(s0-j)%N] for j in range((s0-(g+1))%N+1))
            while t<=dur:
                ev.append([float(t),k,g,dr]); t+=lap
    ev.sort()
    gauge=[]
    for s in experiment.get("gauges",{}).get("stations",[]):
        for tt in experiment.get("gauges",{}).get("times",[]):
            gauge.append([tt,s,float(sarn[s])])
    return {"gate_events":ev,"gauge":gauge}
