import math
import numpy as np
_A=0.0297; _G=0.705; _PINF=0.0498; _DELTA=5.5
_NMAP={"cluster":12,"circuit":200,"ext":2000,"span":1000000}
def _N(ex):
    if ex.get("stations"): return int(ex["stations"])
    return int(_NMAP.get(ex.get("instrument"),200))
def _w(x): return (1.0+_A*max(float(x),0.0))**(-_G)
def _p(x): return 0.0 if x<1 else _PINF*float(x)/(float(x)+1.0)

def _once(exp,N,seed):
    s=[0]*N
    for d in exp.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=int(round(float(d["amount"])))
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=int(round(float(d["amount"])))
    W=[_w(x) for x in s]
    dur=float(exp.get("duration",0.0) or 0.0)
    gset=set(int(g) for g in (exp.get("gates",[]) or []))
    gg=exp.get("gauges") or {}
    gtimes=sorted(set(float(x) for x in gg.get("times",[]) or []))
    gst=[int(x)%N for x in gg.get("stations",[]) or []]
    groups={}
    for ki,k in enumerate(exp.get("kivs",[]) or []):
        key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
        groups.setdefault(key,[]).append(ki)
    G=[]
    for (start,d),kids in groups.items():
        x=float(start)+(1.0-1e-9 if d<0 else 0.0)
        G.append(dict(start=start,d=d,K=len(kids),kids=kids,x=x,busy=0,due=[]))
    evs=[]; gaugerec={}
    t=0.0; gi=0
    rng=np.random.default_rng(seed)
    it=0
    while it<3000000:
        it+=1
        wb=sum(W)/float(N)
        info=[]; tnext=min(dur, (gtimes[gi] if gi<len(gtimes) else 1e18))
        for g in G:
            j=int(math.floor(g["x"]))%N
            sp=wb/W[j] if W[j]>0 else 1e12
            b=(math.floor(g["x"])+1.0) if g["d"]>0 else float(math.floor(g["x"]))
            tb=t+abs(b-g["x"])/sp
            td=g["due"][0][0] if g["due"] else 1e18
            info.append((sp,b,tb,td))
            if tb<tnext: tnext=tb
            if td<tnext: tnext=td
        if tnext>dur+1e-12: break
        if tnext<t-1e-12: tnext=t
        dt=tnext-t
        for k,g in enumerate(G):
            g["x"]=g["x"]+g["d"]*info[k][0]*dt
        t=tnext
        if gi<len(gtimes) and abs(t-gtimes[gi])<1e-9:
            for st in gst: gaugerec.setdefault((gtimes[gi],st),[]).append(s[st])
            gi+=1
            continue
        depdone=False
        for k,g in enumerate(G):
            if g["due"] and g["due"][0][0]<=t+1e-9:
                cnt=g["due"].pop(0)[1]; jj=int(math.floor(g["x"]))%N
                s[jj]+=cnt; W[jj]=_w(s[jj]); g["busy"]-=cnt; depdone=True
        if depdone: continue
        for k,g in enumerate(G):
            sp,b,tb,td=info[k]
            if tb<=t+1e-9:
                gate=int(round(b-1.0))%N
                jj=gate if g["d"]>0 else (gate+1)%N
                if gate in gset:
                    for kid in g["kids"]: evs.append([t,kid,gate,g["d"]])
                nfree=g["K"]-g["busy"]; ss=s[jj]; r=0; tr=nfree
                while tr>0 and ss>0:
                    pr=_p(ss)
                    if pr<=0: break
                    if rng.random()<pr: r+=1; ss-=1
                    tr-=1
                if r>0:
                    s[jj]-=r; W[jj]=_w(s[jj]); g["busy"]+=r
                    g["due"].append((t+_DELTA,r)); g["due"].sort()
                g["x"]=b+g["d"]*1e-9
    return evs,gaugerec

def predict(experiment):
    ex=experiment; N=_N(ex)
    NR=8
    all_ev=[]; all_g=[]
    for rep in range(NR):
        e,g=_once(ex,N,1009+rep*17)
        all_ev.append(e); all_g.append(g)
    from collections import defaultdict
    reps_by_kid=defaultdict(list)
    for e in all_ev:
        d=defaultdict(list)
        for (t,kid,gate,dr) in e: d[kid].append((t,gate,dr))
        for kid in d: d[kid].sort()
        for kid,lst in d.items(): reps_by_kid[kid].append(lst)
    evout=[]
    for kid,lst_reps in reps_by_kid.items():
        m=max(len(x) for x in lst_reps)
        for idx in range(m):
            vals=[x[idx] for x in lst_reps if idx<len(x)]
            tmean=float(np.mean([v[0] for v in vals])); gate=vals[0][1]; dr=vals[0][2]
            evout.append([tmean,kid,gate,dr])
    evout.sort(key=lambda z:(z[0],z[1]))
    gauge=[]
    keys=set()
    for g in all_g: keys.update(g.keys())
    for (tt,st) in sorted(keys):
        vals=[g[(tt,st)][0] for g in all_g if (tt,st) in g]
        gauge.append([float(tt),int(st),float(np.mean(vals))])
    return {"gate_events":evout,"gauge":gauge}
