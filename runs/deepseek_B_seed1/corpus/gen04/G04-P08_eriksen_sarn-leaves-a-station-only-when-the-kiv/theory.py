import heapq
from collections import Counter

# Local sarn dwell function f(a) (corpus lookup; G01-P06/G01-P08 values).
_ANCH={0:1.0,1:0.979347,2:0.959904,3:0.94151,4:0.92319,5:0.90638,6:0.89031,
 7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,
 14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,
 21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,
 28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,
 55:0.50566,60:0.48726}
_KEYS=sorted(_ANCH)
_INS={"span":1000000,"ring10":10,"ring20":20,"ring40b":40,"band100":100,"band1000":1000,"ring10h":10}
T_AFTER_DEPARTURE=5.49   # departure from the pickup station to release (G04-P04)
P_MAX=0.0444; K_MM=0.90  # per-visit pickup Bernoulli p(a)=P_MAX*a/(a+K_MM) (G03-P01)
DELTA=1.3e-4             # co-located crowding, beats per companion per station

def _f(a):
    if a<=0: return 1.0
    if a>=_KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]
        return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    for j in range(1,len(_KEYS)):
        if _KEYS[j]>a: i=j; break
    x0,x1=_KEYS[i-1],_KEYS[i]
    return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)

def _p(a): return P_MAX*a/(a+K_MM) if a>0 else 0.0

def _size(e):
    N=e.get("stations")
    if N is None: N=_INS.get(e.get("instrument"),10)
    return int(N)

def _sim(e):
    N=_size(e); sarn={}
    for dep in e.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; sarn[s]=sarn.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                s=s%N; sarn[s]=sarn.get(s,0.0)+x
    init=dict(sarn)
    def mf():
        tot=float(N)
        for v in sarn.values():
            if v>1e-12: tot+=_f(v)-1.0
        return tot/float(N)
    kivs=e.get("kivs",[]) or []
    grp=Counter((int(kv["station"])%N,1 if int(kv["direction"])>=0 else -1) for kv in kivs)
    gates=set(int(g) for g in (e.get("gates",[]) or []))
    duration=float(e.get("duration",0.0))
    events=[]; changes=[]; kh=[]; ch=[]
    for ki,kv in enumerate(kivs):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])>=0 else -1
        heapq.heappush(kh,(0.0,ki,s,d,grp[(s,d)],None))
    def apply_upto(t):
        while ch and ch[0][0] < t-1e-15:
            tt,ss,dd=heapq.heappop(ch)
            sarn[ss]=sarn.get(ss,0.0)+dd
            if sarn[ss]<=1e-12: sarn.pop(ss,None)
            changes.append((tt,ss,dd))
    guard=0
    while kh and guard<3000000:
        guard+=1
        apply_upto(kh[0][0])
        t,ki,s,d,n,cargo=heapq.heappop(kh)
        if t>duration+1e-9: continue
        a=sarn.get(s,0.0)
        dwell=_f(a)/mf()                     # dwell uses PRE-pickup sarn
        if a>0 and n>1: dwell-=DELTA*(n-1)
        if dwell<1e-3: dwell=1e-3
        tdep=t+dwell
        if cargo is not None and t-1e-12<=cargo[0]<tdep-1e-12:
            heapq.heappush(ch,(cargo[0],s,cargo[1])); cargo=None
        if cargo is None and a>1e-12:
            q=_p(a)
            if q>0:
                heapq.heappush(ch,(tdep,s,-min(q,a)))
                cargo=(tdep+T_AFTER_DEPARTURE,q)
        if tdep<=duration+1e-12:
            g=s if d==1 else (s-1)%N
            if g in gates: events.append([tdep,ki,g,d])
            heapq.heappush(kh,(tdep,ki,(s+d)%N,d,n,cargo))
    events.sort(key=lambda x:(x[0],x[1],x[2]))
    while ch:
        tt,ss,dd=heapq.heappop(ch); changes.append((tt,ss,dd))
    return events,changes,init,N

def predict(experiment):
    events,changes,init,N=_sim(experiment)
    gg=experiment.get("gauges") or {}
    rows=[]
    times=sorted(set(float(x) for x in (gg.get("times",[]) or [])))
    stations=[int(s)%N for s in (gg.get("stations",[]) or [])]
    for tt in times:
        for stn in stations:
            v=init.get(stn,0.0)
            for (tc,sc,dq) in changes:
                if sc==stn and tc<tt-1e-15: v+=dq
            rows.append([tt,stn,max(v,0.0)])
    return {"gate_events":events,"gauge":rows}
