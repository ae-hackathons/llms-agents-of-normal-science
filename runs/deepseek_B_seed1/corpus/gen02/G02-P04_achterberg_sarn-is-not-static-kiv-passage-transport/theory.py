import math, heapq
from collections import Counter

_ANCH = {0:1.0, 1:0.979347, 2:0.959904, 3:0.94151, 4:0.92319, 5:0.90638,
 6:0.89031, 7:0.87500, 8:0.86017, 9:0.84586, 10:0.83209, 11:0.81923,
 12:0.80614, 13:0.79378, 14:0.78228, 15:0.77106, 16:0.76008, 17:0.74949,
 18:0.73933, 19:0.72940, 20:0.71962, 21:0.71024, 22:0.70139, 23:0.69237,
 24:0.68478, 25:0.67606, 26:0.66806, 27:0.66018, 28:0.65245, 29:0.64522,
 30:0.63836, 40:0.57590, 45:0.54976, 48:0.53670, 50:0.52689, 55:0.50566, 60:0.48726}
_KEYS = sorted(_ANCH)
_INSTRUMENT_SIZE = {"span":1000000,"ring10":10,"ring20":20,"ring40b":40,
 "band100":100,"band1000":1000,"ring10h":10}
DELTA = 1.25e-4
P_HOP = 0.045
HOP = 6

def _f(a):
    if a <= 0: return 1.0
    if a >= _KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]
        return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    lo,hi=0,len(_KEYS)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if _KEYS[m]<=a: lo=m
        else: hi=m
    x0,x1=_KEYS[lo],_KEYS[hi]
    return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)

def _size(e):
    N=e.get("stations")
    if N is None: N=_INSTRUMENT_SIZE.get(e.get("instrument"),10)
    return int(N)

def predict(experiment):
    N=_size(experiment)
    sarn={}
    for dep in experiment.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; sarn[s]=sarn.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                s%=N; sarn[s]=sarn.get(s,0.0)+x
    sarn={k:v for k,v in sarn.items() if v>1e-12}
    total_f=N-len(sarn)+sum(_f(v) for v in sarn.values())
    def mf(): return total_f/float(N)
    def set_a(s,na):
        nonlocal total_f
        oa=sarn.get(s,0.0); total_f-=_f(oa)
        if na<=1e-12:
            sarn.pop(s,None); total_f+=1.0
        else:
            sarn[s]=na; total_f+=_f(na)

    kivs=experiment.get("kivs",[]) or []
    grp=Counter()
    for kv in kivs:
        grp[(int(kv["station"])%N, 1 if int(kv["direction"])>=0 else -1)]+=1
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    duration=float(experiment.get("duration",0.0))
    gg=experiment.get("gauges") or {}
    gtimes=sorted(set(float(t) for t in (gg.get("times",[]) or [])))
    gstations=[int(s)%N for s in (gg.get("stations",[]) or [])]
    gmap={t:[] for t in gtimes}
    for t in gtimes:
        for s in gstations:
            gmap[t].append([t,s,sarn.get(s,0.0)])
    gi=0

    heap=[]
    for ki,kv in enumerate(kivs):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])>=0 else -1
        n=grp[(s,d)]
        heapq.heappush(heap,(0.0,ki,s,d,n,0))

    events=[]; guard=0
    while heap and guard<3000000:
        guard+=1
        t,ki,s,d,n,ph=heapq.heappop(heap)
        while gi<len(gtimes) and gtimes[gi]<=t+1e-15:
            tt=gtimes[gi]
            for row in gmap[tt]: row[2]=sarn.get(row[1],0.0)
            gi+=1
        if ph==0:
            a=sarn.get(s,0.0)
            dwell=_f(a)/mf()
            if a>0 and n>1: dwell-=DELTA*(n-1)
            if dwell<1e-3: dwell=1e-3
            heapq.heappush(heap,(t+dwell,ki,s,d,n,1))
        else:
            if t>duration+1e-12: continue
            g=s if d==1 else (s-1)%N
            if g in gates: events.append([t,ki,g,d])
            a=sarn.get(s,0.0)
            if a>0:
                moved=P_HOP*min(1.0,a)
                if moved>0:
                    set_a(s,a-moved)
                    set_a((s+HOP*d)%N, sarn.get((s+HOP*d)%N,0.0)+moved)
            heapq.heappush(heap,(t,ki,(s+d)%N,d,n,0))
    while gi<len(gtimes):
        tt=gtimes[gi]
        for row in gmap[tt]: row[2]=sarn.get(row[1],0.0)
        gi+=1
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    rows=[]
    for t in gtimes: rows.extend(gmap[t])
    return {"gate_events":events,"gauge":rows}
