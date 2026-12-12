import numpy as np
import random
import math

_ANCH={0:1.0,1:0.978726,2:0.959375,3:0.94151,4:0.92319,5:0.90638,6:0.89031,
 7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,
 14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,
 21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,
 28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,
 55:0.50566,60:0.48726}
_K=sorted(_ANCH)
_INS={"span":1000000,"ring10":10,"ring20":20,"ring40b":40,"band100":100,
      "band1000":1000,"ring10h":10}

def _f(a):
    if a<=0: return 1.0
    if a>=_K[-1]:
        x0,x1=_K[-2],_K[-1]
        return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    for j in range(1,len(_K)):
        if _K[j]>a: i=j; break
    x0,x1=_K[i-1],_K[i]
    return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)

def _p(a):
    return 0.0444*a/(a+0.90) if a>0 else 0.0

def _round_sarn(sarn, r):
    # sarn is integer-valued: a fractional requested total x is realised as
    # floor(x) + Bernoulli(frac(x)), independently per station and repeat.
    # A quasi-random offset per (station, repeat) realises the fraction
    # accurately over the R seeds used to return expected records.
    out={}
    for s,v in sarn.items():
        fl=math.floor(v); fr=v-fl
        u=(r*0.6180339887498949 + s*0.7548776662466927) % 1.0
        n=fl+(1 if u<fr else 0)
        if n>0: out[s]=float(n)
    return out

def _one(N,sarn0,kivs,gate_set,dur,dt,seed):
    rng=random.Random(seed)
    sarn=_round_sarn(sarn0,seed-1234)
    state=[{"s":int(kv["station"])%N,
            "d":1 if int(kv["direction"])>=0 else -1,
            "ph":0.0,"carry":False,"rel":None} for kv in kivs]
    def mf():
        return (N+sum(_f(v)-1.0 for v in sarn.values() if v>1e-12))/N
    t=0.0; ev=[[] for _ in state]; changes=[]
    while t<dur-1e-12:
        for kv in state:
            if kv["carry"] and kv["rel"]<=t:
                sarn[kv["s"]]=sarn.get(kv["s"],0.0)+1.0
                changes.append((t,kv["s"],1.0))
                kv["carry"]=False; kv["rel"]=None
        M=mf()
        for i,kv in enumerate(state):
            rem=dt; guard=0
            while rem>1e-15 and guard<2000:
                guard+=1; s=kv["s"]; a=sarn.get(s,0.0)
                v=M/_f(a) if _f(a)>0 else M
                need=(1.0-kv["ph"])/v
                consumed=dt-rem
                if need<=rem:
                    tdep=t+consumed+need
                    if s in gate_set:
                        ev[i].append((tdep,s,kv["d"]))
                    a=sarn.get(s,0.0)
                    if (not kv["carry"]) and a>=1.0 and rng.random()<_p(a):
                        sarn[s]=a-1.0
                        changes.append((tdep,s,-1.0))
                        kv["carry"]=True; kv["rel"]=tdep+5.49
                    rem-=need; kv["ph"]=0.0; kv["s"]=(s+kv["d"])%N; M=mf()
                else:
                    kv["ph"]+=rem*v; rem=0.0
        t+=dt
    return ev,changes

def predict(experiment):
    exp=experiment
    N=int(exp.get("stations") or _INS.get(exp.get("instrument"),10))
    sarn0={}
    for dep in exp.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; sarn0[s]=sarn0.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                sarn0[s%N]=sarn0.get(s%N,0.0)+x
    kivs=exp.get("kivs",[]) or []
    gate_set=set(int(g) for g in (exp.get("gates",[]) or []))
    dur=float(exp.get("duration",0.0))
    dt=max(0.004,min(0.01,dur/500000.0)) if dur>0 else 0.004
    R=200
    evs=[]; chs=[]
    for r in range(R):
        e,c=_one(N,sarn0,kivs,gate_set,dur,dt,1234+r)
        evs.append(e); chs.append(c)
    out=[]
    for i in range(len(kivs)):
        L=min(len(evs[r][i]) for r in range(R))
        for j in range(L):
            ts=[evs[r][i][j][0] for r in range(R)]
            g=evs[r][i][j][1]; d=evs[r][i][j][2]
            out.append([float(np.mean(ts)),i,int(g),int(d)])
    out.sort(key=lambda x:(x[0],x[1],x[2]))
    rows=[]; gg=exp.get("gauges") or {}
    times=[float(x) for x in (gg.get("times",[]) or [])]
    stations=[int(s)%N for s in (gg.get("stations",[]) or [])]
    for tt in times:
        for stn in stations:
            vals=[]
            for r in range(R):
                s=_round_sarn(sarn0,r)
                v=s.get(stn,0.0)
                for (tc,sc,dq) in chs[r]:
                    if sc==stn and tc<tt-1e-15: v+=dq
                vals.append(max(v,0.0))
            rows.append([tt,stn,float(np.mean(vals))])
    return {"gate_events":out,"gauge":rows}
