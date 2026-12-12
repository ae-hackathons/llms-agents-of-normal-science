_ANCH={0:1.0,1:0.979347,2:0.959904,3:0.94151,4:0.92319,5:0.90638,6:0.89031,
 7:0.875,8:0.86017,9:0.84586,10:0.83209,11:0.81923,12:0.80614,13:0.79378,
 14:0.78228,15:0.77106,16:0.76008,17:0.74949,18:0.73933,19:0.7294,20:0.71962,
 21:0.71024,22:0.70139,23:0.69237,24:0.68478,25:0.67606,26:0.66806,27:0.66018,
 28:0.65245,29:0.64522,30:0.63836,40:0.5759,45:0.54976,48:0.5367,50:0.52689,
 55:0.50566,60:0.48726}
_KEYS=sorted(_ANCH)
_INS={"span":1000000,"ring10":10,"ring20":20,"ring40b":40,"band100":100,"band1000":1000,"ring10h":10}
T_CARRY=5.49
P_MAX=0.0444; K_MM=0.90

def _f(a):
    if a<=0: return 1.0
    if a>=_KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]
        return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    for j in range(1,len(_KEYS)):
        if _KEYS[j]>=a:
            x0,x1=_KEYS[j-1],_KEYS[j]
            return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    return 1.0

def _p(a): return P_MAX*a/(a+K_MM) if a>0 else 0.0

def _size(e):
    N=e.get("stations")
    if N is None: N=_INS.get(e.get("instrument"),10)
    return int(N)

def _init_sarn(e,N):
    init={}
    for dep in e.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; init[s]=init.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                s=s%N; init[s]=init.get(s,0.0)+x
    return init

def predict(experiment):
    e=experiment
    N=_size(e); init=_init_sarn(e,N); sarn=dict(init)
    def mf():
        tot=float(N)
        for v in sarn.values():
            if v>1e-12: tot+=_f(v)-1.0
        return tot/float(N)
    duration=float(e.get("duration",0.0))
    gates=set(int(g) for g in (e.get("gates",[]) or []))
    kivs=[]
    for ki,kv in enumerate(e.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])>=0 else -1
        kivs.append({"i":ki,"s":s,"d":d,"x":0.0,"cargo":None})
    events=[]; changes=[]; t=0.0; guard=0
    while t < duration-1e-15 and guard<2000000:
        guard+=1
        M=mf(); rates=[]; best=None
        for k in kivs:
            a=sarn.get(k["s"],0.0)
            r=M/_f(a) if a>0 else M
            if r<=0: r=1e-9
            rates.append(r)
            texit=t+max((1.0-k["x"])/r,0.0)
            if best is None or texit<best-1e-12: best=texit
        for k in kivs:
            if k["cargo"] is not None:
                td=k["cargo"][0]
                if best is None or td<best-1e-12: best=td
        if best is None: break
        tn=min(best,duration); dt=tn-t
        for k,r in zip(kivs,rates):
            k["x"]=min(1.0,k["x"]+r*dt)
        t=tn
        if t>=duration-1e-15: break
        for k in kivs:
            if k["cargo"] is not None and abs(k["cargo"][0]-t)<1e-9:
                amt=k["cargo"][1]; s=k["s"]
                if amt>0:
                    sarn[s]=sarn.get(s,0.0)+amt
                    changes.append((t,s,amt))
                k["cargo"]=None
        for k in kivs:
            if k["x"]>=1.0-1e-9:
                s=k["s"]; d=k["d"]; g=s if d==1 else (s-1)%N
                if g in gates: events.append([t,k["i"],g,d])
                a=sarn.get(s,0.0)
                if k["cargo"] is None and a>1e-12:
                    q=_p(a)
                    if q>0:
                        take=min(q,a)
                        sarn[s]=sarn.get(s,0.0)-take
                        if sarn[s]<=1e-12: sarn.pop(s,None)
                        changes.append((t,s,-take))
                        k["cargo"]=(t+T_CARRY,take)
                k["s"]=(s+d)%N; k["x"]=0.0
    gg=e.get("gauges") or {}
    rows=[]
    times=sorted(set(float(x) for x in (gg.get("times",[]) or [])))
    stations=[int(s)%N for s in (gg.get("stations",[]) or [])]
    changes.sort()
    for tt in times:
        for stn in stations:
            v=init.get(stn,0.0)
            for (tc,sc,dq) in changes:
                if tc<tt-1e-15:
                    if sc==stn: v+=dq
                else: break
            rows.append([tt,stn,max(v,0.0)])
    events.sort(key=lambda z:(z[0],z[1],z[2]))
    return {"gate_events":events,"gauge":rows}
