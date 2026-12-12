import numpy as np, heapq
def _tau(a): return (1+0.029*a)**-0.72
def _p(a,P=0.05,K=1.0): return 0.0 if a<=0 else min(1.0,P*a/(a+K))
def _sim(N, s0, kivs, Tlist, rng, P, K):
    a=np.array(s0,float).copy()
    st=[{'s':s,'d':d,'carry':0,'drop':None} for s,d in kivs]
    h=[(0.0,i) for i in range(len(st))]; heapq.heapify(h)
    snaps={}; order=sorted(Tlist); j=0
    gate=[]
    tmax = order[-1] if order else 0
    def snap_upto(t):
        nonlocal j
        while j<len(order) and order[j]<=t:
            snaps[order[j]]=a.copy(); j+=1
    while h:
        t,i=heapq.heappop(h)
        snap_upto(t)
        if t>tmax: break
        k=st[i]; s=k['s']
        if k['carry']==0 and a[s]>0 and rng.random()<_p(a[s],P,K):
            a[s]-=1; k['carry']=1; k['drop']=(s+6*k['d'])%N
        dwell=_tau(a[s])/np.mean(_tau(a))
        tn=t+dwell; ns=(s+k['d'])%N
        g = s if k['d']==1 else (s-1)%N
        gate.append((tn,i,g,k['d']))
        if k['carry'] and k['drop']==ns:
            a[ns]+=1; k['carry']=0
        k['s']=ns
        if tn<=tmax: heapq.heappush(h,(tn,i))
    snap_upto(float('inf'))
    for T in order:
        if T not in snaps: snaps[T]=a.copy()
    return snaps, gate
def predict(experiment):
    N=experiment.get('stations',200)
    s0=np.zeros(N)
    for dep in experiment.get('sarn',[]):
        if 'station' in dep: s0[dep['station']]+=dep['amount']
        else:
            for x in range(dep['from'],dep['to']): s0[x]+=dep['amount']
    kivs=[(k['station'],k['direction']) for k in experiment.get('kivs',[])]
    gauges=experiment.get('gauges',None)
    gl=experiment.get('gates',[]) or []
    out={}
    if gauges and kivs:
        times=[float(t) for t in gauges['times']]
        stations=gauges['stations']
        R=60
        acc={(T,s):[] for T in times for s in stations}
        for rep in range(R):
            rng=np.random.default_rng(1000+rep)
            snaps,_=_sim(N,s0,kivs,times,rng,0.05,1.0)
            for T in times:
                for s in stations: acc[(T,s)].append(snaps[T][s])
        out['gauge']=[[T,s,float(np.mean(acc[(T,s)]))] for T in times for s in stations]
    ev=[]
    if gl and kivs:
        rng=np.random.default_rng(0)
        _,gate=_sim(N,s0,kivs,[float(experiment['duration'])],rng,0.0,1.0)
        gset=set(gl)
        for tn,i,g,d in gate:
            if g in gset and tn<=experiment['duration']: ev.append([round(tn,3),i+1,g,d])
    out['gate_events']=sorted(ev)
    return out
