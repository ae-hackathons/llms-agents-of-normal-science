import numpy as np, heapq
from collections import defaultdict
_A=0.0297;_G=0.705;_PINF=0.0498;_DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000,"ring40":40}
def _w(x): return (1.0+_A*(max(float(x),0.0)))**(-_G)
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
    rng.shuffle(G)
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
                    tt,c=heapq.heappop(gr["due"]); old=s[gr["k"]]; s[gr["k"]]+=c
                    sumw+=_w(s[gr["k"]])-_w(old)
            continue
        for gr in G:
            if gr["_tg"]<=t+1e-12:
                k=gr["k"]; d=gr["d"]; gate=k if d>0 else (k-1)%N
                if gate in gset:
                    for kid in gr["kids"]: ev.append([t,kid,gate,d])
                src=k; ss=int(s[src]); nf=gr["K"]-sum(it[1] for it in gr["due"]); r=0
                while nf>0 and ss>0:
                    if rng.random()<_p(ss): ss-=1; r+=1
                    nf-=1
                if r>0:
                    old=s[src]; s[src]-=r; sumw+=_w(s[src])-_w(old)
                    heapq.heappush(gr["due"],(t+_DELTA,r))
                gr["k"]=(k+d)%N; gr["f"]=0.0
    return ev,gaugerec

def predict(experiment):
    ex=experiment; N=_N(ex); NR=int(ex.get("_nreal",120))
    rng=np.random.default_rng(20240601)
    acc=defaultdict(list); gacc=defaultdict(list)
    for _ in range(NR):
        ev,g=_realize(ex,N,rng)
        dd=defaultdict(list)
        for t,kid,gate,d in ev: dd[(kid,gate,d)].append(t)
        for k in dd: dd[k].sort()
        for k,v in dd.items():
            for i,t in enumerate(v): acc[(k,i)].append(t)
        for t,st,val in g: gacc[(t,st)].append(val)
    out=[]
    for (k,i),vals in acc.items():
        kid,gate,d=k
        out.append([float(np.mean(vals)),kid,gate,d])
    out.sort(key=lambda z:(z[0],z[1]))
    gauge=[[float(t),int(st),float(np.mean(v))] for (t,st),v in sorted(gacc.items())]
    return {"gate_events":out,"gauge":gauge}
