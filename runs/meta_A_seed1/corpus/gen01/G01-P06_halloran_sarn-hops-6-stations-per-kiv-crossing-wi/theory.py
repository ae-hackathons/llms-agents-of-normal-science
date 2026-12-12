import heapq, math
C=33.07; P=0.697
_HT=[(0.0,0.0),(1.0,0.032),(2.0,0.035),(3.0,0.037),(4.0,0.039),(6.0,0.042),(8.0,0.044),(12.0,0.046),(20.0,0.047),(30.0,0.048),(40.0,0.048),(50.0,0.059),(60.0,0.071)]
def _H(n):
    if n<=0: return 0.0
    if n>=60: return min(0.20, 0.071+0.0012*(n-60))
    for (x0,y0),(x1,y1) in zip(_HT[:-1],_HT[1:]):
        if x0<=n<=x1:
            return y0+(y1-y0)*(n-x0)/(x1-x0) if x1>x0 else y0
    return 0.0
def predict(experiment):
    N=int(experiment.get("stations") or 0)
    if N<=0:
        N={"circuit":200,"cluster":12,"span":1000000,"highsarn":200}.get(experiment.get("instrument"),200)
    s=[0.0]*N
    for dep in experiment.get("sarn") or []:
        if "station" in dep:
            s[int(dep["station"])%N]+=float(dep.get("amount",0.0))
        elif "from" in dep and "to" in dep:
            amt=float(dep.get("amount",0.0))
            for i in range(int(dep["from"]),int(dep["to"])):
                s[i%N]+=amt
    total_a=sum((C+v)**(-P) for v in s)
    def transit(st):
        return ((C+s[st])**(-P))/(total_a/N)
    duration=float(experiment.get("duration") or 0.0)
    gates=set(int(g) for g in (experiment.get("gates") or []))
    gauges=experiment.get("gauges") or {}
    g_times=sorted(float(t) for t in (gauges.get("times") or []))
    g_stations=[int(x)%N for x in (gauges.get("stations") or [])]
    gauge_out=[]
    gi=0
    def snapshot(tm):
        for st in g_stations:
            gauge_out.append([float(tm),st,float(s[st])])
    while gi<len(g_times) and g_times[gi]<=0:
        snapshot(g_times[gi]); gi+=1
    events=[]; heap=[]; state=[]
    for kiv,rel in enumerate(experiment.get("kivs") or []):
        cur=int(rel["station"])%N; direction=1 if int(rel.get("direction",1))>=0 else -1
        state.append([cur,direction])
        heapq.heappush(heap,(transit(cur),kiv))
    while heap:
        t,kiv=heapq.heappop(heap)
        while gi<len(g_times) and g_times[gi]<t:
            snapshot(g_times[gi]); gi+=1
        if t>duration+1e-9:
            continue
        cur,direction=state[kiv]
        gate=cur if direction==1 else (cur-1)%N
        if gate in gates:
            events.append([t,kiv,gate,direction])
        h=_H(s[cur])
        if h>0:
            move=min(float(h), float(s[cur]))
            if move>0:
                dest=(cur+6*direction)%N
                total_a += (C+s[cur]-move)**(-P)-(C+s[cur])**(-P)
                total_a += (C+s[dest]+move)**(-P)-(C+s[dest])**(-P)
                s[cur]-=move; s[dest]+=move
        cur=(cur+direction)%N; state[kiv][0]=cur
        heapq.heappush(heap,(t+transit(cur),kiv))
    while gi<len(g_times):
        snapshot(g_times[gi]); gi+=1
    events.sort(key=lambda e:e[0])
    out={"gate_events":events}
    if g_times and g_stations:
        gauge_out.sort(key=lambda r:(r[0],r[1]))
        out["gauge"]=gauge_out
    return out
