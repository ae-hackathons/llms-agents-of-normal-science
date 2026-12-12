import bisect, collections

# Bare retardation m(a) = hop time at sarn a relative to empty (m(0)=1).
# Homogeneous deep60 measurements (this paper) at a=1..13; G01-P07/G01-P04 above.
_A = [0.,1.,2.,3.,4.,5.,6.,7.,8.,9.,10.,11.,12.,13.,15.,20.,30.,40.,50.,60.]
_M = [1.,0.979372,0.959906,0.941375,0.923707,0.906279,0.890151,0.874746,
      0.859927,0.84572,0.832029,0.81888,0.80627,0.794088,0.77064,0.71950,
      0.637998,0.575776,0.526500,0.486338]

def mfun(a):
    if a <= 0.0:
        return 1.0
    if a >= _A[-1]:
        return _M[-1]*((1.0+3.0*a/100.0)/(1.0+3.0*60.0/100.0))**(-0.7)
    i = bisect.bisect_right(_A, a)-1
    x0,x1=_A[i],_A[i+1]; y0,y1=_M[i],_M[i+1]
    return y0+(y1-y0)*(a-x0)/(x1-x0)

def predict(experiment):
    N = int(experiment.get("stations", 1000000))
    sig = collections.defaultdict(float); touched=set()
    for dep in experiment.get("sarn", []) or []:
        if "station" in dep:
            s=int(dep["station"])%N; sig[s]+=float(dep["amount"]); touched.add(s)
        else:
            for s in range(int(dep["from"]),int(dep["to"])):
                ss=s%N; sig[ss]+=float(dep["amount"]); touched.add(ss)
    M = (sum(mfun(v) for v in sig.values()) + (N-len(touched)))/float(N)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    dur=float(experiment.get("duration",0.0) or 0.0)
    events=[]
    for k,kv in enumerate(experiment.get("kivs",[]) or []):
        s=int(kv["station"])%N; d=1 if int(kv["direction"])==1 else -1; t=0.0
        while True:
            t+=mfun(sig.get(s,0.0))/M
            if t>dur+1e-12: break
            g=s if d==1 else (s-1)%N
            if g in gates: events.append([t,k,g,d])
            s=(s+d)%N
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gq=experiment.get("gauges",{}) or {}
    st=[int(s)%N for s in (gq.get("stations",[]) or [])]
    ts=[float(x) for x in (gq.get("times",[]) or [])]
    gout=[[tt,s,sig.get(s,0.0)] for tt in ts for s in st]
    return {"gate_events":events,"gauge":gout}
