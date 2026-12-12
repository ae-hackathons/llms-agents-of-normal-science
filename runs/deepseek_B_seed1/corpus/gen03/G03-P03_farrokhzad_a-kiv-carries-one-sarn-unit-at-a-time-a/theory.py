import heapq, math
import numpy as np

_ANCH = {0:1.0,1:0.979347,2:0.959904,3:0.94151,4:0.92319,5:0.90638,6:0.89031,
 7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,
 14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,
 21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,
 28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,
 55:0.50566,60:0.48726}
_KEYS=sorted(_ANCH)
_INS={"span":1000000,"ring10":10,"ring20":20,"ring40b":40,"band100":100,"band1000":1000,"ring10h":10}
T_CARRY=6.0; P_MAX=0.0444; K_MM=0.90; DELTA=1.25e-4

def _f(a):
    if a<=0: return 1.0
    if a>=_KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]; return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    lo,hi=0,len(_KEYS)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if _KEYS[m]<=a: lo=m
        else: hi=m
    x0,x1=_KEYS[lo],_KEYS[hi]
    return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)

def _p(a):
    if a<=0: return 0.0
    return P_MAX*a/(a+K_MM)

def _size(e):
    if 'stations' in e and e['stations'] is not None: return int(e['stations'])
    return _INS.get(e.get('instrument'),10)

def _one(e, rng):
    N=_size(e)
    sarn={}
    for dep in e.get('sarn',[]) or []:
        if 'station' in dep:
            s=int(dep['station'])%N; sarn[s]=sarn.get(s,0.0)+float(dep['amount'])
        else:
            for s in range(int(dep['from']),int(dep['to'])):
                s=s%N; sarn[s]=sarn.get(s,0.0)+float(dep['amount'])
    init=dict(sarn)
    def mf():
        tot=N
        for v in sarn.values():
            if v>1e-12: tot+=_f(v)-1.0
        return tot/float(N)
    kivs=e.get('kivs',[]) or []
    from collections import Counter
    grp=Counter((int(kv['station'])%N, 1 if int(kv['direction'])>=0 else -1) for kv in kivs)
    duration=float(e.get('duration',0.0))
    gates=set(int(g) for g in (e.get('gates',[]) or []))
    heap=[]; events=[]; changes=[]
    for ki,kv in enumerate(kivs):
        s=int(kv['station'])%N; d=1 if int(kv['direction'])>=0 else -1
        heapq.heappush(heap,(0.0,ki,s,d,grp[(s,d)],-1.0))
    g=0
    while heap and g<300000:
        g+=1
        t,ki,s,d,n,dep_t=heapq.heappop(heap)
        if t>duration+1e-9: continue
        a=sarn.get(s,0.0)
        if dep_t < -0.5 and a>=1.0-1e-9:
            if rng.random() < _p(a):
                sarn[s]=a-1.0
                if sarn[s]<=1e-12: sarn.pop(s,None)
                changes.append((t,s,-1.0))
                dep_t=t+T_CARRY
        a2=sarn.get(s,0.0)
        dwell=_f(a2)/mf()
        if a2>0 and n>1: dwell-=DELTA*(n-1)
        if dwell<1e-3: dwell=1e-3
        if dep_t > -0.5 and t-1e-12 <= dep_t < t+dwell-1e-12:
            sarn[s]=sarn.get(s,0.0)+1.0; changes.append((dep_t,s,1.0)); dep_t=-1.0
        if t+dwell<=duration+1e-12:
            gg = s if d==1 else (s-1)%N
            if gg in gates: events.append([t+dwell,ki,gg,d])
            heapq.heappush(heap,(t+dwell,ki,(s+d)%N,d,n,dep_t))
    return events, changes, init, N

def predict(experiment):
    N=_size(experiment)
    gg=experiment.get('gauges') or {}
    times=sorted(set(float(x) for x in (gg.get('times',[]) or [])))
    stations=[int(s)%N for s in (gg.get('stations',[]) or [])]
    K=800
    acc={(tt,st):0.0 for tt in times for st in stations}
    first_events=None
    for k in range(K):
        rng=np.random.default_rng(1000+k)
        ev,ch,init,_=_one(experiment,rng)
        if first_events is None: first_events=ev
        for tt in times:
            for st in stations:
                v=init.get(st,0.0)
                for (tc,sc,dq) in ch:
                    if sc==st and tc<tt-1e-15: v+=dq
                acc[(tt,st)]+=max(v,0.0)
    rows=[[tt,st,acc[(tt,st)]/K] for tt in times for st in stations]
    return {"gate_events":first_events,"gauge":rows}
