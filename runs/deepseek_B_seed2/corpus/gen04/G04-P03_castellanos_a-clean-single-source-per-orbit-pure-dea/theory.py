import numpy as np, heapq, collections
_A=[0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M=[1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,
    0.859927,0.84572,0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,
    0.637998,0.575776,0.526500,0.486338]
def _m(a):
    a=float(a)
    if a<=0: return 1.0
    if a>=60: return _M[-1]*((1+3*a/100)/1.8)**(-0.7)
    return float(np.interp(a,_A,_M))
def _p(s):
    s=max(float(s),0.0)
    return 0.0515*(1.0-np.exp(-(s/2.55)**0.54))
def predict(experiment):
    N=int(experiment.get("stations",1000000))
    sig=collections.defaultdict(float)
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep: sig[int(dep["station"])%N]+=float(dep["amount"])
        else:
            for s in range(int(dep["from"]),int(dep["to"])): sig[s%N]+=float(dep["amount"])
    A=sum(_m(v)-1.0 for v in sig.values())
    gates=set(int(g)%N for g in (experiment.get("gates",[]) or []))
    dur=float(experiment.get("duration",0) or 0)
    gq=experiment.get("gauges",{}) or {}
    gst=set(int(s)%N for s in (gq.get("stations",[]) or []))
    hist={s:[(0.0,sig.get(s,0.0))] for s in gst}
    events=[]; heap=[]
    for k,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])==1 else -1
        heapq.heappush(heap,(_m(sig.get(s,0.0))/(1.0+A/N),k,s,d))
    while heap:
        t,k,s,d=heapq.heappop(heap)
        if t>dur+1e-12: continue
        g=s if d==1 else (s-1)%N
        if g in gates: events.append([float(t),k,g,d])
        old=sig.get(s,0.0)
        if old>0:
            amt=min(_p(old),old); ns=old-amt
            A-=_m(old)-1.0
            if ns<1e-12: sig.pop(s,None); ns=0.0
            else: sig[s]=ns
            A+=_m(ns)-1.0
            dest=(s+6*d)%N; od=sig.get(dest,0.0)
            A-=_m(od)-1.0
            sig[dest]=od+amt; A+=_m(od+amt)-1.0
            for st in (s,dest):
                if st in gst: hist[st].append((t,sig.get(st,0.0)))
        s2=(s+d)%N
        heapq.heappush(heap,(t+_m(sig.get(s2,0.0))/(1.0+A/N),k,s2,d))
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gout=[]
    for tt in (gq.get("times",[]) or []):
        for st in sorted(gst):
            val=hist[st][0][1]
            for (tc,v) in hist[st]:
                if tc<=float(tt)+1e-9: val=v
                else: break
            gout.append([tt,st,val])
    return {"gate_events":events,"gauge":gout}
