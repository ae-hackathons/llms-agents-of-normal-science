import numpy as np, heapq

C_LAW, K_LAW, NSIM = 0.046, 0.5, 60

def _f(a):
    return 0.861*a/(a+41.2)

def _p(a):
    return 0.0 if a<=0 else min(0.999, C_LAW*a/(a+K_LAW))

def _sim(N, sarn, kivs, gates, gauge_times, gauge_stations, duration, rng, dirs_relay=6):
    pile = np.zeros(N)
    changes = []
    for dep in sarn:
        if 'from' in dep:
            for s in range(dep['from'], dep['to']):
                pile[s]+=dep['amount']; changes.append((0.0,s,dep['amount']))
        else:
            pile[dep['station']]+=dep['amount']; changes.append((0.0,dep['station'],dep['amount']))
    nk=len(kivs)
    state=[None]*nk
    carried=[[] for _ in range(nk)]
    gate_ev=[]
    heap=[]
    for i,kv in enumerate(kivs):
        state[i]=kv['station']%N
        heapq.heappush(heap,(0.0,i))
    rng_u=rng.random
    while heap:
        t,i=heapq.heappop(heap)
        if t>duration: break
        x=state[i]; d=kivs[i]['direction']
        if carried[i]:
            keep=[]
            for dest in carried[i]:
                if dest==x:
                    pile[x]+=1; changes.append((t,x,1.0))
                else: keep.append(dest)
            carried[i]=keep
        a=pile[x]
        if a>0:
            cross=1.0-_f(a)
        else:
            loaded=np.count_nonzero(pile)
            F=float(np.sum(_f(pile[pile>0])))
            cross=1.0+F/max(N-loaded,1)
        if a>0 and rng_u()<_p(a):
            pile[x]-=1; changes.append((t,x,-1.0))
            carried[i].append((x+d*dirs_relay)%N)
        tout=t+cross
        g = x if d==1 else (x-1)%N
        gate_ev.append((tout,i,g,d))
        state[i]=(x+d)%N
        heapq.heappush(heap,(tout,i))
    gauge=[]
    for s in gauge_stations:
        for tg in gauge_times:
            v=sum(dl for (tc,ss,dl) in changes if ss==s and tc<=tg)
            gauge.append((tg,s,v))
    return gate_ev, gauge

def predict(experiment):
    N = experiment.get('stations', 200)
    sarn = experiment.get('sarn', [])
    kivs = experiment.get('kivs', [])
    gates = experiment.get('gates', [])
    gg = experiment.get('gauges') or {}
    gst = gg.get('stations', []); gtm = gg.get('times', [])
    dur = experiment.get('duration', 200.0)
    rng = np.random.default_rng(1)
    acc = {}
    gacc = {}
    for m in range(NSIM):
        ev, gauge = _sim(N, sarn, kivs, gates, gtm, gst, dur, rng)
        for t,i,g,d in ev:
            if g in gates:
                acc.setdefault((i,g,d),[]).append(t)
        for tg,s,v in gauge:
            gacc.setdefault((tg,s),[]).append(v)
    gate_events=[[float(np.mean(v)), i, g, d] for (i,g,d),v in acc.items()]
    gate_events.sort(key=lambda r:r[0])
    gauge_out=[[tg,s,float(np.mean(v))] for (tg,s),v in sorted(gacc.items())]
    return {"gate_events": gate_events, "gauge": gauge_out}
