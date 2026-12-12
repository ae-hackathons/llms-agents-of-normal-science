import math
_A=0.0297; _G=0.705; _PINF=0.0498; _DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000}
def _N(ex):
    N=ex.get("stations")
    if N is None: N=ex.get("N")
    if N is None: N=_NMAP.get(ex.get("instrument"),200)
    return int(N)
def _w(x):
    x=max(float(x),0.0); return (1.0+_A*x)**(-_G)
def _p(x):
    return 0.0 if x<1.0 else _PINF*x/(x+1.0)

def predict(experiment):
    """Sequential-depletion transport with an instantaneous-speed field.

    One shared integer sarn field. At every gate crossing the n_free kivs
    attempt pickup one at a time in random order; each trial uses p(s) with the
    CURRENT amount and a unit is taken only if one remains, so sarn can never
    go negative. The corpus simulators instead draw Binomial(n_free,p(s)) at
    the pre-crossing amount, over-draining a sparse deposit trail. Carried
    units are invisible to the gauge and to w(s) and wbar. A unit picked up at
    the downstream gate is deposited DELTA=5.5 beats later into the station
    then traversed.
    """
    import random
    rng=random.Random(12345)
    N=_N(experiment); s=[0]*N
    for d in experiment.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=int(round(float(d["amount"])))
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=int(round(float(d["amount"])))
    dur=float(experiment.get("duration",0.0) or 0.0)
    gset=set(int(g) for g in (experiment.get("gates",[]) or []))
    groups={}
    for ki,k in enumerate(experiment.get("kivs",[]) or []):
        key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
        groups.setdefault(key,[]).append(ki)
    G=[]
    for (start,d),kids in groups.items():
        G.append(dict(start=start,d=d,K=len(kids),kids=kids,phi=0.0,t=0.0,busy=0,co=[]))
    ev=[]; steps=0
    while steps<2000000 and G:
        steps+=1
        wb=sum(_w(s[i]) for i in range(N))/N
        tnext=1e18; info=[]
        for gr in G:
            j=(gr["start"]+gr["d"]*int(math.floor(gr["phi"])))%N
            wj=_w(s[j]); v=wb/wj if wj>0 else 1e12
            k=int(math.floor(gr["phi"]))+1
            tg=gr["t"]+(k-gr["phi"])/v
            td=min([c[1] for c in gr["co"]],default=1e18)
            info.append((tg,td,j,v)); tnext=min(tnext,tg,td)
        if tnext>dur+1e-12: break
        for gi,gr in enumerate(G):
            tg,td,j,v=info[gi]; dt=tnext-gr["t"]
            gr["phi"]+=dt*v
            for c in gr["co"]: c[0]+=dt*v
            gr["t"]=tnext
        for gr in G:
            new=[]
            for c in gr["co"]:
                if c[1]<=tnext+1e-12:
                    jj=(gr["start"]+gr["d"]*int(math.floor(c[0])))%N
                    s[jj]+=c[2]; gr["busy"]-=c[2]
                else: new.append(c)
            gr["co"]=new
        for gi,gr in enumerate(G):
            tg,td,j,v=info[gi]
            if tg<=tnext+1e-12:
                kk=int(round(gr["phi"])); strv=(gr["start"]+gr["d"]*(kk-1))%N
                gate=strv if gr["d"]==1 else (strv-1)%N
                if gate in gset:
                    for kid in gr["kids"]: ev.append([gr["t"],kid,gate,gr["d"]])
                nr=0; trials=gr["K"]-gr["busy"]; ss=s[strv]
                while trials>0 and ss>0:
                    prob=_p(ss)
                    if prob<=0: break
                    u=rng.random()
                    fail=int(math.log(max(u,1e-300))/math.log(max(1.0-prob,1e-300)))
                    if fail<trials: trials-=fail+1; ss-=1; nr+=1
                    else: break
                if nr>0:
                    s[strv]-=nr; gr["busy"]+=nr
                    gr["co"].append([gr["phi"]+1e-9, gr["t"]+_DELTA, nr])
                gr["phi"]=kk+1e-9
    ev.sort(key=lambda e:(e[0],e[1]))
    gauge=[]
    gg=experiment.get("gauges") or {}
    for t in sorted(set(float(x) for x in gg.get("times",[]) or [])):
        for st in gg.get("stations",[]) or []: gauge.append([t,int(st)%N,s[int(st)%N]])
    return {"gate_events":ev,"gauge":gauge}
