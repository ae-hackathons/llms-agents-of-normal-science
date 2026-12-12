import numpy as np, heapq, collections

_A=[0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M=[1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,
    0.859927,0.84572,0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,
    0.637998,0.575776,0.526500,0.486338]
def mfun(a):
    if a<=0: return 1.0
    if a>=60: return _M[-1]*((1+3*a/100)/(1+3*60/100))**(-0.7)
    i=int(np.searchsorted(_A,a,side='right'))-1
    if i<0: return 1.0
    x0,x1=_A[i],_A[i+1]; y0,y1=_M[i],_M[i+1]
    return y0+(y1-y0)*(a-x0)/(x1-x0)

def pfun(s):
    s=max(float(s),0.0)
    return 0.0476*(1.0-np.exp(-(s/1.7775)**0.58))

def predict(experiment):
    N=int(experiment.get("stations",1000000))
    sig=collections.defaultdict(float)
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep:
            sig[int(dep["station"])%N]+=float(dep["amount"])
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                sig[s%N]+=float(dep["amount"])
    Atot=sum(mfun(v)-1.0 for v in sig.values())
    def M(): return 1.0+Atot/float(N)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    dur=float(experiment.get("duration",0) or 0)
    gq=experiment.get("gauges",{}) or {}
    gst=[int(s)%N for s in (gq.get("stations",[]) or [])]
    gts=[float(x) for x in (gq.get("times",[]) or [])]
    gsset=set(gst)
    hist={s:[(0.0,sig.get(s,0.0))] for s in gsset}
    events=[]; heap=[]
    for k,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])==1 else -1
        heapq.heappush(heap,(mfun(sig.get(s,0.0))/M(),k,s,d))
    while heap:
        t,k,s,d=heapq.heappop(heap)
        if t>dur+1e-12: continue
        g=s if d==1 else (s-1)%N
        if g in gates: events.append([t,k,g,d])
        pv=pfun(sig.get(s,0.0)); old=sig.get(s,0.0)
        if pv>0.0 and old>0.0:
            amt=min(pv,old); dest=(s+6*d)%N
            Atot-=(mfun(old)-1.0)
            ns=old-amt
            if ns<1e-12:
                if s in sig: del sig[s]
                ns=0.0
            else:
                sig[s]=ns
            Atot+=(mfun(ns)-1.0)
            od=sig.get(dest,0.0); Atot-=(mfun(od)-1.0)
            sig[dest]=od+amt; Atot+=(mfun(od+amt)-1.0)
            for st in (s,dest):
                if st in gsset: hist[st].append((t,sig.get(st,0.0)))
        s2=(s+d)%N
        heapq.heappush(heap,(t+mfun(sig.get(s2,0.0))/M(),k,s2,d))
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gout=[]
    for tt in gts:
        for st in gst:
            val=hist[st][0][1]
            for (tc,v) in hist[st]:
                if tc<=tt+1e-9: val=v
                else: break
            gout.append([tt,st,val])
    return {"gate_events":events,"gauge":gout}
