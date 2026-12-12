import numpy as np, heapq, random

# Bare, circuit-mean-corrected hop-time table (mfun) from G01-P03/G01-P04/G02-P01.
_A=[0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M=[1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,
    0.859927,0.84572,0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,
    0.637998,0.575776,0.526500,0.486338]
def mfun(a):
    a=float(a)
    if a<=0: return 1.0
    if a>=60: return _M[-1]*((1+3*a/100)/1.8)**(-0.7)
    i=int(np.searchsorted(_A,a,side='right'))-1
    if i<0: return 1.0
    x0,x1=_A[i],_A[i+1]; y0,y1=_M[i],_M[i+1]
    return y0+(y1-y0)*(a-x0)/(x1-x0)

# Preferred minimal per-visit transfer law fitted to 43 clean source histories
# (rational form, chi2/dof=0.81). A stretched form fits equally well.
A_P, B_P = 0.0491, 1.0617
def pfun(s):
    s = max(float(s), 0.0)
    return A_P * s / (s + B_P)

def _one(experiment, seed):
    rng=random.Random(seed)
    N=int(experiment.get("station_count", experiment.get("stations", 1000000)))
    sig={}
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s=int(dep["station"])%N; sig[s]=sig.get(s,0)+float(dep["amount"])
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                ss=s%N; sig[ss]=sig.get(ss,0)+float(dep["amount"])
    Atot=sum(mfun(v)-1.0 for v in sig.values())
    gates=set(int(g)%N for g in (experiment.get("gates", []) or []))
    dur=float(experiment.get("duration", 0) or 0)
    gq=experiment.get("gauges", {}) or {}
    gst=set(int(s)%N for s in (gq.get("stations", []) or []))
    hist={s:[(0.0, sig.get(s,0.0))] for s in gst}
    events=[]; heap=[]
    for k, kv in enumerate(experiment.get("kivs", []) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])==1 else -1
        heapq.heappush(heap,(mfun(sig.get(s,0.0))/(1.0+Atot/N), k, s, d))
    while heap:
        t,k,s,d=heapq.heappop(heap)
        if t>dur+1e-9: continue
        g=s%N if d==1 else (s-1)%N
        if g in gates: events.append([float(t), k, g, int(d)])
        old=sig.get(s,0.0)
        if old>0 and rng.random()<pfun(old):
            dest=(s+6*d)%N
            Atot-=mfun(old)-1.0; ns=old-1.0
            if ns<1e-9: sig.pop(s,None); ns=0.0
            else: sig[s]=ns
            Atot+=mfun(ns)-1.0
            od=sig.get(dest,0.0); Atot-=mfun(od)-1.0
            sig[dest]=od+1.0; Atot+=mfun(od+1.0)-1.0
            for st in (s,dest):
                if st in gst: hist[st].append((t, sig.get(st,0.0)))
        s2=(s+d)%N
        heapq.heappush(heap,(t+mfun(sig.get(s2,0.0))/(1.0+Atot/N), k, s2, d))
    return events, hist

def predict(experiment):
    N=int(experiment.get("station_count", experiment.get("stations", 1000000)))
    dur=float(experiment.get("duration", 0) or 0)
    nkiv=len(experiment.get("kivs", []) or [])
    gq=experiment.get("gauges", {}) or {}
    sts=[int(s)%N for s in (gq.get("stations", []) or [])]
    tss=[float(x) for x in (gq.get("times", []) or [])]
    Nmc=int(max(40, min(200, 4.0e5/max(dur*(nkiv+0.5), 1.0))))
    acc=dict(((tt,st),0.0) for tt in tss for st in sts); fe=None
    for i in range(Nmc):
        ev,hist=_one(experiment, 777+i)
        if fe is None: fe=ev
        for st in set(sts):
            h=hist[st]
            for tt in tss:
                val=h[0][1]
                for (tc,v) in h:
                    if tc<=tt+1e-9: val=v
                    else: break
                acc[(tt,st)]+=val
    gout=[[tt, st, acc[(tt,st)]/Nmc] for tt in tss for st in sts]
    if fe: fe=sorted(fe, key=lambda e:(e[0],e[1],e[2]))
    return {"gate_events": fe if fe else [], "gauge": gout}
