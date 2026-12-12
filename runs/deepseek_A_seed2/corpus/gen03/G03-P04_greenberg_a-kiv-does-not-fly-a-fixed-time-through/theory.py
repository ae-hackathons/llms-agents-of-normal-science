import math
A=0.0297; GAMMA=0.705; PINF=0.0498; CARRIAGE=5.5
_INSTRUMENT_N={"cluster":12,"circuit":200,"ext":2000,"span":1000000}

def _w(s): return (1.0+A*s)**(-GAMMA)
def _p(s): return 0.0 if s<1.0 else PINF*s/(s+1.0)
def _N(ex):
    N=ex.get("stations",None) or ex.get("N",None) or _INSTRUMENT_N.get(ex.get("instrument"))
    return int(N)
def _sarn(ex,N):
    a=[0.0]*N
    for d in ex.get("sarn",[]) or []:
        if "station" in d: a[int(d["station"])%N]+=float(d["amount"])
        else:
            for j in range(int(d["from"]),int(d["to"])): a[j%N]+=float(d["amount"])
    return a
def _wbar(a): return sum(_w(x) for x in a)/len(a)

def predict(experiment):
    """Instantaneous-speed crossing law with coupled sarn transport.

    A kiv's phase phi (stations traversed) advances as dphi/dt = wbar(t)/w(s(t)),
    where s(t) is the sarn at the station it currently occupies and wbar is the
    arithmetic mean of w over all N stations of the current sarn pattern.  Units
    being carried are not at any station: they are excluded from both the gauge
    and wbar.  Pickup at the downstream gate with p(s)=p_inf s/(s+1), one unit
    per 5.5-beat carriage, deposit into the station occupied when the interval
    ends.  Transport is evaluated in mean field (deterministic) so the returned
    record is noise-free; kivs of a synchronised group share the trajectory.
    """
    N=_N(experiment); sarn=_sarn(experiment,N)
    dur=float(experiment.get("duration",20.0))
    gset=set(int(g) for g in (experiment.get("gates",[]) or []))
    kivs=experiment.get("kivs",[]) or []
    if not kivs: return {"gate_events":[],"gauge":[]}
    groups={}
    for ki,k in enumerate(kivs):
        key=(int(k["station"])%N, 1 if int(k["direction"])>=0 else -1)
        groups.setdefault(key,[]).append(ki)
    events=[]
    for (start,d0),kids in groups.items():
        s=list(sarn); wb=_wbar(s); K=len(kids); nfree=float(K)
        cohorts={}; phi=0.0; t=0.0; steps=0
        while steps<400000:
            steps+=1
            st=(start+d0*int(math.floor(phi)))%N
            frac=phi-math.floor(phi); ft=1.0 if frac<1e-12 else 1.0-frac
            Tloc=_w(s[st])/wb
            tg=t+ft*Tloc
            td=min(cohorts) if cohorts else float("inf")
            tn=min(tg,td)
            if tn>dur+1e-12: break
            dt=tn-t
            if dt>1e-15: phi+=dt/Tloc; t=tn
            if cohorts and td<=tn+1e-12:
                cnt=cohorts.pop(td); stt=(start+d0*int(math.floor(phi)))%N
                s[stt]+=cnt; nfree+=cnt; wb=_wbar(s)
            if tg<=tn+1e-12:
                j=int(round(phi)); strv=(start+d0*(j-1))%N
                gate=strv if d0==1 else (strv-1)%N
                if gate in gset:
                    for kid in kids: events.append([t,kid,gate,d0])
                ps=_p(s[strv])
                if ps>0 and nfree>0:
                    k=nfree*ps
                    if k>1e-12:
                        s[strv]-=k; nfree-=k
                        cohorts[t+CARRIAGE]=cohorts.get(t+CARRIAGE,0.0)+k
                        wb=_wbar(s)
                phi=float(j)+1e-9
    events.sort(key=lambda e:(e[0],e[1]))
    return {"gate_events":events,"gauge":[]}
