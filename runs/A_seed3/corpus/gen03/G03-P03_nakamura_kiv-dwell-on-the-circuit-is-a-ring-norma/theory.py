import math
N=200
K_TAU=0.029; M_TAU=0.72
def tau(a): return (1+K_TAU*a)**(-M_TAU)
def p_hop(a): return 0.05*a/(a+1.0) if a>0 else 0.0
def predict(exp):
    N_=exp.get("stations") or N
    amt=[0.0]*N_
    for d in exp.get("sarn",[]):
        if "station" in d: amt[d["station"]]+=d["amount"]
        else:
            for s in range(d["from"],d["to"]): amt[s]+=d["amount"]
    kivs=[{"id":i,"s":k["station"],"d":k["direction"]} for i,k in enumerate(exp["kivs"])]
    import heapq
    dur=exp.get("duration",1e9)
    gate_events=[]; pending=[]
    heap=[(0.0,i) for i in range(len(kivs))]; heapq.heapify(heap)
    def mean_tau(): return sum(tau(x) for x in amt)/N_
    while heap:
        t,i=heapq.heappop(heap)
        if t>dur: continue
        k=kivs[i]
        pending.sort()
        while pending and pending[0][0]<=t:
            tt,st,am=pending.pop(0); amt[st]+=am
        s=k["s"]
        dep=t+tau(amt[s])/mean_tau()
        p=p_hop(amt[s])
        if p>0:
            amt[s]-=p
            tgt=(s+6*k["d"])%N_
            pending.append((dep+5.0,tgt,p))
        gate=s if k["d"]==1 else (s-1)%N_
        gate_events.append([round(dep,5),i,gate,k["d"]])
        k["s"]=(s+k["d"])%N_
        heapq.heappush(heap,(dep,i))
    return {"gate_events":gate_events}
