import math, random
_A=0.0297; _G=0.705; _PINF=0.0498; _DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000}
def _w(x):
    x=max(float(x),0.0); return (1.0+_A*x)**(-_G)
def _p(x):
    return 0.0 if x<1.0 else _PINF*x/(x+1.0)
def predict(experiment):
    """Sequential-depletion integer transport with one shared sarn field.
    Instantaneous speed v=wbar/w(s); capacity one; 5.5-beat carriage; carried
    units invisible to the gauge and to w(s), wbar. Gate records and
    time-resolved gauge readings are returned noise-free."""
    rng=random.Random(12345)
    N=experiment.get("stations") or experiment.get("N") or _NMAP.get(experiment.get("instrument"),200)
    N=int(N); s=[0]*N
    for d in experiment.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=int(round(float(d["amount"])))
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=int(round(float(d["amount"])))
    dur=float(experiment.get("duration",0.0) or 0.0)
    gset=set(int(g) for g in (experiment.get("gates",[]) or []))
    gg=experiment.get("gauges") or {}
    gtimes=sorted(set(float(x) for x in (gg.get("times",[]) or [])))
    gstats=[int(x)%N for x in (gg.get("stations",[]) or [])]
    gi=0
    groups={}
    for ki,k in enumerate(experiment.get("kivs",[]) or []):
        key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
        groups.setdefault(key,[]).append(ki)
    G=[]
    for (start,d),kids in groups.items():
        G.append(dict(start=start,d=d,K=len(kids),kids=kids,phi=0.0,t=0.0,co=[]))
    ev=[]; gauge=[]; steps=0
    def trav(start,d,ph):
        return (start + d*int(math.floor(ph+1e-12)))%N if d==1 else (start + d*int(math.ceil(ph-1e-12)))%N
    while steps<3000000 and G:
        steps+=1
        wb=sum(_w(x) for x in s)/N
        tnext=1e18; info=[]
        for gr in G:
            if gr["d"]==1: j=(gr["start"]+int(math.floor(gr["phi"]+1e-12)))%N
            else: j=(gr["start"]+int(math.ceil(gr["phi"]-1e-12)))%N
            v=wb/_w(s[j]) if _w(s[j])>0 else 1e12
            if gr["d"]==1: k=int(math.floor(gr["phi"]+1e-12))+1
            else: k=int(math.ceil(gr["phi"]-1e-12))-1
            tg=gr["t"]+abs(k-gr["phi"])/v
            td=min([c[1] for c in gr["co"]],default=1e18)
            info.append((tg,td,j,v,k)); tnext=min(tnext,tg,td)
        if gi<len(gtimes): tnext=min(tnext,gtimes[gi],dur+1e-12)
        if tnext>dur+1e-12: break
        for gidx,gr in enumerate(G):
            tg,td,j,v,k=info[gidx]; dt=tnext-gr["t"]
            gr["phi"]+=dt*v
            for c in gr["co"]: c[0]+=dt*v
            gr["t"]=tnext
        while gi<len(gtimes) and gtimes[gi]<=tnext+1e-12:
            for st in gstats: gauge.append([gtimes[gi],st,s[st]])
            gi+=1
        for gr in G:
            new=[]
            for c in gr["co"]:
                if c[1]<=tnext+1e-12:
                    s[trav(gr["start"],gr["d"],c[0])]+=c[2]
                else: new.append(c)
            gr["co"]=new
        for gidx,gr in enumerate(G):
            tg,td,j,v,k=info[gidx]
            if tg<=tnext+1e-12:
                if gr["d"]==1: gate=(gr["start"]+k-1)%N; src=(gr["start"]+k-1)%N
                else: gate=(gr["start"]+k-1)%N; src=(gr["start"]+k)%N
                if gate in gset:
                    for kid in gr["kids"]: ev.append([gr["t"],kid,gate,gr["d"]])
                free=gr["K"]-sum(c[2] for c in gr["co"])
                ss=s[src]; nr=0
                while free>0 and ss>0:
                    pp=_p(ss)
                    if pp<=0: break
                    if rng.random()<pp: nr+=1; ss-=1; free-=1
                    else: free-=1
                if nr>0:
                    s[src]-=nr
                    gr["co"].append([gr["phi"]+1e-9, gr["t"]+_DELTA, nr])
                gr["phi"]=float(k)+1e-9
    ev.sort(key=lambda e:(e[0],e[1]))
    gauge.sort(key=lambda e:(e[0],e[1]))
    return {"gate_events":ev,"gauge":gauge}
