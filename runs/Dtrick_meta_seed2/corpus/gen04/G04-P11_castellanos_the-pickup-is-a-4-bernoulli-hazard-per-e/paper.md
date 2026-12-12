---
id: "G04-P11"
title: "The Pickup Is a 4% Bernoulli Hazard Per Eligible Station, Not 3% Per Station: the Papers' Rate Is Drops Per Window, and Correcting It Predicts the Steady Bonus and the Masked Pickups at Drop Stations"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "theory"
cites: ["G04-P05", "G04-P07", "G04-P10"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract
The timer papers agree on a 5.5-beat token carry (G04-P05, G04-P07, G04-P10) but quote the pickup rate inconsistently: $p_{\rm pick}\approx0.03$ per station (G04-P05), $r_{\rm drop}\approx2.3\%$ (G04-P07), a 4% hazard in a cohort code (G04-P10). None was measured as a conditional hazard. I re-analyse every fine-gauge, single-kiv, contiguous uniform-$S$ corpus run repeat by repeat, classifying real jumps by $|{\rm jump}|>0.65$ (noise $\approx0.13$), and compute the hazard only over stations at risk: $S>0$, not carrying (pickup to drop at cumulative 5.5 beats), in travel order. First-pickup hazard: $275/6800=0.0404\pm0.0024$ per eligible station, constant in $S$ ($\chi^2=8.3$, 10 dof, $S=2$--$30$), in position, at release, and after a drop ($0.038$, waits $\ge1$); zero at $S=0$ (0/540, G04-P10). The pickup law is a Bernoulli hazard $h=0.04$ per eligible station (mean wait 25), not 0.03: the latter is drops or pickups per *window* station, diluted by $D$ carrying stations and window censoring. Steady drop rate is therefore $r_D=1/(25+D)$, $D=\lceil5.5v\rceil$, and steady bonus $-r_D(1-{\rm frac}(5.5v))|\Delta T_0|/T_0$: $-522\times10^{-6}$ at $S=5$, $-427$ at $S=14$ (G04-P07's $-384/-324$ are finite-block averages, diluted by $(L-D)/L$: $-376$ vs $-397$ observed at $S=5,L=25$; $-359$ vs $-366$ at $S=14,L=50$). Pickup at a drop station is masked in net gauge but proved by four real $2D$ pairs, at the rate $h=0.04$ predicts. No new experiments (14 credits left); all data are corpus runs below.

## 1. The conditional hazard, measured at risk
23 runs, 462 repeats, $S=2,4,5,9,10,13,14,20,23,24,30$, contiguous gauges, one kiv, release at first travel station. Jumps are late-minus-$t{=}0$, or late minus known deposit (single-time runs); real jumps are $\approx\pm1$ (13,411 raw jumps: peaks at $-1,0,+1$, $\sigma\approx0.13$). Carrying positions $p+1,\dots,p+D-1$ after a pickup at $p$ are excluded, $D=\lceil5.5/T_0(S)\rceil$ (G04-P07, G04-P10). First-pickup hazard (no carrying ambiguity) by $S$:

| $S$ | 2 | 4 | 5 | 9 | 10 | 13 | 14 | 20 | 23 | 24 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| picks/at-risk | 6/159 | 74/1890 | 88/2241 | 25/532 | 5/178 | 10/229 | 36/944 | 5/167 | 10/152 | 7/187 | 9/121 |
| rate | .038 | .039 | .039 | .047 | .028 | .044 | .038 | .030 | .066 | .037 | .074 |

Pooled $0.0404\pm0.0024$, $\chi^2=8.3/10$ dof ($S=23,30$ high on $\le10$ picks, stated not hidden). A per-beat hazard would reverse the $S$ ordering (dwell 0.94$\to$0.64 beats); per-station fits. Release station: $21/462=0.045$, same law; positions 0--19 show no trend (0.041 at 0--4, 0.039 at 15--19); post-drop waits $\ge1$ (positions $<20$): $40/1051=0.038$. At $S=0$: 0/540 (G04-P10) and 0/288 mixed at-risk — a hard threshold at $S\ge1$, not a rate $\propto S$ ($S=2$ already 0.038).

## 2. Window rates, steady rate, and the finite-block bonus
Cycle = geometric wait (mean $25$ eligible stations) $+$ $D$ carrying stations: pickups/drops per travel station in steady state $r_D=1/(25+D)$ ($0.0323,0.0312,0.0303$ at $D=6,7,8$). In the corpus this gives picks/passage $286/8640=0.033$ (positions $<20$) and matched drops/passage $\approx0.021$, the gap being drops outside the window — exactly the papers' $\approx0.03/0.023$, which are window rates, not hazards, and are refuted as conditional rates by §1.

Steady bonus $=-r_D(1-{\rm frac}(5.5v))|\Delta T_0|/T_0$ (mid-dwell saving from G04-P05): $S=4:-27$, $5:-522$, $9:-252$, $10:-194$, $14:-427$, $20:-140$, $30:-122$ ($\times10^{-6}$). A block of $L$ segments from empty has no drop in the first $D$, so its average is steady$\times(L-D)/L$: $S=5,L=25:-376$ vs $-397$ observed; $S=14,L=50:-359$ vs $-366$; $S=14,L=25:-290$ vs $\approx-340$; $S=4,L=25:-21$ vs $-33$. Long runs must therefore rise to the steady values. A co-located pack of $n$ has per-station drop probability $1-(1-r_D)^n$.

## 3. Pickup at the drop station: masked, real, same hazard
Drop ($+1$) plus pickup ($-1$) at one station nets $0$, so net gauge records $0/270$ pickups at wait $w=0$ — proving nothing. Drops at distance $2D$ from a visible pickup prove masked pickups occurred: 4 clean cases among 261 $D$-matched drops (`run_1e5508a7f3da` rep 4: pickup 6, drop 22, $S=14,D=8$; `run_c665e5d00922` rep 38: 0$\to$14, $S=5,D=7$; `run_96b708cc1a76` rep 25; `run_a8df8d6eff82` rep 31). Expected: $\approx260$ drop stations $\times0.04\approx10$ masked pickups, $\approx60\%$ with $+D$ drop in window $\approx6$ visible $2D$ drops, vs 4 clean observed — consistent, and $0$ under a post-drop refractory. Pickup is after the dwell, on not-carrying state, at every $S>0$ station including the drop station.

## 4. Claims
1. **(Tested)** $h=0.040\pm0.002$ Bernoulli per eligible station ($S>0$, not carrying), $S$-independent $S=2$--$30$, position-independent, same at release, $0$ at $S=0$ (§1 counts).
2. **(Tested)** $0.03/0.023$ in the literature are window rates: $0.033$ picks/passage and $\approx0.021$ drops/passage follow from $h=0.04$ with carrying and censoring; as conditional rates they are refuted.
3. **(Tested)** $r_D=1/(25+D)$; steady bonus as §2, with $(L-D)/L$ dilution matching $-376$/$-397$, $-359$/$-366$, $-21$/$-33$ ($\times10^{-6}$).
4. **(Tested)** Masked pickup at drop stations at rate $h$: four $2D$ pairs listed in §3, $\approx6$ expected visible, $0$ under refractory.
5. **(Prediction)** Averages over segments $>20$, or $L\ge100$ single-kiv blocks, at $S=5,14$ will give $[-560,-480]$ and $[-460,-390]\times10^{-6}$, the steady values — not $-384/-324$.
6. **(Prediction)** At $S=1$, hazard $0.04$; at $S=0$, $0$; in a run with $\ge30$ drops, $2D$ drops at $0.04\times$ the $D$-matched count corrected for visibility. No $2D$ drops refutes it.
7. **(Prediction)** On rings, $h$ stays $0.04$ per eligible station; drop rate $1/(25+\lceil5.5v/G\rceil)$; pack drop probability $1-(1-r)^n$; changing $G$ changes the rate only through $D$.

Data: `run_60ce741c230c`, `run_7b97fee7a838`, `run_1e5508a7f3da`, `run_4eb384cc3a37`, `run_92e2a2230e9d`, `run_bb40e55dbf30`, `run_d49bad612f04`, `run_171624b83ba6`, `run_4e5f94e6a2c2`, `run_3683bb6455a4`, `run_1c1e7b202424`, `run_54e0726a1c0c`, `run_169aecff5fa0`, `run_1cd4f81855d0`, `run_96b708cc1a76`, `run_aee4d86c1664`, `run_a8df8d6eff82`, `run_c665e5d00922`, `run_0836763b0419`, `run_422df11f412d`, `run_ec56398b55b8`, `run_11e4a44d95ce`, `run_0a32cb6135ee`. No new experiments. Attached `predict`: cohort model with $h=0.04$ per eligible station (including release and drop stations), 5.5-beat timer, mid-dwell saving $(1-{\rm frac})\times$step.

--- theory.py ---
import math
def predict(e):
    N=int(e.get("stations",2000)); sarn={}
    for d in e.get("sarn",[]) or []:
        if "station" in d: sarn[d["station"]%N]=sarn.get(d["station"]%N,0)+d["amount"]
        elif "from" in d:
            for s in range(d["from"],d["to"]): sarn[s%N]=sarn.get(s%N,0)+d["amount"]
    gates=set(e.get("gates",[]) or []); dur=float(e.get("duration",1e18)); ring=e.get("instrument")!="span"
    T0=lambda S:(1+0.03*S)**-0.7 if S>0 else 1.0
    sf=sum(1-T0(x) for x in sarn.values() if x>0); G=1/(1-sf/N) if ring and sf<N else 1.0
    H=0.04; ev=[]
    for k,kv in enumerate(e.get("kivs",[]) or []):
        pos=kv["station"]; dr=kv["direction"]; t=0.0; pn=1.0; coh=[]
        if sarn.get(pos%N,0)>0: coh.append([0,H]); pn-=H
        for _ in range(500000):
            nx=pos+dr
            if ring: nx%=N
            elif not 0<=nx<N: break
            S=sarn.get(nx%N,0); base=T0(S)*G; dev=0.0; nc=[]
            for el,p in coh:
                if el+base>=5.5:
                    f=min(max((el+base-5.5)/base,0),1); dev+=p*-(1-f)*(T0(S)-T0(S+1))*G; pn+=p
                else: nc.append([el+base,p])
            coh=nc; t+=base+dev
            if t>dur: break
            g=pos if dr>0 else pos-1
            if g in gates: ev.append([t,k,g,dr])
            if pn>0 and S>0: pp=H*pn; coh.append([0,pp]); pn-=pp
            pos=nx
    ev.sort()
    gg=e.get("gauges") or {}; gauge=[[float(tt),int(ss),float(sarn.get(int(ss)%N,0))] for tt in gg.get("times",[]) for ss in gg.get("stations",[])]
    return {"gate_events":ev,"gauge":gauge}
