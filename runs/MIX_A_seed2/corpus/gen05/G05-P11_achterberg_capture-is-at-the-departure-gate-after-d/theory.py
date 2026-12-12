import heapq, math
K = 0.030132
P = 0.69857
C_HILL = 0.049
K_HILL = 1.0
DELAY = 5.53
def _phi(a):
    return (1.0 + K * max(a, 0.0)) ** (-P)
def _r(a):
    return C_HILL * a / (a + K_HILL) if a > 0 else 0.0
def _cap_int(m, a):
    if a <= 0 or m <= 0:
        return 0.0
    dist = {float(a): 1.0}
    for _ in range(int(m)):
        nd = {}
        for av, p in dist.items():
            if av <= 1e-12:
                nd[av] = nd.get(av, 0.0) + p
                continue
            rr = _r(av)
            nd[av] = nd.get(av, 0.0) + p * (1.0 - rr)
            nav = av - 1.0
            if nav < 0.0:
                nav = 0.0
            nd[nav] = nd.get(nav, 0.0) + p * rr
        dist = nd
    return float(a) - sum(av * p for av, p in dist.items())
def _cap_float(m, a):
    if a <= 0 or m <= 0:
        return 0.0
    m0 = int(math.floor(m))
    if abs(m-m0) < 1e-9:
        return _cap_int(m0, a)
    return _cap_int(m0, a) + (m-m0)*(_cap_int(m0+1, a)-_cap_int(m0, a))
def predict(experiment):
    n = int(experiment.get("stations", 200))
    a = [0.0]*n
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            a[int(dep["station"])%n] += float(dep["amount"])
        else:
            for s in range(int(dep["from"]), int(dep["to"])):
                a[s%n] += float(dep["amount"])
    gates = set(int(g) for g in (experiment.get("gates", []) or []))
    duration = float(experiment.get("duration", 0) or 0)
    kivs = experiment.get("kivs", []) or []
    groups = {}; order=[]
    for ki,kiv in enumerate(kivs):
        key=(int(kiv["station"])%n, int(kiv["direction"]))
        if key not in groups:
            groups[key]=[]; order.append(key)
        groups[key].append(ki)
    ent=[{"s":k[0],"d":k[1],"m":len(groups[k]),"members":groups[k],"sched":[]} for k in order]
    heap=[(0.0,i) for i in range(len(ent))]; heapq.heapify(heap)
    events=[]
    while heap:
        t,idx=heapq.heappop(heap)
        if t>=duration: continue
        e=ent[idx]; s=e["s"]; d=e["d"]; m=e["m"]
        mean_phi=sum(_phi(x) for x in a)/n
        sched=sorted(e["sched"])
        a0=a[s]; remain=[]
        for tm,amt in sched:
            if tm<=t: a0+=amt
            else: remain.append((tm,amt))
        tau0=_phi(a0)/mean_phi
        dep_tau=0.0; dep_all=0.0; still=[]
        for tm,amt in remain:
            if tm<=t+tau0:
                dep_all+=amt
                frac=(tm-t)/tau0 if tau0>0 else 0.0
                dep_tau+=amt*max(0.0,1.0-frac)
            else:
                still.append((tm,amt))
        a_end=a0+dep_all
        T=_phi(a0+dep_tau)/mean_phi if dep_tau>0 else tau0
        inflight=sum(amt for tm,amt in still)
        m_avail=max(0.0,m-inflight)
        cap=_cap_float(m_avail,a_end)
        e["sched"]=still
        if cap>1e-9:
            e["sched"].append((t+T+DELAY,cap))
        a[s]=a_end-cap
        t_new=t+T
        if t_new>duration: continue
        gate=s if d==1 else (s-1)%n
        if gate in gates:
            for ki in e["members"]:
                events.append([t_new,ki,gate,d])
        e["s"]=(s+d)%n
        heapq.heappush(heap,(t_new,idx))
    events.sort(key=lambda ev:(ev[0],ev[1]))
    return {"gate_events":events}
