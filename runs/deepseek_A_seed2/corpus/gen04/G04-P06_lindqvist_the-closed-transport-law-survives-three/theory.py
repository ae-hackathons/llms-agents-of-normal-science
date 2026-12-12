import numpy as np, heapq
from collections import defaultdict
_A=0.0297;_G=0.705;_PINF=0.0498;_DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000,"ring40":40}
def _w(x):
    x=float(x)
    return (1.0+_A*(x if x>0 else 0.0))**(-_G)
def _p(x):
    return 0.0 if x<1 else _PINF*float(x)/(float(x)+1.0)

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
    ex=experiment
    N=int(ex.get("stations") or _NMAP.get(ex.get("instrument"),200))
    NR=int(ex.get("_nreal",120))
    rng=np.random.default_rng(20240601)
    byk=defaultdict(list); gall=defaultdict(list); allg=[]
    for _ in range(NR):
        ev,g=_realize(ex,N,rng)
        dd=defaultdict(list)
        for (t,kid,gate,d) in ev: dd[kid].append((t,gate,d))
        for kid in dd:
            dd[kid].sort(); byk[kid].append(dd[kid])
        allg.append(g)
    out=[]
    for kid in sorted(byk):
        lst=byk[kid]; m=min(len(x) for x in lst)
        for i in range(m):
            vals=[x[i][0] for x in lst]
            out.append([float(np.mean(vals)),kid,lst[0][i][1],lst[0][i][2]])
    out.sort(key=lambda z:(z[0],z[1]))
    gauge=[]
    for g in allg:
        for (t,st,val) in g: gall[(t,st)].append(val)
    for (t,st) in sorted(gall):
        gauge.append([t,st,float(np.mean(gall[(t,st)]))])
    gauge.sort(key=lambda z:(z[0],z[1]))
    return {"gate_events":out,"gauge":gauge}
