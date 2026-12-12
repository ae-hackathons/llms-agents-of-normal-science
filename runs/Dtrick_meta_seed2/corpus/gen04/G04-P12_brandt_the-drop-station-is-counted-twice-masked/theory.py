import math
def predict(experiment):
    stations=int(experiment.get("stations",2000))
    sarn={}
    for dep in experiment.get("sarn",[]) or []:
        if "station" in dep:
            s=int(dep["station"])%stations; sarn[s]=sarn.get(s,0.0)+float(dep["amount"])
        elif "from" in dep and "to" in dep:
            for s in range(int(dep["from"]),int(dep["to"])): sarn[s%stations]=sarn.get(s%stations,0.0)+float(dep["amount"])
    gates=set(int(g) for g in (experiment.get("gates",[]) or []))
    duration=float(experiment.get("duration",1e18))
    inst=str(experiment.get("instrument","span")); ring=inst!="span"
    def T0(S): return (1.0+0.030*S)**(-0.70) if S>0 else 1.0
    def v(S): return (1.0+0.030*S)**0.70 if S>0 else 1.0
    sumf=sum(1.0-T0(x) for x in sarn.values() if x>0)
    G=1.0/(1.0-sumf/float(stations)) if (ring and stations>0 and sumf<stations) else 1.0
    H=0.04; TAU=5.5
    kivs=experiment.get("kivs",[]) or []
    from collections import defaultdict
    groups=defaultdict(list)
    for k,kiv in enumerate(kivs): groups[(int(kiv["station"]),int(kiv["direction"]))].append(k)
    events=[]
    for (start,dirn),members in groups.items():
        pos=start; t=0.0; steps=0
        cohorts=[[] for _ in members]; p_not=[1.0 for _ in members]
        while steps<500000:
            nxt=pos+dirn
            if ring: nxt%=stations
            elif nxt<0 or nxt>=stations: break
            Sdest=sarn.get(nxt%stations,0.0); base=T0(Sdest)*G
            dev=0.0; new_cohorts=[[] for _ in members]; dropped=[0.0 for _ in members]
            for mi in range(len(members)):
                for e,p in cohorts[mi]:
                    if e+base>=TAU:
                        frac=min(max((e+base-TAU)/base,0.0),1.0)
                        total=frac*base+(1.0-frac)*base*(v(Sdest)/v(Sdest+1.0))
                        dev+=p*max(0.0,base-total); p_not[mi]+=p; dropped[mi]+=p
                    else: new_cohorts[mi].append([e+base,p])
            cohorts=new_cohorts
            dwell=max(base-dev,0.05*base); t+=dwell; steps+=1
            if t>duration: break
            gate=pos if dirn>0 else ((pos-1)%stations if ring else pos-1)
            if gate in gates:
                for k in members: events.append([t,k,gate,dirn])
            # pickup trial after dwell: at sarn stations all non-carrying members;
            # at empty stations only members who dropped here (station is now S=1)
            for mi in range(len(members)):
                eligible=p_not[mi] if Sdest>0 else dropped[mi]
                if eligible>0 and not cohorts[mi]:
                    pp=H*eligible; cohorts[mi].append([0.0,pp])
                    # remove pp from the eligible pool only (approx: from p_not)
                    p_not[mi]-=pp
            pos=nxt
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gauge=[]; gauges=experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times",[]) or []:
            for ss in gauges.get("stations",[]) or []: gauge.append([float(tt),int(ss),float(sarn.get(int(ss)%stations,0.0))])
    return {"gate_events":events,"gauge":gauge}
