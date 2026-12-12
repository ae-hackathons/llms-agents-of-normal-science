import numpy as np, heapq, collections
_A=0.0297; _G=0.705; _PINF=0.0498; _DELTA=5.5
_NMAP={"tiny4":4,"tiny6":6,"cluster":12,"ring12mid":12,"ring12hi":12,
       "circuit":200,"ext":2000,"span":1000000,"ring40":40,"sarn60":40,"hopring":40,
       "ringn4hi":4,"ringn5exact":5,"ringn7onset":7,"ringn7lo":7,"ringn8lo":8}
def _w(x):
    x=np.maximum(np.asarray(x,dtype=float),0.0); return (1.0+_A*x)**(-_G)
def _p(x): return 0.0 if x<1 else _PINF*float(x)/(float(x)+1.0)
def _N(ex):
    if ex.get("stations"): return int(ex["stations"])
    return int(_NMAP.get(ex.get("instrument"),12))
def _realize(ex,N,rng):
    s=collections.defaultdict(int)
    for d in ex.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=int(round(float(d["amount"])))
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=int(round(float(d["amount"])))
    sumw=float(N)+sum(_w(v)-1.0 for v in s.values() if v!=0)
    dur=float(ex.get("duration",0.0) or 0.0)
    gset=set(int(g) for g in (ex.get("gates",[]) or []))
    gg=ex.get("gauges") or {}
    gtimes=sorted(set(float(x) for x in (gg.get("times",[]) or [])))
    gst=[int(x)%N for x in (gg.get("stations",[]) or [])]
    groups={}
    for ki,k in enumerate(ex.get("kivs",[]) or []):
        key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
        groups.setdefault(key,[]).append(ki)
    G=[]
    for (st,dd),kids in groups.items():
        G.append(dict(k=st%N,d=dd,K=len(kids),kids=kids,f=0.0,due=[]))
    rng.shuffle(G)
    ev=[]; gaurec=[]; t=0.0; gi=0; steps=0
    while steps<3000000:
        steps+=1
        wb=sumw/float(N); tg_all=1e18; td_all=1e18
        for gr in G:
            wl=_w(s[gr["k"]]); v=wb/wl if wl>0 else 1e12
            gr["_v"]=v; tg=t+(1.0-gr["f"])/v; gr["_tg"]=tg
            if tg<tg_all: tg_all=tg
            if gr["due"] and gr["due"][0][0]<td_all: td_all=gr["due"][0][0]
        tn=min(tg_all,td_all)
        if gi<len(gtimes): tn=min(tn,gtimes[gi])
        if tn>dur+1e-12: break
        dt=tn-t
        for gr in G: gr["f"]+=gr["_v"]*dt
        t=tn
        if gi<len(gtimes) and gtimes[gi]<=t+1e-12:
            for st in gst: gaurec.append([gtimes[gi],st,int(s[st])])
            gi+=1; continue
        if td_all<=t+1e-12:
            for gr in G:
                while gr["due"] and gr["due"][0][0]<=t+1e-12:
                    tt,c=heapq.heappop(gr["due"])
                    old=s[gr["k"]]; s[gr["k"]]+=c; sumw+=_w(s[gr["k"]])-_w(old)
            continue
        for gr in G:
            if gr["_tg"]<=t+1e-12:
                k=gr["k"]; d=gr["d"]; gate=k if d>0 else (k-1)%N
                if gate in gset:
                    for kid in gr["kids"]: ev.append([t,kid,gate,d])
                ss=int(s[k]); nf=gr["K"]-sum(c for _,c in gr["due"]); r=0
                while nf>0 and ss>0:
                    if rng.random()<_p(ss): ss-=1; r+=1
                    nf-=1
                if r>0:
                    old=s[k]; s[k]-=r; sumw+=_w(s[k])-_w(old)
                    heapq.heappush(gr["due"],(t+_DELTA,r))
                gr["k"]=(k+d)%N; gr["f"]=0.0
    return ev,gaurec
def predict(experiment):
    ex=experiment; N=_N(ex)
    NR=int(ex.get("_nreal",60))
    rng=np.random.default_rng(int(ex.get("_seed",20240601)))
    alle=[_realize(ex,N,rng) for _ in range(NR)]
    byk=collections.defaultdict(list)
    for e,g in alle:
        dd=collections.defaultdict(list)
        for (t,kid,gg,d) in e: dd[kid].append((t,gg,d))
        for kid,lst in dd.items():
            lst.sort()
            for i,v in enumerate(lst): byk[(kid,i)].append(v)
    out=[]
    for (kid,i),vals in byk.items():
        out.append([float(np.mean([v[0] for v in vals])),kid,vals[0][1],vals[0][2]])
    out.sort(key=lambda z:(z[0],z[1]))
    keys=set()
    for e,g in alle: keys.update((r[0],r[1]) for r in g)
    gauge=[]
    for (tt,st) in sorted(keys):
        vals=[r[2] for e,g in alle for r in g if r[0]==tt and r[1]==st]
        if vals: gauge.append([float(tt),int(st),float(np.mean(vals))])
    return {"gate_events":out,"gauge":gauge}
