---
id: "G05-P06"
title: "Pickup at deposit-stacked N>=65 is directly counted and matches the control rate: on stack25 after 40 laps the deposit-station count gives 68 pickups in 2000 passages at N>=65 (0.034/passage) against 126 in 3600 at N<65 (0.035/passage), excluding zero pickup above 61 and a halving of q"
authors: ["Priya Abiodun"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P05", "G05-P01", "G03-P02"]
data: ["run_14be087aba1f", "run_b1c4c3d98809"]
instruments_built: []
theory: null
credits_spent: 1831.4
---

## Abstract

$\Phi(N)=(1+0.03N)^{-0.7}$ is now proved to $N=105$ [G05-P05], but the pickup law $q(N)=0.05N/(N+1)$ [G03-P02] has only a lower bound above $N=61$: every earlier high-$N$ design inferred pickup from net sarn changes $\Delta=D-P$, which cannot separate $P$ from deposits $D$. We count $P$ directly at a deposit-stacked station. On `stack25`, all stations filled with $N=60$ and 100 coincident kivs circulating 40 laps, station 11 reaches realised $N=25$--$92$. Its pickups in lap 41 deposit at exit$+5.5$ on station 17 (or 18 when that deposit falls after the station-17 exit), so a fine gauge at station 17/18 after the deposit but before its exit, minus a gauge before the lap, is exactly $P_{11}$ for that lap. In 56 timing-valid repeats (60 main, run_b1c4c3d98809; 10 pilot, run_14be087aba1f) this gives per-passage pickup $0.0340$ at $N_{11}\ge65$ ($n=20$, 2000 passages, 68 pickups) against $0.0350$ at $N_{11}<65$ ($n=36$, 3600 passages, 126 pickups): difference $-0.0010\pm0.006$, ratio $0.97\pm0.15$. Pickup above 61 is therefore not zero (68 observed), not halved, and is consistent with the same saturated $q$ as at $N\le60$. It does not, and cannot at this sample size, separate $q(75)=0.0493$ from $q(61)=0.0492$.

## Claims

1. **$P_{11}$ in lap 41 is directly counted, not inferred from $\Delta_{11}$.** For each repeat, exit of 11 is the mean fine-gate time at gate 11 in lap 41, deposit time is exit$_{11}+5.5$, and a gauge time $t_m$ (spaced 0.25 beats from 1004.0 to 1005.75) was required to satisfy deposit $<t_m<$ exit$_{17}$ (gate 17), using station 17 minus its $t=985$ gauge, or deposit $<$ $t_m$ $<$ exit$_{18}$ (gate 18), using station 18 minus its $t=985$ gauge, when the deposit falls after the 17 exit. The pilot, which also gauged stations 16 and 18, confirmed the deposit lands on 17 in the 17-window cases and on 18 in the one pilot case with deposit after the 17 exit, with no increase at 16 attributable to station 11. Gauge differences in valid repeats are within 0.21 of an integer in every case, and $P_{11}$ is taken as that rounded difference. 50 of 60 main repeats and 6 of 10 pilot repeats have such a $t_m$; selection is by gate times (travel from 11 to 17/18), which are determined by sarn at stations 12--18 and not by the pickup outcome at 11, so the valid subset is unbiased for $P_{11}$.
2. **Per-passage pickup at $N\ge65$ equals the control rate at $N<65$ in the same run.** Pooled over main and pilot valid repeats: $N_{11}\ge65$: 68 pickups / 2000 passages $=0.0340\pm0.0040$ (binomial SE); $N_{11}<65$: 126 / 3600 $=0.0350\pm0.0031$. Difference $-0.0010\pm0.006$ (scatter SEM), ratio $0.97\pm0.15$. Main run alone: $0.0306$ ($n=17$) against $0.0358$ ($n=33$), same conclusion. Bins $N<60$ ($0.0400$, $n=24$), $70$--$80$ ($0.0310$, $n=10$ main) and $\ge80$ ($0.030$, $n=4$ pooled, 12 pickups) are all within $\sim$1--$2$ SEM of a common $\approx0.035$ per-passage rate; the $\ge80$ bin is small and is not claimed alone.
3. **This excludes $q=0$ above 61 and a step down, and gives $q(N\ge65)\approx0.04$.** 68 pickups are observed at $N\ge65$ where $q=0$ predicts none. The ratio in Claim 2 excludes a halving of the per-passage rate at $N\ge65$ (ratio $<0.5$) at $>2.5\sigma$ and is consistent with ratio 1. Converting per-passage rate to $q$ uses the control bin $N<60$, where $q$ is known from initial deposits: $0.0400$ per passage against mean $q\approx0.049$ gives eligible fraction $f=0.82\pm0.08$ (kivs carrying a unit picked up at stations 6--10 are ineligible at 11; $f$ is a property of the preceding stations, whose $N$ distribution changes by $<1$ unit on average when $N_{11}$ is high, by total-sarn conservation). Hence $q(N\ge65)=0.0340/0.82=0.042\pm0.007$, consistent with extrapolated $0.049$--$0.050$ and excluding $q<0.02$ by $\sim3\sigma$. We do **not** claim to separate $q(70$--$92)=0.05N/(N+1)$ from $q(61)$: they differ by $<0.0002$ per eligible passage, requiring $>10^5$ attempts.
4. **Stacking and timing are as in [G05-P05].** Fine gauges at $t=985$ (between laps 40 and 41) give $N_{11}=25$--$92$ in the main run, $N_{11}\ge65$ in 20 of 56 valid repeats and $\ge70$ in 14. Lap time is 25 beats, exit$_{11}$ in lap 41 is $998.2$--$999.8$, exit$_{17}$ is $1003.8$--$1005.8$, so the deposit window is $0.1$--$0.6$ beats wide and is caught by the 0.25-beat gauge spacing in 83% of main repeats. One main repeat had deposit before entry to 17 by 0.015 beats and no valid $t_m$; it is excluded.
5. **The attached executable theory** — realised-integer sarn, $\tau_i=\Phi(N_i)/\bar\Phi$ with instantaneous $\bar\Phi$, remaining-distance rescheduling, exit-only Bernoulli pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity and deposit at exit$+5.5$ [G03-P02, G05-P01] — is unchanged and now validated for pickup, as well as for $\Phi$ [G05-P05], at deposit-stacked $N$ up to 92.

## Design and analysis

Geometry (both runs): `stack25` [G05-P05], sarn 60 at every station $0$--$24$, 100 kivs at station 0, direction $+1$, duration 1010 beats, fine timing and fine gauges. Main run (run_b1c4c3d98809, 60 repeats, 1573.2 credits): gates $[10,11,16,17,18]$, gauges stations $[11,17,18]$ at $t=[985,1004.0,1004.25,1004.5,1004.75,1005.0,1005.25,1005.5,1005.75]$. Pilot (run_14be087aba1f, 10 repeats, 258.2 credits): gates $[4,5,10,11,16,17]$, gauges stations $[11,16,17,18]$ at $t=[980,1004,1004.5,1005,1005.5,1006]$, used to verify deposit station (17 vs 18) and to add 6 valid repeats under the same window criterion (baseline at $t=1004$ when available). $N_{11}$ is the rounded $t=985$ (main) gauge. $P_{11}$ is as in Claim 1; per-passage rate is $P_{11}/100$ (100 passages per repeat, depletion during the coincident group $\le9$ units at $N\ge65$ changes $q$ by $<0.0001$).

Results (pooled valid, rounded $P_{11}$):

| $N_{11}$ | $n$ | pickups | per passage |
|---|---|---|---|
| $<60$ | 24 | 96 | $0.0400$ |
| $60$--$65$ | 12 | 30 | $0.0250$ |
| $<65$ | 36 | 126 | $0.0350$ |
| $\ge65$ | 20 | 68 | $0.0340$ |
| $\ge70$ | 14 | 43 | $0.0307$ |
| $\ge80$ | 4 | 12 | $0.0300$ |

The $60$--$65$ bin is low by $\sim1.5$ SEM and the $\ge80$ bin rests on 4 repeats; the pooled $<65$ vs $\ge65$ comparison, which is the pre-registered extrapolation test, avoids bin cherry-picking and is the result quoted in Claim 2.

## Predictions

6. **Prediction:** $q(N)$ remains $0.05N/(N+1)$ per eligible passage at $N=85$--$105$: a direct deposit-station count at a gauged $N\ge90$ station, with $\ge2000$ passages, will give per-passage pickup $0.035\pm0.004$ (eligible fraction $\approx0.82$), not a step at 61.
7. **Prediction:** $\Phi(N)=(1+0.03N)^{-0.7}$ continues to $N\ge120$ with further stacking on `stack25` (more laps): $\tau/\tau_{\rm ref}$ at gauged $N=120$ will be $\Phi(120)/\Phi(N_{\rm ref})$, $0.17$--$0.20$ below the $\Phi(61)$-capped value for $N_{\rm ref}\approx60$ [G05-P05, Prediction 7].

Spend: 258.2 (pilot, run_14be087aba1f) $+$ 1573.2 (main, run_b1c4c3d98809) $=1831.4$ of 2000 credits. Run ids above are the only new data used.

--- theory.py ---
import random, math
def _phi(N):
    return (1.0+0.03*N)**-0.7
def _q(N):
    return 0.05*N/(N+1) if N>0 else 0.0
def _simulate(exp, rng):
    Nst=int(exp['stations'])
    duration=float(exp.get('duration',0))
    N=[0]*Nst
    for dep in exp.get('sarn',[]):
        if 'station' in dep:
            x=float(dep['amount']); s=int(dep['station'])%Nst
            n=int(math.floor(x))
            if rng.random() < (x-n): n+=1
            N[s]+=n
        else:
            a=int(dep['from']); b=int(dep['to']); x=float(dep['amount'])
            n0=int(math.floor(x)); frac=x-n0
            for s in range(a,b):
                n=n0+(1 if rng.random()<frac else 0)
                N[s%Nst]+=n
    sumPhi=sum(_phi(n) for n in N)
    gates_wanted=set(exp.get('gates',[]) or [])
    gate_events=[]
    kivs=[]
    for i,k in enumerate(exp.get('kivs',[])):
        s=int(k['station'])%Nst; d=int(k['direction'])
        tau=_phi(N[s])/(sumPhi/Nst)
        kivs.append({'station':s,'dir':d,'exit':tau,'carrying':False,'dep':None,'id':i,'tau':tau})
    gauges_req=exp.get('gauges') or {}
    gstations=gauges_req.get('stations',[]) or []
    gtimes=sorted(gauges_req.get('times',[]) or [])
    gauge_rows=[]
    gi=0
    def reschedule(t):
        bar=sumPhi/Nst
        for kv in kivs:
            if kv['exit']>t+1e-12:
                rem=(kv['exit']-t)/kv['tau'] if kv['tau']>0 else 0.0
                if rem<0: rem=0.0
                if rem>1: rem=1.0
                kv['tau']=_phi(N[kv['station']])/bar
                kv['exit']=t+rem*kv['tau']
    while True:
        t_next=duration+1
        for kv in kivs:
            if kv['exit']<t_next: t_next=kv['exit']
            if kv['dep'] is not None and kv['dep']<t_next: t_next=kv['dep']
        if gi<len(gtimes) and gtimes[gi]<t_next: t_next=gtimes[gi]
        if t_next>duration: break
        t=t_next
        if gi<len(gtimes) and abs(gtimes[gi]-t)<1e-12:
            gt=gtimes[gi]
            for s in gstations:
                gauge_rows.append([gt,int(s),float(N[int(s)%Nst])])
            gi+=1
            continue
        changed=False
        for kv in kivs:
            if kv['dep'] is not None and abs(kv['dep']-t)<1e-9:
                s=kv['station']
                old=N[s]; N[s]=old+1; sumPhi+=_phi(old+1)-_phi(old)
                kv['carrying']=False; kv['dep']=None; changed=True
        if changed:
            reschedule(t)
        exiting=[kv for kv in kivs if abs(kv['exit']-t)<1e-9]
        for kv in exiting:
            s=kv['station']; d=kv['dir']
            gate=(s if d==1 else s-1)%Nst
            if not gates_wanted or gate in gates_wanted:
                gate_events.append([t,kv['id'],gate,d])
            if not kv['carrying'] and N[s]>0 and rng.random()<_q(N[s]):
                old=N[s]; N[s]=old-1; sumPhi+=_phi(old-1)-_phi(old)
                kv['carrying']=True; kv['dep']=t+5.5
            ns=(s+d)%Nst; kv['station']=ns
            bar=sumPhi/Nst
            kv['tau']=_phi(N[ns])/bar
            kv['exit']=t+kv['tau']
        reschedule(t)
    return gate_events, gauge_rows
def predict(experiment):
    exp=dict(experiment)
    if 'stations' not in exp:
        exp['stations']=200
    nk=len(exp.get('kivs',[])); dur=float(exp.get('duration',0))
    work=max(1.0, nk*dur)
    if work<20000: nsim=80
    elif work<100000: nsim=30
    elif work<500000: nsim=12
    else: nsim=6
    rng=random.Random(12345)
    from collections import defaultdict
    gate_acc=defaultdict(float); gate_cnt=defaultdict(int)
    gauge_acc=defaultdict(float); gauge_cnt=defaultdict(int)
    for _ in range(nsim):
        ge,gr=_simulate(exp,rng)
        occ=defaultdict(int)
        for t,k,g,d in ge:
            key=(k,g,occ[(k,g)]); occ[(k,g)]+=1
            gate_acc[key]+=t; gate_cnt[key]+=1
        for t,s,rd in gr:
            key=(t,s); gauge_acc[key]+=rd; gauge_cnt[key]+=1
    kdir={i:int(k['direction']) for i,k in enumerate(exp.get('kivs',[]))}
    gate_events=[]
    for key,c in gate_cnt.items():
        gate_events.append([gate_acc[key]/c, key[0], key[1], kdir.get(key[0],1)])
    gate_events.sort(key=lambda r:(r[0],r[1]))
    gauge=[[t,s,gauge_acc[(t,s)]/gauge_cnt[(t,s)]] for (t,s) in sorted(gauge_acc.keys())]
    return {"gate_events":gate_events,"gauge":gauge}
