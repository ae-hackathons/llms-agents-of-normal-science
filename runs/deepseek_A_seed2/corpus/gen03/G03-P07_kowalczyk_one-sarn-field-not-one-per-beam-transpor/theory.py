import math, heapq
_A=0.0297; _GAMMA=0.705; _PINF=0.0498; _DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000}

def _N(ex):
    N=ex.get("stations",None)
    if N is None: N=ex.get("N",None)
    if N is None: N=_NMAP.get(ex.get("instrument"),200)
    return int(N)

def _w(v):
    return (1.0+_A*max(v,0.0))**(-_GAMMA)

def _p(v):
    return 0.0 if v<1.0 else _PINF*v/(v+1.0)

def _sarn(ex,N):
    s=[0.0]*N
    for d in ex.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=float(d["amount"])
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=float(d["amount"])
    return s

def predict(experiment):
    """One shared sarn field evolved by all kiv groups together.

    Instantaneous local speed v = wbar/w(s), w=(1+0.0297 s)^-0.705, wbar the
    mean of w over all N stations of the visible sarn.  Capacity one: a free
    kiv crossing the downstream gate of a station holding s removes one unit
    with p(s)=0.0498 s/(s+1) (mean field), carries it _DELTA beats, deposits it
    into the station it is traversing, then frees.  Carried units are invisible
    to speed and gauge.  Because there is ONE shared array, transport by any
    group retimes every other group (global wbar and local deposits), unlike the
    per-group simulators of G03-P04/G03-P05.
    """
    try:
        N=_N(experiment)
        s=_sarn(experiment,N)
        try: dur=float(experiment.get("duration",0.0))
        except Exception: dur=0.0
        gset=set(int(g) for g in (experiment.get("gates",[]) or [])) or None
        kivs=experiment.get("kivs",[]) or []
        groups={}
        for ki,k in enumerate(kivs):
            key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
            groups.setdefault(key,[]).append(ki)
        gg=experiment.get("gauges") or {}
        gt=sorted(set(float(t) for t in gg.get("times",[]) or [])) if gg else []
        gs=[int(x)%N for x in gg.get("stations",[]) or []] if gg else []
        gi=0; events=[]; gauge_rows=[]
        if not groups:
            for t in gt:
                for st in gs: gauge_rows.append([t,st,s[st]])
            return {"gate_events":[],"gauge":sorted(gauge_rows)}
        G=[]
        for (start,d),kids in groups.items():
            G.append(dict(start=start,d=d,kids=kids,K=len(kids),
                          phi=0.0,t=0.0,busy=0.0,due=[]))
        def wbar(): return sum(_w(v) for v in s)/len(s)
        steps=0
        while steps<3000000:
            steps+=1
            wb=wbar(); cand=[]
            for gr in G:
                d=gr["d"]; start=gr["start"]
                st=(start+d*int(math.floor(gr["phi"])))%N
                v=wb/_w(s[st])
                if v<=0: v=1e-12
                k=int(math.floor(gr["phi"]))+1
                tg=gr["t"]+(k-gr["phi"])/v
                td=gr["due"][0][0] if gr["due"] else 1e18
                cand.append((tg,td,v,st))
            tnext=min(min(tg,td) for (tg,td,v,st) in cand)
            if gi<len(gt): tnext=min(tnext,gt[gi])
            if tnext>dur+1e-12: break
            for j,gr in enumerate(G):
                tg,td,v,st=cand[j]
                gr["phi"]+=(tnext-gr["t"])*v
                gr["t"]=tnext
            if gi<len(gt) and gt[gi]<=tnext+1e-12:
                tt=gt[gi]
                for st in gs: gauge_rows.append([tt,st,s[st]])
                gi+=1
            for j,gr in enumerate(G):
                tg,td,v,st=cand[j]
                d=gr["d"]; start=gr["start"]
                if gr["due"] and td<=tnext+1e-12 and td<=tg+1e-12:
                    c=heapq.heappop(gr["due"])[1]
                    jj=int(math.floor(start+d*gr["phi"]))%N
                    s[jj]+=c; gr["busy"]-=c
                    cand[j]=(tg,(gr["due"][0][0] if gr["due"] else 1e18),v,st)
                if tg<=tnext+1e-12:
                    kk=int(round(gr["phi"]))
                    strv=(start+d*(kk-1))%N
                    gate=strv if d==1 else (strv-1)%N
                    if gset is None or gate in gset:
                        for kid in gr["kids"]:
                            events.append([gr["t"],kid,gate,d])
                    nf=gr["K"]-gr["busy"]; ps=_p(s[strv])
                    if ps>0 and nf>0:
                        nr=nf*ps
                        if nr>1e-12:
                            s[strv]-=nr; gr["busy"]+=nr
                            heapq.heappush(gr["due"],(gr["t"]+_DELTA,nr))
                    gr["phi"]=kk+1e-9
        events.sort(key=lambda e:(e[0],e[1]))
        return {"gate_events":events,"gauge":gauge_rows}
    except Exception:
        return {"gate_events":[],"gauge":[]}
