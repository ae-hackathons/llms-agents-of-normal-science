import math
TAU=[1.00011,0.97933,0.95992,0.94143,0.92379,0.90633,0.89069,0.87462,0.85949,0.84547,0.83206,0.81891,0.80619,0.79358,0.78185,0.77100,0.75878,0.74894,0.73921,0.73010,0.71966,0.70835,0.69921,0.69239,0.68515,0.67568,0.66895,0.65897,0.65289,0.64404,0.63781]
def _tau(x):
    if x<=0:
        return TAU[0]
    if x>=30:
        return TAU[30]
    lo=int(math.floor(x)); f=x-lo
    if f==0:
        return TAU[lo]
    return (1-f)*TAU[lo]+f*TAU[lo+1]
def predict(experiment):
    exp=experiment or {}
    N=int(exp.get('stations') or 1000000)
    if N<=0:
        N=1000000
    sarn={}
    for e in exp.get('sarn') or []:
        amt=float(e.get('amount',0))
        if 'station' in e:
            s=int(e['station'])%N
            sarn[s]=sarn.get(s,0.0)+amt
        elif 'from' in e:
            a=int(e['from']); b=int(e['to'])
            rng=range(a,b) if b>a else list(range(a,N))+list(range(0,b))
            for s in rng:
                s=s%N
                sarn[s]=sarn.get(s,0.0)+amt
    gates=set(int(g)%N for g in (exp.get('gates') or []))
    duration=float(exp.get('duration') or 0)
    events=[]
    for ki,k in enumerate(exp.get('kivs') or []):
        cur=int(k['station'])%N; d=int(k['direction']); t=0.0
        for _ in range(2000000):
            t+=_tau(sarn.get(cur,0.0))
            if t>duration+1e-9:
                break
            gate=(cur if d==1 else cur-1)%N
            if gate in gates:
                events.append([t,ki,gate,d])
            cur=(cur+d)%N
    events.sort(key=lambda r:(r[0],r[1]))
    gauge=[]
    g=exp.get('gauges') or {}
    for tm in g.get('times') or []:
        for st in g.get('stations') or []:
            gauge.append([float(tm),int(st),float(sarn.get(int(st)%N,0.0))])
    return {'gate_events':events,'gauge':gauge}
