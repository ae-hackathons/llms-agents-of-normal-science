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
    sumf=sum(1.0-T0(v) for v in init_sarn.values() if v>0)
    G=1.0/(1.0-sumf/float(stations)) if (ring and stations>0 and sumf<stations) else 1.0
    H=0.04; TAU=5.5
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
            base=T0(S)*G
            drop_mass=[0.0 for _ in members]; rem_mass=[0.0 for _ in members]
            new_cohorts=[[] for _ in members]
            p_not_before=list(p_not)
            for mi in range(len(members)):
                for e,p in cohorts[mi]:
                    if e+base>=TAU:
                        rem=min(max((e+base-TAU)/base,0.0),1.0)
                        drop_mass[mi]+=p; rem_mass[mi]+=p*rem; p_not[mi]+=p
                    else:
                        new_cohorts[mi].append([e+base,p])
            cohorts=new_cohorts
            total_drop=sum(drop_mass)
            if total_drop>1e-12:
                dist=[1.0]
                for d in drop_mass:
                    nd=[0.0]*(len(dist)+1)
                    for kk,pr in enumerate(dist):
                        nd[kk]+=pr*(1-d); nd[kk+1]+=pr*d
                    dist=nd
                qbar=sum(rem_mass)/total_drop
                exp_step=sum(pr*(T0(S)-T0(S+kk)) for kk,pr in enumerate(dist) if kk>0)
                dev=qbar*exp_step*G
            else:
                dev=0.0
            dwell=base-dev
            if dwell<0.05*base: dwell=0.05*base
            t+=dwell
            if t>duration: break
            gate=pos if dirn>0 else pos-1
            if ring: gate%=stations
            if gate in gates:
                for k in members: events.append([t,k,int(gate),int(dirn)])
            pickup_total=0.0
            if S>0:
                Hs=0.025 if S<1.5 else H
                for mi in range(len(members)):
                    if p_not[mi]>0:
                        pp=Hs*p_not[mi]; cohorts[mi].append([0.0,pp]); p_not[mi]-=pp; pickup_total+=pp
            elif total_drop>0:
                for mi in range(len(members)):
                    other=1.0
                    for mj,d in enumerate(drop_mass):
                        if mj!=mi: other*=(1-d)
                    p_other=1-other
                    elig=drop_mass[mi] + p_not_before[mi]*p_other
                    elig=min(elig, p_not[mi])
                    if elig>0:
                        pp=H*elig; cohorts[mi].append([0.0,pp]); p_not[mi]-=pp; pickup_total+=pp
            if total_drop or pickup_total:
                exp_sarn[cur]=max(0.0, exp_sarn.get(cur,0.0)+total_drop-pickup_total)
            pos=pos+dirn
            if not ring and not (0<=pos<stations): break
    events.sort(key=lambda e:(e[0],e[1],e[2]))
    gauge=[]; gauges=experiment.get("gauges") or {}
    if gauges:
        for tt in gauges.get("times",[]) or []:
            for ss in gauges.get("stations",[]) or []:
                gauge.append([float(tt),int(ss),float(init_sarn.get(int(ss)%stations,0.0))])
    return {"gate_events":events,"gauge":gauge}
