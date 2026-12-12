import heapq, bisect
from collections import Counter
_ANCH = {0:1.0,1:0.979347,2:0.959904,3:0.94151,4:0.92319,5:0.90638,6:0.89031,
 7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,
 14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,
 21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,
 28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,
 55:0.50566,60:0.48726}
_KEYS=sorted(_ANCH)
_INS={"span":1000000,"ring10":10,"ring20":20,"ring40b":40,"band100":100,"band1000":1000,"ring10h":10}
T=5.50; P_MAX=0.0444; K=0.90; DELTA=1.3e-4
def _f(a):
    if a<=0: return 1.0
    if a>=_KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]; return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    i=bisect.bisect_right(_KEYS,a); x0,x1=_KEYS[i-1],_KEYS[i]
    return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
def _p(a): return P_MAX*a/(a+K) if a>0 else 0.0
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
    events=[]; changes=[]; heap=[]
    for ki,kv in enumerate(kivs):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])>=0 else -1
        heapq.heappush(heap,(0.0,ki,s,d,grp[(s,d)],None,None))
    guard=0
    while heap and guard<4000000:
        guard+=1
        t,ki,s,d,n,cargo,pending=heapq.heappop(heap)
        if t>duration+1e-9: continue
        if pending is not None:
            ps,pq=pending
            avail=sarn.get(ps,0.0); rem=min(pq,avail)
            if rem>0:
                sarn[ps]=avail-rem
                if sarn[ps]<=1e-12: sarn.pop(ps,None)
                changes.append((t,ps,-rem))
                if cargo is None: cargo=(t+T,rem)
        a_arr=sarn.get(s,0.0)
        dwell=_f(a_arr)/mf()
        if a_arr>0 and n>1: dwell=max(1e-3,dwell-DELTA*(n-1))
        if dwell<1e-3: dwell=1e-3
        if cargo is not None and t-1e-12<=cargo[0]<t+dwell-1e-12:
            td,amt=cargo[0],cargo[1]
            sarn[s]=sarn.get(s,0.0)+amt; changes.append((td,s,amt)); cargo=None
        q=0.0
        if cargo is None and a_arr>1e-12:
            q=_p(a_arr)
        if t+dwell<=duration+1e-12:
            g=s if d==1 else (s-1)%N
            if g in gates: events.append([t+dwell,ki,g,d])
            heapq.heappush(heap,(t+dwell,ki,(s+d)%N,d,n,cargo,(s,q) if q>0 else None))
    events.sort(key=lambda x:(x[0],x[1],x[2]))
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
