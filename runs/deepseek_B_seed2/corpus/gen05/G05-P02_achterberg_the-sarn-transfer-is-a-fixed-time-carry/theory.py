import numpy as np, heapq, random
_A=[0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M=[1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,0.859927,0.84572,
    0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,0.637998,0.575776,0.526500,0.486338]
def mfun(a):
    a=float(a)
    if a<=0: return 1.0
    if a>=60: return _M[-1]*((1+3*a/100)/1.8)**(-0.7)
    i=int(np.searchsorted(_A,a,side='right'))-1
    if i<0: return 1.0
    x0,x1=_A[i],_A[i+1]; y0,y1=_M[i],_M[i+1]
    return y0+(y1-y0)*(a-x0)/(x1-x0)
def pfun(s):
    s=max(float(s),0.0); return 0.0475*s/(s+0.88)
TAU=5.6
def simulate(experiment, tau=TAU, seed=0):
    rng=random.Random(seed)
    N=int(experiment.get("stations",1000))
    sig={}
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep:
            s=int(dep["station"])%N; sig[s]=sig.get(s,0)+float(dep["amount"])
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                ss=s%N; sig[ss]=sig.get(ss,0)+float(dep["amount"])
    def Atot(): return sum(mfun(v)-1.0 for v in sig.values())
    gates=set(int(g)%N for g in (experiment.get("gates",[]) or []))
    dur=float(experiment.get("duration",0) or 0)
    gq=experiment.get("gauges",{}) or {}
    gst=set(int(s)%N for s in (gq.get("stations",[]) or []))
    hist={s:[(0.0,sig.get(s,0.0))] for s in gst}
    events=[]; heap=[]; cur={}
    kivs=experiment.get("kivs",[]) or []
    for k,kv in enumerate(kivs):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])==1 else -1
        cur[k]=s
        heapq.heappush(heap,(mfun(sig.get(s,0.0))/(1.0+Atot()/N),0,k,s,d))
    def rec(st,t):
        if st in gst: hist[st].append((t,sig.get(st,0.0)))
    while heap:
        t,typ,k,s,d=heapq.heappop(heap)
        if t>dur+1e-9: continue
        if typ==1:
            st=cur[k]; sig[st]=sig.get(st,0.0)+1.0; rec(st,t); continue
        g=s%N if d>0 else (s-1)%N
        if g in gates: events.append([float(t),k,g,d])
        old=sig.get(s,0.0)
        if old>0 and rng.random()<pfun(old):
            sig[s]=old-1.0
            if sig[s]<1e-12: sig.pop(s,None)
            rec(s,t)
            heapq.heappush(heap,(t+tau,1,k,s,d))
        s2=(s+d)%N; cur[k]=s2
        heapq.heappush(heap,(t+mfun(sig.get(s2,0.0))/(1.0+Atot()/N),0,k,s2,d))
    return events,hist
def predict(experiment):
    N=int(experiment.get("stations",1000)); dur=float(experiment.get("duration",0) or 0)
    nk=len(experiment.get("kivs",[]) or [])
    gq=experiment.get("gauges",{}) or {}
    sts=[int(s)%N for s in (gq.get("stations",[]) or [])]
    tss=[float(x) for x in (gq.get("times",[]) or [])]
    nrep=int(max(40,min(160,4e5/max(dur*(nk+0.5),1.0))))
    acc={}; fe=None
    for i in range(nrep):
        ev,h=simulate(experiment,seed=777+i)
        if fe is None: fe=ev
        for st in set(sts):
            for tt in tss:
                val=h[st][0][1]
                for (tc,v) in h[st]:
                    if tc<=tt+1e-9: val=v
                    else: break
                acc[(tt,st)]=acc.get((tt,st),0.0)+val
    gout=[[tt,st,acc[(tt,st)]/nrep] for tt in tss for st in sts]
    return {"gate_events":sorted(fe,key=lambda e:(e[0],e[1],e[2])) if fe else [],"gauge":gout}
