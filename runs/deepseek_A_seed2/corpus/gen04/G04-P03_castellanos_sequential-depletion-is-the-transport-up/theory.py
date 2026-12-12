import math, heapq, random
_A=0.0297; _G=0.705; _PINF=0.0498; _DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000}
def _N(ex):
    N=ex.get("stations") or ex.get("N") or _NMAP.get(ex.get("instrument"),200)
    return int(N)
def _w(x): return (1.0+_A*max(x,0.0))**(-_G)
def _sarn(ex,N):
    s=[0]*N
    for d in ex.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=int(round(float(d["amount"])))
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=int(round(float(d["amount"])))
    return s
def predict(experiment):
    """Sequential-depletion integer transport on one shared sarn field.

    Instantaneous speed v = wbar/w(s), w=(1+0.0297 s)^-0.705, wbar = arithmetic
    mean over all N stations of the visible sarn.  Capacity one: a free kiv
    crossing the downstream gate of a station holding m units attempts pickup;
    the n_free free kivs are resolved SEQUENTIALLY, each sampling p(m)=pinf m/(m+1)
    at the CURRENT amount, and a unit is taken only if one exists, so sarn never
    goes negative.  A picked-up unit is carried DELTA=5.5 beats and deposited into
    the station then traversed.  Carried units are invisible to gauge and speed.
    """
    rng=random.Random(20240601)
    N=_N(experiment); s=_sarn(experiment,N)
    dur=float(experiment.get("duration",0.0) or 0.0)
    gset=set(int(g) for g in (experiment.get("gates",[]) or []))
    gg=experiment.get("gauges") or {}
    gtimes=sorted(set(float(t) for t in gg.get("times",[]) or []))
    gst=[int(x)%N for x in gg.get("stations",[]) or []]
    groups={}
    for ki,k in enumerate(experiment.get("kivs",[]) or []):
        key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
        groups.setdefault(key,[]).append(ki)
    ev=[]; gauge=[]
    G=[]
    for (start,d),kids in groups.items():
        G.append(dict(start=start,d=d,K=len(kids),kids=kids,phi=0.0,t=0.0,busy=0,due=[]))
    gi=0; steps=0
    while steps<2000000 and G:
        steps+=1
        wb=sum(_w(x) for x in s)/N
        cand=[]
        for gr in G:
            st=(gr["start"]+gr["d"]*int(math.floor(gr["phi"])))%N
            sp=wb/_w(s[st])
            if sp<=0: sp=1e-12
            k=int(math.floor(gr["phi"]))+1
            tg=gr["t"]+(k-gr["phi"])/sp
            td=gr["due"][0][0] if gr["due"] else 1e18
            cand.append((tg,td,sp,st))
        tn=min(min(tg,td) for tg,td,sp,st in cand)
        if gi<len(gtimes): tn=min(tn,gtimes[gi])
        if tn>dur+1e-12: break
        for j,gr in enumerate(G):
            tg,td,sp,st=cand[j]; gr["phi"]+=(tn-gr["t"])*sp; gr["t"]=tn
        if gi<len(gtimes) and gtimes[gi]<=tn+1e-12:
            for st in gst: gauge.append([gtimes[gi],st,s[st]])
            gi+=1
        for j,gr in enumerate(G):
            tg,td,sp,st=cand[j]
            if gr["due"] and td<=tn+1e-12 and td<=tg+1e-12:
                _,c=heapq.heappop(gr["due"])
                jj=int(math.floor((gr["start"]+gr["d"]*gr["phi"])%N))%N
                s[jj]+=c; gr["busy"]-=c
            if tg<=tn+1e-12:
                kk=int(round(gr["phi"]))
                strv=(gr["start"]+gr["d"]*(kk-1))%N
                gate=strv if gr["d"]==1 else (strv-1)%N
                if gate in gset:
                    for kid in gr["kids"]: ev.append([gr["t"],kid,gate,gr["d"]])
                nf=gr["K"]-gr["busy"]; nr=0; ss=s[strv]
                for _ in range(nf):
                    if ss<=0: break
                    if rng.random() < _PINF*ss/(ss+1.0):
                        ss-=1; nr+=1
                if nr>0:
                    s[strv]-=nr; gr["busy"]+=nr
                    heapq.heappush(gr["due"],(gr["t"]+_DELTA,nr))
                gr["phi"]=kk+1e-9*(1 if gr["d"]==1 else -1)
    ev.sort(key=lambda e:(e[0],e[1]))
    return {"gate_events":ev,"gauge":gauge}
