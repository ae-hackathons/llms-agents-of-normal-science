import math
def _tau0(s):
    return (1.0+0.03*s)**-0.7
def _bar(s):
    lo=math.floor(s+1e-12)
    f=s-lo
    if f<1e-12:
        return _tau0(float(lo))
    return (1.0-f)*_tau0(float(lo))+f*_tau0(float(lo+1))
def predict(experiment):
    N=int(experiment.get("stations") or 2000)
    s=[0.0]*N
    for dep in experiment.get("sarn") or []:
        amt=float(dep.get("amount",0.0))
        if "station" in dep:
            st=int(dep["station"])
            if 0<=st<N: s[st]+=amt
        elif "from" in dep:
            for st in range(int(dep["from"]),int(dep["to"])):
                if 0<=st<N: s[st]+=amt
    bar=[_bar(x) for x in s]
    denom=sum(bar)/N if N else 1.0
    taus=[b/denom for b in bar]
    gates=set(int(g) for g in (experiment.get("gates") or []))
    duration=float(experiment.get("duration") or 0.0)
    events=[]
    for ki,kiv in enumerate(experiment.get("kivs") or []):
        pos=int(kiv["station"]); direction=int(kiv["direction"]); t=0.0
        while 0<=pos<N:
            t+=taus[pos]
            if t>duration and duration>0: break
            gate=pos if direction==1 else pos-1
            if gate in gates:
                events.append([t,ki,gate,direction])
            pos+=direction
    events.sort(key=lambda e:(e[1],e[0]))
    return {"gate_events":events}
