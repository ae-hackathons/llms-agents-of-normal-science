import math
def predict(experiment):
    stations=int(experiment.get("stations",2000) or 2000)
    sarn={}
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep:
            s=int(dep["station"])%stations; sarn[s]=sarn.get(s,0.0)+float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]),int(dep["to"])):
                sarn[s%stations]=sarn.get(s%stations,0.0)+float(dep["amount"])
    init_sarn=dict(sarn)
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    duration=float(experiment.get("duration",1e18))
    inst=str(experiment.get("instrument","span")); ring=(inst!="span")
    def T0(S):
        return (1.0+0.030*S)**(-0.70) if S>0 else 1.0
    def ET0(S):
        if S<=0: return 1.0
        lo=math.floor(S); frac=S-lo
        if frac<1e-12: return T0(float(lo))
        return (1.0-frac)*T0(float(lo))+frac*T0(float(lo+1))
    def Hstation(S):
        if S<=0: return 0.0
        lo=math.floor(S); frac=S-lo
        def h(s): return 0.0 if s<=0 else (0.02 if s==1 else 0.04)
        if frac<1e-12: return h(lo)
        return (1.0-frac)*h(lo)+frac*h(lo+1)
    sumf=sum(1.0-ET0(v) for v in init_sarn.values() if v>0)
    G=1.0/(1.0-sumf/float(stations)) if (ring and stations>0 and sumf<stations) else 1.0
    TAU=5.5; HDROP=0.02
    kivs=experiment.get("kivs",[]) or []
    from collections import defaultdict
    groups=defaultdict(list)
    for k,kv in enumerate(kivs): groups[(int(kv["station"]),int(kv["direction"]))].append(k)
    events=[]; exp_sarn=dict(init_sarn)
    for (start,dirn),members in groups.items():
        pos=int(start); t=0.0; cohorts=[[] for _ in members]; p_not=[1.0 for _ in members]
        for step in range(500000):
            cur=pos%stations if ring else pos
            if not ring and not (0<=pos<stations): break
            S=exp_sarn.get(cur,0.0)
            if S<0: S=0.0
            base=ET0(S)*G
            dev=0.0; new_cohorts=[[] for _ in members]; drop_prob=0.0
            for mi in range(len(members)):
                for e,p in cohorts[mi]:
                    if e+base>=TAU:
                        rem=min(max((e+base-TAU)/base,0.0),1.0)
                        step_save=max(0.0, ET0(S)-ET0(S+1.0))*G
                        dev+=p*rem*step_save
                        p_not[mi]+=p; drop_prob+=p
                    else:
                        new_cohorts[mi].append([e+base,p])
            cohorts=new_cohorts
            dwell=max(base-dev,0.05*base); t+=dwell
            if t>duration: break
            gate=pos if dirn>0 else pos-1
            if ring: gate%=stations
            if gate in gates:
                for k in members: events.append([t,k,int(gate),int(dirn)])
            pickup_prob=0.0
            # drop-instant trial for co-present members, if a drop occurred this dwell
            if drop_prob>1e-12:
                # probability at least one member dropped is approx drop_prob capped; use per-member drop mass as present-drop indicator in expectation: extra trial prob per not-carrying member = HDROP * min(1,drop_prob) approx, sequential depletion ignored in expectation
                pdrop=min(1.0,drop_prob)
                for mi in range(len(members)):
                    if p_not[mi]>0:
                        pp=HDROP*pdrop*p_not[mi]; cohorts[mi].append([0.0,pp]); p_not[mi]-=pp; pickup_prob+=pp
            h=Hstation(S)
            if h>0:
                for mi in range(len(members)):
                    if p_not[mi]>0:
                        pp=h*p_not[mi]; cohorts[mi].append([0.0,pp]); p_not[mi]-=pp; pickup_prob+=pp
            if pickup_prob or drop_prob:
                exp_sarn[cur]=max(0.0, exp_sarn.get(cur,0.0)+drop_prob-pickup_prob)
            pos=pos+dirn
            if not ring and not (0<=pos<stations): break
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gauge=[]; gauges=experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times",[]) or []:
            for ss in gauges.get("stations",[]) or []:
                gauge.append([float(tt),int(ss),float(init_sarn.get(int(ss)%stations,0.0))])
    return {"gate_events":events,"gauge":gauge}
