import math

_ANCH = {0:1.0, 1:0.979347, 2:0.959904, 3:0.94151, 4:0.92319, 5:0.90638,
 6:0.89031, 7:0.87500, 8:0.86017, 9:0.84586, 10:0.83209, 11:0.81923,
 12:0.80614, 13:0.79378, 14:0.78228, 15:0.77106, 16:0.76008, 17:0.74949,
 18:0.73933, 19:0.72940, 20:0.71962, 21:0.71024, 22:0.70139, 23:0.69237,
 24:0.68478, 25:0.67606, 26:0.66806, 27:0.66018, 28:0.65245, 29:0.64522,
 30:0.63836, 40:0.57590, 45:0.54976, 48:0.53670, 50:0.52689, 55:0.50566, 60:0.48726}
_KEYS = sorted(_ANCH)
_INSTRUMENT_SIZE = {"span":1000000,"ring10":10,"ring20":20,"ring10h":10,
 "ring40b":40,"band100":100,"band1000":1000}

def _f(a):
    if a <= 0: return 1.0
    if a >= _KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]
        return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    lo,hi=0,len(_KEYS)-1
    while hi-lo>1:
        mid=(lo+hi)//2
        if _KEYS[mid]<=a: lo=mid
        else: hi=mid
    x0,x1=_KEYS[lo],_KEYS[hi]; y0,y1=_ANCH[x0],_ANCH[x1]
    return y0+(a-x0)*(y1-y0)/(x1-x0)

def _size(experiment):
    N=experiment.get("stations")
    if N is None: N=_INSTRUMENT_SIZE.get(experiment.get("instrument"),10)
    return int(N)

def predict(experiment):
    """Single-kiv limit: tau_j = f(A_j)/<f> over the whole circuit.
    Fractional sarn is treated by its expected value. The co-located-kiv
    density bias reported in the paper is not modelled."""
    N=_size(experiment); sarn={}
    for dep in experiment.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; sarn[s]=sarn.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                s%=N; sarn[s]=sarn.get(s,0.0)+x
    mf=(N+sum(_f(a)-1.0 for a in sarn.values()))/float(N)
    if mf<=0: mf=1.0
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    duration=float(experiment.get("duration",0.0))
    events=[]
    for ki,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])>=0 else -1
        t=0.0; steps=0
        while steps<2000000:
            t+=_f(sarn.get(s,0.0))/mf
            if t>duration+1e-12: break
            g=s if d==1 else (s-1)%N
            if g in gates: events.append([t,ki,g,d])
            s=(s+d)%N; steps+=1
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    out={"gate_events":events}
    gg=experiment.get("gauges") or {}; rows=[]
    for tt in (gg.get("times",[]) or []):
        for st in (gg.get("stations",[]) or []):
            rows.append([float(tt),int(st)%N,sarn.get(int(st)%N,0.0)])
    out["gauge"]=rows
    return out
