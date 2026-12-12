import numpy as np, random
_S=np.array([0,0.5,1,1.5,2,2.5,3,3.5,4,4.5,5,5.5,6,6.5,7,7.5,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40],float)
_G=np.array([1.0,0.989784,0.978872,0.970589,0.959593,0.950121,0.940752,0.933369,0.922763,0.915314,0.906266,0.898131,0.890322,0.882871,0.874556,0.868728,0.859894,0.845659,0.831788,0.818528,0.806009,0.794323,0.781789,0.770896,0.759936,0.749595,0.739035,0.729295,0.719840,0.710525,0.701363,0.692193,0.684013,0.675727,0.667873,0.659765,0.652456,0.645217,0.637822,0.630974,0.624160,0.617385,0.610908,0.604609,0.599011,0.592715,0.587063,0.581492,0.575668],float)
P_INF=0.0504; T_C=5.504
def gval(x):
    x=float(x)
    if x<=0: return 1.0
    if x>=40: return 1.0/(1.0+0.0209048*x-7.9024e-5*x*x+4.2696e-7*x**3)
    return float(np.interp(x,_S,_G))
def gvec(a):
    a=np.asarray(a,float); out=np.interp(np.clip(a,0,40),_S,_G); big=a>=40
    if np.any(big):
        x=a[big]; out[big]=1.0/(1.0+0.0209048*x-7.9024e-5*x*x+4.2696e-7*x**3)
    return out
def _N(exp,stations):
    if stations is not None: return int(stations)
    if exp.get('stations') is not None: return int(exp['stations'])
    return int({'span':1000000,'circuit':200,'cluster':12,'slow100':100,'deep100':100}.get(exp.get('instrument'),200))
def one(exp,N,pinf,rng):
    sarn=np.zeros(N,float)
    for dep in exp.get('sarn') or []:
        a=float(dep['amount'])
        if dep.get('station') is not None: sarn[int(dep['station'])%N]+=a
        else:
            for st in range(int(dep['from']),int(dep['to'])): sarn[st%N]+=a
    kivs=exp.get('kivs') or []; K=len(kivs)
    pos=np.array([int(k['station'])%N for k in kivs]); dr=np.array([1 if int(k['direction'])==1 else -1 for k in kivs])
    prog=np.zeros(K); carry=np.zeros(K,bool); rt=np.full(K,np.inf)
    dur=float(exp.get('duration',0.0)); gq=exp.get('gauges') or {}
    qs=[int(s)%N for s in gq.get('stations',[])]; qt=[float(t) for t in gq.get('times',[])]
    qlist=sorted(set(qt)); snaps={t:{} for t in qlist}; qi=0
    def snap(tt):
        nonlocal qi
        while qi<len(qlist) and qlist[qi]<=tt+1e-9:
            T=qlist[qi]
            for s in qs: snaps[T][s]=float(sarn[s])
            qi+=1
    snap(0.0); sumg=float(np.sum(gvec(sarn))); t=0.0; it=0; ge=[]
    gates=exp.get('gates'); gset=set(int(x)%N for x in gates) if gates else None
    while it<400000:
        it+=1
        gg=gvec(sarn[pos]); rate=sumg/(N*gg); tdep=t+(1.0-prog)/rate
        nxt=float(np.min(tdep))
        if np.any(np.isfinite(rt)): nxt=min(nxt,float(np.min(rt)))
        if qi<len(qlist): nxt=min(nxt,qlist[qi])
        if nxt>dur:
            prog=prog+rate*(dur-t); t=dur; break
        dt=nxt-t
        if dt>0: prog=prog+rate*dt
        t=nxt
        due=(rt<=t+1e-12)&carry
        if np.any(due):
            for i in np.nonzero(due)[0]:
                s=pos[i]; old=sarn[s]; sarn[s]=old+1.0; sumg+=gval(old+1)-gval(old); carry[i]=False; rt[i]=np.inf
        snap(t)
        dep=np.nonzero(tdep<=nxt+1e-9)[0]
        for i in dep:
            s=pos[i]; d=dr[i]; gate=s if d==1 else (s-1)%N
            if gset is None or gate in gset: ge.append([float(t),int(i),int(gate),int(d)])
            if not carry[i]:
                n=sarn[s]
                if n>1e-12 and rng.random()<pinf*n/(n+1.0):
                    sarn[s]=n-1.0; sumg+=gval(n-1)-gval(n); carry[i]=True; rt[i]=t+T_C
            pos[i]=(s+d)%N; prog[i]=0.0
    snap(dur+1.0); return snaps,ge
def predict(experiment, stations=None):
    N=_N(experiment,stations); gq=experiment.get('gauges') or {}
    qs=[int(s)%N for s in gq.get('stations',[])]; qt=[float(t) for t in gq.get('times',[])]
    acc={(t,s):0.0 for t in qt for s in qs}; NR=20; first=None
    for k in range(NR):
        sn,ge=one(experiment,N,P_INF,random.Random(7001+k*131))
        if first is None: first=ge
        for t in qt:
            for s in qs: acc[(t,s)]+=sn[t][s]
    gauge=[[t,s,acc[(t,s)]/NR] for s in qs for t in qt]
    first=sorted(first,key=lambda e:(e[0],e[1],e[2])) if first else []
    return {"gate_events":first,"gauge":gauge}
