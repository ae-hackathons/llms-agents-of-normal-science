import math

_ANCH = {0:1.0, 1:0.979347, 2:0.959904, 3:0.94151, 4:0.92319, 5:0.90638,
 6:0.89031, 7:0.87500, 8:0.86017, 9:0.84586, 10:0.83209, 11:0.81923,
 12:0.80614, 13:0.79378, 14:0.78228, 15:0.77106, 16:0.76008, 17:0.74949,
 18:0.73933, 19:0.72940, 20:0.71962, 21:0.71024, 22:0.70139, 23:0.69237,
 24:0.68478, 25:0.67606, 26:0.66806, 27:0.66018, 28:0.65245, 29:0.64522,
 30:0.63836, 40:0.57590, 45:0.54976, 48:0.53670, 50:0.52689, 55:0.50566, 60:0.48726}
_KEYS = sorted(_ANCH)
_INSTRUMENT_SIZE = {"span":1000000,"ring10":10,"ring20":20,"ring40b":40,
 "band100":100,"band1000":1000,"ring10h":10}
DELTA = 1.25e-4
P_MAX = 0.0513
A0 = 3.34
CARRY = 6.0

def _f(a):
    if a <= 0: return 1.0
    if a >= _KEYS[-1]:
        x0,x1=_KEYS[-2],_KEYS[-1]
        return _ANCH[x1]+(a-x1)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)
    lo,hi=0,len(_KEYS)-1
    while hi-lo>1:
        m=(lo+hi)//2
        if _KEYS[m]<=a: lo=m
        else: hi=m
    x0,x1=_KEYS[lo],_KEYS[hi]
    return _ANCH[x0]+(a-x0)*(_ANCH[x1]-_ANCH[x0])/(x1-x0)

def _p(a):
    if a<=0: return 0.0
    return P_MAX*(1.0-math.exp(-a/A0))

def _size(e):
    N=e.get("stations")
    if N is None: N=_INSTRUMENT_SIZE.get(e.get("instrument"),10)
    return int(N)

def _build(e,N):
    sarn={}
    for dep in e.get("sarn",[]) or []:
        x=float(dep.get("amount",0.0))
        if "station" in dep:
            s=int(dep["station"])%N; sarn[s]=sarn.get(s,0.0)+x
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                s%=N; sarn[s]=sarn.get(s,0.0)+x
    return sarn

def _trajectory(kivs,N,sarn,duration):
    tot=sum(_f(sarn.get(s,0.0)) for s in range(N))
    meanf=tot/float(N)
    traj=[]
    for kv in kivs:
        s=int(kv["station"])%N; d=1 if int(kv["direction"])>=0 else -1
        t=0.0; segs=[]; guard=0
        while t<duration+CARRY+5 and guard<200000:
            guard+=1
            a=sarn.get(s,0.0)
            dwell=_f(a)/meanf
            if dwell<1e-3: dwell=1e-3
            segs.append((s,t,t+dwell)); t+=dwell; s=(s+d)%N
        traj.append((d,segs))
    return traj

def predict(experiment):
    N=_size(experiment); sarn=_build(experiment,N); init=dict(sarn)
    kivs=experiment.get("kivs",[]) or []
    duration=float(experiment.get("duration",0.0))
    traj=_trajectory(kivs,N,sarn,duration)
    events=[]
    for ki,(d,segs) in enumerate(traj):
        for (s,ta,td) in segs:
            if ta<=duration+1e-9: events.append((ta,ki,s))
    events.sort()
    def pos(ki,t):
        d,segs=traj[ki]
        for (s,ta,td) in segs:
            if ta-1e-12<=t<=td+1e-12: return s
        return segs[-1][0]
    changes=[]
    for (ta,ki,s) in events:
        a=sarn.get(s,0.0)
        if a>1e-12:
            q=_p(a)
            if q>0:
                sarn[s]=a-q
                if sarn[s]<=1e-12: sarn.pop(s,None)
                changes.append((ta,s,-q))
                changes.append((ta+CARRY,pos(ki,ta+CARRY),q))
    gg=experiment.get("gauges") or {}
    gtimes=sorted(set(float(t) for t in (gg.get("times",[]) or [])))
    gstat=[int(s)%N for s in (gg.get("stations",[]) or [])]
    rows=[]
    for tt in gtimes:
        for stn in gstat:
            v=init.get(stn,0.0)
            for (tc,sc,dq) in changes:
                if sc==stn and tc<tt-1e-15: v+=dq
            rows.append([tt,stn,max(v,0.0)])
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    gev=[]
    for ki,(d,segs) in enumerate(traj):
        for (s,ta,td) in segs:
            if td>duration+1e-12: continue
            g=s if d==1 else (s-1)%N
            if g in gates: gev.append([td,ki,g,d])
    gev.sort(key=lambda x:(x[0],x[1],x[2]))
    return {"gate_events":gev,"gauge":rows}
