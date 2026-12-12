import numpy as np
A_H=0.02090; B_H=0.02230; C_L=0.0303; P_L=0.695; BETA=0.6
def H(n): return A_H*n/(1+B_H*n)
def tau_loc(n): return (1+C_L*n)**(-P_L)
def predict(experiment):
    N=int(experiment.get("stations", 200))
    prof=np.zeros(N)
    for s in experiment.get("sarn", []):
        if "from" in s:
            prof[int(s["from"]):int(s["to"])]+=float(s["amount"])
        else:
            prof[int(s["station"])]+=float(s["amount"])
    x=float(np.sum(H(prof)))/N
    F=1.0+x+BETA*x*x
    T=float(experiment["duration"]); gates=set(experiment.get("gates",[]))
    ev=[]
    for i,kv in enumerate(experiment.get("kivs",[])):
        pos=int(kv["station"]); d=int(kv["direction"]); t=0.0
        for _ in range(int(T)+5):
            t+=tau_loc(prof[pos])*F
            if t>T: break
            g = pos if d==1 else pos-1
            if g in gates: ev.append([round(t,5),i,g,d])
            pos+=d
            if pos<0 or pos>=N: break
    ev.sort(key=lambda r:r[0])
    return {"gate_events":ev}
