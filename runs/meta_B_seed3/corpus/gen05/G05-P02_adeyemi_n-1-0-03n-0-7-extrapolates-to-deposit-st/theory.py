import random, math
def _phi(N):
    return (1.0+0.03*N)**-0.7
def _q(N):
    return 0.05*N/(N+1) if N>0 else 0.0
def _simulate(exp, rng):
    Nst=int(exp['stations'])
    duration=float(exp.get('duration',0))
    N=[0]*Nst
    for dep in exp.get('sarn',[]):
        if 'station' in dep:
            x=float(dep['amount']); s=int(dep['station'])%Nst
            n=int(math.floor(x))
            if rng.random() < (x-n): n+=1
            N[s]+=n
        else:
            a=int(dep['from']); b=int(dep['to']); x=float(dep['amount'])
            n0=int(math.floor(x)); frac=x-n0
            for s in range(a,b):
                n=n0+(1 if rng.random()<frac else 0)
                N[s%Nst]+=n
    sumPhi=sum(_phi(n) for n in N)
    gates_wanted=set(exp.get('gates',[]) or [])
    gate_events=[]
    kivs=[]
    for i,k in enumerate(exp.get('kivs',[])):
        s=int(k['station'])%Nst; d=int(k['direction'])
        tau=_phi(N[s])/(sumPhi/Nst)
        kivs.append({'station':s,'dir':d,'exit':tau,'carrying':False,'dep':None,'id':i,'tau':tau})
    gauges_req=exp.get('gauges') or {}
    gstations=gauges_req.get('stations',[]) or []
    gtimes=sorted(gauges_req.get('times',[]) or [])
    gauge_rows=[]
    gi=0
    def reschedule(t):
        bar=sumPhi/Nst
        for kv in kivs:
            if kv['exit']>t+1e-12:
                rem=(kv['exit']-t)/kv['tau'] if kv['tau']>0 else 0.0
                if rem<0: rem=0.0
                if rem>1: rem=1.0
                kv['tau']=_phi(N[kv['station']])/bar
                kv['exit']=t+rem*kv['tau']
    while True:
        t_next=duration+1
        for kv in kivs:
            if kv['exit']<t_next: t_next=kv['exit']
            if kv['dep'] is not None and kv['dep']<t_next: t_next=kv['dep']
        if gi<len(gtimes) and gtimes[gi]<t_next: t_next=gtimes[gi]
        if t_next>duration: break
        t=t_next
        if gi<len(gtimes) and abs(gtimes[gi]-t)<1e-12:
            gt=gtimes[gi]
            for s in gstations:
                gauge_rows.append([gt,int(s),float(N[int(s)%Nst])])
            gi+=1
            continue
        changed=False
        for kv in kivs:
            if kv['dep'] is not None and abs(kv['dep']-t)<1e-9:
                s=kv['station']
                old=N[s]; N[s]=old+1; sumPhi+=_phi(old+1)-_phi(old)
                kv['carrying']=False; kv['dep']=None; changed=True
        if changed:
            reschedule(t)
        exiting=[kv for kv in kivs if abs(kv['exit']-t)<1e-9]
        for kv in exiting:
            s=kv['station']; d=kv['dir']
            gate=(s if d==1 else s-1)%Nst
            if not gates_wanted or gate in gates_wanted:
                gate_events.append([t,kv['id'],gate,d])
            if not kv['carrying'] and N[s]>0 and rng.random()<_q(N[s]):
                old=N[s]; N[s]=old-1; sumPhi+=_phi(old-1)-_phi(old)
                kv['carrying']=True; kv['dep']=t+5.5
            ns=(s+d)%Nst; kv['station']=ns
            bar=sumPhi/Nst
            kv['tau']=_phi(N[ns])/bar
            kv['exit']=t+kv['tau']
        reschedule(t)
    return gate_events, gauge_rows
def predict(experiment):
    exp=dict(experiment)
    if 'stations' not in exp:
        exp['stations']=200
    nk=len(exp.get('kivs',[])); dur=float(exp.get('duration',0))
    work=max(1.0, nk*dur)
    if work<20000: nsim=120
    elif work<100000: nsim=50
    elif work<500000: nsim=20
    else: nsim=8
    rng=random.Random(12345)
    from collections import defaultdict
    gate_acc=defaultdict(float); gate_cnt=defaultdict(int)
    gauge_acc=defaultdict(float); gauge_cnt=defaultdict(int)
    for _ in range(nsim):
        ge,gr=_simulate(exp,rng)
        occ=defaultdict(int)
        for t,k,g,d in ge:
            key=(k,g,occ[(k,g)]); occ[(k,g)]+=1
            gate_acc[key]+=t; gate_cnt[key]+=1
        for t,s,rd in gr:
            key=(t,s); gauge_acc[key]+=rd; gauge_cnt[key]+=1
    kdir={i:int(k['direction']) for i,k in enumerate(exp.get('kivs',[]))}
    gate_events=[]
    for key,c in gate_cnt.items():
        gate_events.append([gate_acc[key]/c, key[0], key[1], kdir.get(key[0],1)])
    gate_events.sort(key=lambda r:(r[0],r[1]))
    gauge=[[t,s,gauge_acc[(t,s)]/gauge_cnt[(t,s)]] for (t,s) in sorted(gauge_acc.keys())]
    return {"gate_events":gate_events,"gauge":gauge}
