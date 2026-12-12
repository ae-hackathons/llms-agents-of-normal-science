import numpy as np, math, heapq
_A=0.0297;_G=0.705;_PINF=0.0498;_DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000,"ring40":40}
def _w(x):
    x=float(x); return (1.0+_A*(x if x>0 else 0.0))**(-_G)
def _p(x): return 0.0 if x<1 else _PINF*float(x)/(float(x)+1.0)
def _N(ex):
    if ex.get("stations"): return int(ex["stations"])
    return int(_NMAP.get(ex.get("instrument"),200))
def _realize(ex,N,rng):
    s=np.zeros(N,dtype=np.int64)
    for d in ex.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=int(round(float(d["amount"])))
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=int(round(float(d["amount"])))
    sumw=float(np.sum(np.power(1.0+_A*np.maximum(s.astype(float),0.0),-_G)))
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
    rng.shuffle(G)   # average over the arbitrary resolution order of simultaneous opposite-direction pickups
    ev=[]; gaugerec=[]; t=0.0; gi=0
    while True:
        wb=sumw/float(N); tg_all=1e18; td_all=1e18
        for gr in G:
            wl=_w(s[gr["k"]]); v=wb/wl if wl>0 else 1e12
            tg=t+(1.0-gr["f"])/v
            tdd=gr["due"][0][0] if gr["due"] else 1e18
            gr["_v"]=v; gr["_tg"]=tg
            if tg<tg_all: tg_all=tg
            if tdd<td_all: td_all=tdd
        tn=min(tg_all,td_all)
        if gi<len(gtimes): tn=min(tn,gtimes[gi])
        if tn>dur+1e-12: break
        dt=tn-t
        for gr in G: gr["f"]+=gr["_v"]*dt
        t=tn
        if gi<len(gtimes) and gtimes[gi]<=t+1e-12:
            for st in gst: gaugerec.append([gtimes[gi],st,int(s[st])])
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
                src=k; ss=int(s[src]); nf=gr["K"]-sum(c for _,c in gr["due"]); r=0
                while nf>0 and ss>0:
                    if rng.random()<_p(ss): ss-=1; r+=1
                    nf-=1
                if r>0:
                    old=s[src]; s[src]-=r; sumw+=_w(s[src])-_w(old)
                    heapq.heappush(gr["due"],(t+_DELTA,r))
                gr["k"]=(k+d)%N; gr["f"]=0.0
    return ev,gaugerec
def predict(experiment):
    ex=experiment; N=_N(ex)
    NR=int(ex.get("_nreal",48))
    rng=np.random.default_rng(20240601)
    alle=[]; allg=[]
    for _ in range(NR):
        e,g=_realize(ex,N,rng); alle.append(e); allg.append(g)
    from collections import defaultdict
    byk=defaultdict(list)
    for e in alle:
        dd=defaultdict(list)
        for (t,kid,g,d) in e: dd[kid].append((t,g,d))
        for kid in dd: dd[kid].sort()
        for kid,lst in dd.items(): byk[kid].append(lst)
    out=[]
    for kid,lst in byk.items():
        m=max(len(x) for x in lst)
        for i in range(m):
            vals=[x[i] for x in lst if i<len(x)]
            out.append([float(np.mean([v[0] for v in vals])),kid,vals[0][1],vals[0][2]])
    out.sort(key=lambda z:(z[0],z[1]))
    gauge=[]; keys=set()
    for g in allg: keys.update((r[0],r[1]) for r in g)
    for (tt,st) in sorted(keys):
        vals=[r[2] for g in allg for r in g if r[0]==tt and r[1]==st]
        if vals: gauge.append([float(tt),int(st),float(np.mean(vals))])
    return {"gate_events":out,"gauge":gauge}
