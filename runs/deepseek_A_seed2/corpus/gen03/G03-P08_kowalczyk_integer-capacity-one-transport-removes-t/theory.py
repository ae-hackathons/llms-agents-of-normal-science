import math, heapq
import numpy as np
A=0.0297; GAMMA=0.705; PINF=0.0498; DELTA=5.5
_N={"cluster":12,"circuit":200,"ext":2000,"span":1000000}
def _N(exp):
    N=exp.get("stations") or exp.get("N") or _N.get(exp.get("instrument"))
    return int(N)
def _sarn(exp,N):
    s=[0.0]*N
    for d in exp.get("sarn",[]) or []:
        if "station" in d: s[int(d["station"])%N]+=float(d["amount"])
        else:
            for j in range(int(d["from"]),int(d["to"])): s[j%N]+=float(d["amount"])
    return [int(round(x)) for x in s]
def _w(x): return (1.0+A*max(x,0.0))**(-GAMMA)
def _p(x): return 0.0 if x<1 else PINF*x/(x+1.0)
def _one(req, s0, rng):
    N=len(s0); s=list(s0); W=[_w(x) for x in s]
    kivs=req["kivs"]; start=int(kivs[0]["station"])%N; d=1 if int(kivs[0]["direction"])>=0 else -1
    K=len(kivs); dur=float(req.get("duration",0)); gates=set(int(g) for g in req.get("gates",[]) or [])
    t=0.0; x=float(start); busy=0.0; due=[]; ev=[]
    for _ in range(500000):
        j=int(math.floor(x))%N; wb=sum(W)/N; sp=wb/W[j]
        b=(math.floor(x)+1.0) if d>0 else math.floor(x)
        tg=t+abs(b-x)/sp; td=due[0][0] if due else 1e18
        if tg<=td:
            if tg>dur: break
            t=tg
            if d>0: x=b+1e-9; gate=int(round(b-1))%N; jj=gate
            else: x=b-1e-9; gate=int(round(b-1))%N; jj=int(round(b))%N
            nfree=int(round(K-busy)); r=int(min(rng.binomial(nfree,_p(s[jj])), int(s[jj])))
            if r>0:
                s[jj]-=r; W[jj]=_w(s[jj]); busy+=r; heapq.heappush(due,(t+DELTA,r))
            if gate in gates: ev.append((t,gate,d))
        else:
            if td>dur: break
            x=x+sp*(td-t); t=td
            cnt=heapq.heappop(due)[1]; jj=int(math.floor(x))%N
            s[jj]+=cnt; W[jj]=_w(s[jj]); busy-=cnt
    return ev
def predict(experiment):
    try:
        N=_N(experiment); s0=_sarn(experiment,N)
        kivs=experiment.get("kivs",[]) or []
        if not kivs: return {"gate_events":[], "gauge":[]}
        groups={}
        for ki,k in enumerate(kivs):
            key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
            groups.setdefault(key,[]).append(ki)
        rng=np.random.default_rng(12345); NR=6; events=[]
        for (start,d),kids in groups.items():
            sub={"kivs":[{"station":start,"direction":d} for _ in kids],
                 "gates":experiment.get("gates",[]) or [], "duration":experiment.get("duration",0.0)}
            runs=[_one(sub,s0,rng) for _ in range(NR)]
            maxlen=max(len(r) for r in runs)
            for idx in range(maxlen):
                ts=[]; gate=None
                for r in runs:
                    if idx<len(r): ts.append(r[idx][0]); gate=r[idx][1]
                if gate is None: continue
                tm=sum(ts)/len(ts)
                for kid in kids: events.append([tm,kid,gate,d])
        events.sort(key=lambda e:(e[0],e[1]))
        return {"gate_events":events,"gauge":[]}
    except Exception:
        return {"gate_events":[],"gauge":[]}
