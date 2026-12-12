import numpy as np, random
_ANCH={0:1.0,1:0.979347,2:0.959904,3:0.94151,4:0.92319,5:0.90638,6:0.89031,7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,55:0.50566,60:0.48726}
_K=sorted(_ANCH)
_INS={"span":1000000,"ring10":10,"ring20":20,"ring40b":40,"band100":100,"band1000":1000,"ring10h":10,"ring10k":10}
def _f(a):
    if a<=0: return 1.0
    if a>=_K[-1]:
        x0,x1=_K[-2],_K[-1]; return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    for j in range(1,len(_K)):
        if _K[j]>=a:
            x0,x1=_K[j-1],_K[j]; return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    return 1.0
def _p(a): return 0.0444*a/(a+0.90) if a>0 else 0.0
def _init(e,N):
    init={}
    for dep in e.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; init[s]=init.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                s=s%N; init[s]=init.get(s,0.0)+x
    return init
def _real(init,seed):
    rng=random.Random(seed); out={}
    for s,v in init.items():
        fl=int(v//1); fr=v-fl; n=fl+(1 if rng.random()<fr else 0)
        if n>0: out[s]=float(n)
    return out
def _one(N,init,kivs,gate_set,dur,seed,T=5.49):
    rng=random.Random(seed); sarn=_real(init,seed)
    ks=[{"s":int(kv["station"])%N,"d":1 if int(kv["direction"])>=0 else -1,"x":0.0,"cargo":None} for kv in kivs]
    ev=[[] for _ in ks]; changes=[]
    def mf():
        tot=float(N)
        for v in sarn.values():
            if v>1e-12: tot+=_f(v)-1.0
        return tot/float(N)
    t=0.0; guard=0
    while t<dur-1e-12 and guard<400000:
        guard+=1; M=mf()
        rates=[M/_f(sarn.get(k["s"],0.0)) for k in ks]
        tex=[t+(1.0-k["x"])/r for k,r in zip(ks,rates)]
        trel=min([k["cargo"][0] for k in ks if k["cargo"] is not None]+[1e18])
        tn=min(min(tex),trel,dur); dt=tn-t
        for k,r in zip(ks,rates): k["x"]=min(1.0,k["x"]+r*dt)
        t=tn
        if t>=dur-1e-12: break
        for k in ks:
            if k["cargo"] is not None and abs(k["cargo"][0]-t)<1e-9:
                sarn[k["s"]]=sarn.get(k["s"],0.0)+1.0; changes.append((t,k["s"],1.0)); k["cargo"]=None
        for i,k in enumerate(ks):
            if k["x"]>=1.0-1e-9:
                s=k["s"]; d=k["d"]; g=s if d==1 else (s-1)%N
                if g in gate_set: ev[i].append((t,g,d))
                a=sarn.get(s,0.0)
                if k["cargo"] is None and a>=1.0 and rng.random()<_p(a):
                    sarn[s]=a-1.0; changes.append((t,s,-1.0)); k["cargo"]=(t+T,)
                k["s"]=(s+d)%N; k["x"]=0.0
    return ev,changes
def predict(experiment):
    e=experiment; N=int(e.get("stations") or _INS.get(e.get("instrument"),10))
    init=_init(e,N); kivs=e.get("kivs",[]) or []
    gs=set(int(g) for g in (e.get("gates",[]) or [])); dur=float(e.get("duration",0.0))
    R=40; evs=[]; chs=[]; inits=[]
    for r in range(R):
        ev,ch=_one(N,init,kivs,gs,dur,1234+r); evs.append(ev); chs.append(ch); inits.append(_real(init,1234+r))
    out=[]
    for i in range(len(kivs)):
        L=min(len(evs[r][i]) for r in range(R))
        for j in range(L):
            ts=[evs[r][i][j][0] for r in range(R)]
            out.append([float(np.mean(ts)),i,int(evs[r][i][j][1]),int(evs[r][i][j][2])])
    out.sort(key=lambda z:(z[0],z[1],z[2]))
    rows=[]; gg=e.get("gauges") or {}
    times=[float(x) for x in (gg.get("times",[]) or [])]; sts=[int(s)%N for s in (gg.get("stations",[]) or [])]
    for tt in times:
        for stn in sts:
            vals=[]
            for r in range(R):
                v=inits[r].get(stn,0.0)
                for (tc,sc,dq) in chs[r]:
                    if tc<tt-1e-15 and sc==stn: v+=dq
                vals.append(max(v,0.0))
            rows.append([tt,stn,float(np.mean(vals))])
    return {"gate_events":out,"gauge":rows}
