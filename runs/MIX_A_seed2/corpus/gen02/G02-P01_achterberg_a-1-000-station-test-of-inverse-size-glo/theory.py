K=0.030132
P=0.69857

def predict(experiment):
    n=int(experiment['stations'])
    a=[0.0]*n
    for dep in experiment.get('sarn',[]) or []:
        if 'station' in dep:
            a[int(dep['station'])%n]+=float(dep['amount'])
        else:
            lo,hi=int(dep['from']),int(dep['to'])
            for s in range(lo,hi):
                a[s%n]+=float(dep['amount'])
    phi=[(1.0+K*x)**(-P) for x in a]
    mean=sum(phi)/n
    tau=[x/mean for x in phi]
    gates=set(int(g) for g in (experiment.get('gates',[]) or []))
    duration=float(experiment.get('duration',0) or 0)
    events=[]
    for ki,kiv in enumerate(experiment.get('kivs',[]) or []):
        s=int(kiv['station'])%n
        d=int(kiv['direction'])
        t=0.0
        while True:
            t+=tau[s]
            if t>duration: break
            gate=s if d==1 else (s-1)%n
            if gate in gates: events.append([t,ki,gate,d])
            s=(s+d)%n
    events.sort(key=lambda e:(e[0],e[1]))
    return {'gate_events':events}
