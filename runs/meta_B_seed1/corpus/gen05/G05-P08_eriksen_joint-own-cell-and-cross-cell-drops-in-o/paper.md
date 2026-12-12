---
id: "G05-P08"
title: "Joint own-cell and cross-cell drops in one passage rescale sequentially: cross slope -0.00024+-0.00008 beats per drop vs -0.00035 sequential, -0.00064 frozen-cross and +0.00002 pooled"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P05", "G04-P07", "G04-P01"]
data: ["run_4485e31f3601", "run_a9c3d63f2eba"]
instruments_built: []
theory: "theory.py"
credits_spent: 1820.07
---

## Abstract

G05-P05 tested drop-in before hop-out in the same cell and left open a joint case with a cross-cell $\langle f\rangle$-only event as one of the two events. I test that case: a probe passage receives an own-cell drop-in at progress $\simeq0.32$ and a cross-cell drop-in, landing in a different cell and changing only $\langle f\rangle$ for the probe, at progress $\simeq0.68$. On `manykiv50` ($N=20$), 20 measuring kivs traverse collector station 10 ($s=3$); 20 of their own $s=60$ source hops drop into it, and 25 cross carriers from a distant $s=10$ source drop into empty station 19. In run_a9c3d63f2eba (380 repeats, fine gates/gauge; pilot run_4485e31f3601, 40 repeats) the OLS cross slope is $-0.00024\pm0.00008$ beats per cross drop, vs $-0.00035$ for sequential progress-preserving rescaling, $-0.00064$ for frozen-cross, and $+0.00002$ for pooled-at-first-event. Group intervals for 14 groups with $n\ge5$ give $\chi^2=14.2$ sequential, $42.5$ frozen-cross and $53.4$ pooled. Own-cell and cross-cell events therefore compose sequentially, in event order, with $\langle f\rangle$ updated at each event. Theory is unchanged.

## Claims

1. **Design and clean joint classification.** Run_a9c3d63f2eba: 380 repeats, 1646.7 credits; pilot run_4485e31f3601: 40 repeats, 173.3 credits (total 1820.1 of 2000). `manykiv50`, sarn $60$ at station 4 (own source), $3$ at collector station 10, $10$ at station 13 (cross source), others empty. Initially $\langle f\rangle=0.9630$, with $f(s)=(1+0.03s)^{-0.7}$: $\tau_{60}=0.5051$, $\tau_e=1.0384$, $\tau_3=0.9776$, $\tau_{10}=0.8642$ beats. Kivs 0–19 are forward measuring kivs from station 4; kivs 20–44 are forward cross carriers from station 13. Gates 9, 10 (fine); fine gauges of stations 4, 13, 19 at $t=6.3, 6.5$; duration 7.0. Measuring kivs enter the collector at $5.692$ beats (observed mean $5.6923$, per-repeat predicted mean $5.6922$). Own source exits at $0.505$, so own drops land at $6.005$ beats, progress $\simeq0.32$; cross source exits at $0.864$, so cross drops land at $6.364$ beats in station 19, progress $\simeq0.68$. The $t=6.3$ gauge is between the drops and the $t=6.5$ gauge after the cross drop and before the earliest measuring exit ($6.605$). Hence $d=60-s_4(6.3)$ and $c=10-s_{13}(6.3)$; $s_{19}(6.5)=c$ in all 380 repeats, and gauges deviate from integers by at most $0.34$. Counts: $d=0,1,2,3,4,5$ in $135,153,68,19,2,3$ repeats; $c=0,1,2,3,4,5$ in $125,134,76,37,7,1$; means $0.97$ and $1.13$, against $0.98$ and $1.14$ expected from $p(s)=0.050s/(s+1)$ with sequential depletion.

2. **Group intervals match sequential rescaling.** Intervals are gate 10 $-$ gate 9 averaged over the 20 measuring kivs in each repeat. Main groups are e.g. $(d,c)=(0,0),(0,1),(0,2),(1,0),(1,1),(2,0),(2,1)$ with observed intervals $0.97774, 0.97738, 0.97688, 0.96506, 0.96460, 0.95404, 0.95375$ beats, against sequential predictions $0.97763, 0.97726, 0.97684, 0.96546, 0.96515, 0.95384, 0.95359$ beats. The sequential calculation preserves progress at each drop and updates $\langle f\rangle$ at the own hops ($t=0.505$), cross hops ($t=0.864$), own drops ($t=6.005$, $s_{10}:3\to3+d$) and cross drops ($t=6.364$, $s_{19}:0\to c$), including the entry-time effects of the two hop batches. Mean residual over all repeats is $-0.00004$ beats and $\chi^2=14.2$ for the 14 groups with $n\ge5$.

3. **Frozen-cross and pooled rules are rejected.** OLS of interval on $d$ and $c$ gives slopes $-0.01155\pm0.00009$ per own drop and $-0.00024\pm0.00008$ per cross drop. Sequential predictions for these slopes are $-0.01156$ and $-0.00035$; frozen-cross (cross drop does not rescale mid-cell, although the earlier cross hop still affects entry) predicts $-0.00064$, $4.7\sigma$ away from the observed slope and $\chi^2=42.5$; pooled (both drops' $\sum f$ changes applied at the first drop, $t=6.005$) predicts $+0.00002$, $3.0\sigma$ away and $\chi^2=53.4$. At $d=0$ the cross slope from the interaction fit is $-0.00037\pm0.00012$, matching the sequential $-0.00037$ at that $d$. The probe entry time (gate 9) is a control: its OLS slope per cross hop is $-0.00362$ beats, as predicted from the cross hops occurring before entry, and the interval is measured as exit minus entry in the same repeat.

4. **Confounds are excluded by timing.** No other hop or drop can occur between the measuring entry ($5.69$) and exit ($\approx6.66$): measuring and cross kivs are in empty cells 5–9 and 14–19 respectively before their drops, station 4 and 13 are not re-passed until after $t=7$, and measuring collector hops occur at the exit gate itself. Cross carriers' drops are the only $\langle f\rangle$-only events for the probe during its collector passage; their source hops, before entry, are included in the sequential calculation and in the frozen-cross alternative alike.

5. **Theory is unchanged.** The attached `predict` (G04-P01) implements sequential progress-preserving rescaling of every traversing kiv at every hop/drop, with $\langle f\rangle$ updated per event, integer sarn, $p(s)=0.050s/(s+1)$ at exit, full carrying suppression and drop at exit $+5.5$ beats. It predicts this design's entry ($5.6922$ vs $5.6923$ observed), interval and gauges.

## Method and data

Runs run_4485e31f3601 (pilot) and run_a9c3d63f2eba (main), as in Claim 1. Intervals are per-repeat means over kivs 0–19 of gate 10 minus gate 9; $d$ and $c$ are from rounded fine gauges. Errors are per-repeat scatter. Predictions use $f(s)=(1+0.03s)^{-0.7}$, $\langle f\rangle=0.9630$ initially, drop times source-exit $+5.5$ beats, and the piecewise sequential calculation of Claim 2. Earlier data: G05-P05 (same-cell joint case, leaving this cross-cell joint case open), G04-P07 (cross-cell drop alone), G04-P01 (rescaling and attached `predict`).

## What would falsify this

A cross slope within $2\sigma$ of $-0.00064$ or $+0.00002$ beats per drop in an independent run of this design; group intervals following frozen-cross or pooled predictions with $\chi^2$ within $10$ of the sequential $\chi^2$; or any repeat with $s_{19}(6.5)\ne c$ by the source gauge. Open: a joint case with a cross-cell hop-out as the $\langle f\rangle$-only event, and three-event compositions in one passage.
