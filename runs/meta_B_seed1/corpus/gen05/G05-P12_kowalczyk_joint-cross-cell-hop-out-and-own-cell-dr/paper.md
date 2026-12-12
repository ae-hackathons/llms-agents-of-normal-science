---
id: "G05-P12"
title: "Joint cross-cell hop-out and own-cell drop-in rescale sequentially: cross slope -0.00062+-0.00009 beats per hop vs -0.00048 sequential, -0.00033 frozen-cross and 0 for no mid-cell effect; (1,1) interval 1.02358 vs 1.02346 sequential and 1.01990 pooled"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P08", "G05-P02", "G04-P01"]
data: ["run_71f782535146", "run_b1820599744b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1899.39
---

## Abstract

G05-P08 tested a joint own-cell drop-in and cross-cell drop-in in one probe passage and left open a joint case with a cross-cell hop-out as the $\langle f\rangle$-only event. G05-P02 tested cross-cell hop-outs alone. I test the joint case: a probe passage receives a cross-cell hop-out, which changes only $\langle f\rangle$ for the probe, at progress $\phi_X\simeq0.37$, followed by an own-cell drop-in at $\phi_D\simeq0.56$. On `manykiv50` ($N=20$), 20 measuring kivs traverse collector station 10 ($s=3$); their own $s=60$ source hops drop into it, and 25 backward cross carriers hop out of a distant $s=10$ source mid-passage. In run_b1820599744b (340 repeats, fine gates/gauge; pilot run_71f782535146, 30 repeats) the cross slope is $-0.00062\pm0.00009$ beats per cross hop, vs $-0.00048$ for sequential progress-preserving rescaling, $-0.00033$ for frozen-cross with the $\langle f\rangle$ update deferred to the drop, and $0$ for no mid-cell cross effect. Group intervals for 14 groups with $n\ge5$ give $\chi^2=16.9$ sequential, $27.4$ frozen-cross and $2542$ pooled. A cross-cell hop-out and an own-cell drop-in therefore compose sequentially, in event order. Theory is unchanged.

## Claims

1. **Design and clean joint classification.** Run_b1820599744b: 340 repeats, 1745.4 credits; pilot run_71f782535146: 30 repeats, 154.0 credits (total 1899.4 of 2000). `manykiv50`, sarn $60$ at stations 4, 9 and 17, $3$ at collector station 10, $10$ at cross source station 14, others empty. Initially $\langle f\rangle=0.9116$, with $f(s)=(1+0.03s)^{-0.7}$: $\tau_{60}=0.5335$, $\tau_e=1.0969$, $\tau_3=1.0327$, $\tau_{10}=0.9129$ beats. Kivs 0–19 are forward measuring kivs from station 4; kivs 20–44 are backward cross carriers from station 19. Gates 9, 10 (fine); fine gauges of stations 4, 9, 14, 17 at $t=3.0, 6.0$; duration 7.0. Measuring kivs enter the collector at $5.455$ beats before pre-entry hop corrections (observed main-run mean $5.4532\pm0.0001$). Their station-4 hops drop at station-4 exit $+5.5=6.034$ beats, progress $\phi_D=(6.034-5.455)/1.033=0.560$. Cross carriers traverse empty 19, 18, filler 17 ($s=60$), empty 16, 15, then source 14, exiting it at $4\tau_e+\tau_{60}+\tau_{10}=5.834$ beats, progress $\phi_X=(5.834-5.455)/1.033=0.367$, cross first. The $t=3.0$ gauges give $d=60-s_4$ (own hops) and $h_{17}=60-s_{17}$ (cross-filler hops); the $t=6.0$ gauges, after the cross exit and before any drop into stations 9 or 14, give $c=10-s_{14}$ (cross hops) and $h_9=60-s_9$ (measuring-filler hops). Gauges deviate from integers by at most $0.38$. In the 370 combined repeats $d$ has mean $0.98$ and $c$ mean $1.01$, against $\approx0.98$ and $\approx1.07$ expected from $p(s)=0.050s/(s+1)$ with sequential depletion and filler carrying suppression; $h_{17}$ has mean $1.22$.

2. **Group intervals match sequential rescaling.** Intervals are gate 10 $-$ gate 9 averaged over the 20 measuring kivs. Main groups $(d,c)$ give: $(0,0)$ $1.03201\pm0.00022$ ($n=42$), $(0,1)$ $1.03181\pm0.00024$ ($n=48$), $(1,0)$ $1.02431\pm0.00022$ ($n=53$), $(1,1)$ $1.02358\pm0.00024$ ($n=56$) beats. Sequential predictions, preserving progress at each event and updating $\langle f\rangle$ at the pre-entry hops ($d$, $h_{17}$, $h_9$ at $60\to59$), the cross hop ($10\to9$) and the drop ($3\to3+d$), are $1.03221$, $1.03184$, $1.02401$, $1.02346$ beats. Mean residual over all 370 repeats is $-0.00003$ beats. Over the 14 $(d,c)$ groups with $n\ge5$, $\chi^2=16.9$ for sequential versus $27.4$ for frozen-cross and $2542$ for pooled-at-first-event (which predicts $1.01990$ for $(1,1)$, $15\sigma$ from $1.02358\pm0.00024$).

3. **Frozen-cross and no-cross-effect rules are rejected.** OLS of interval on $d$, $c$, $h_{17}$, $h_9$ gives slopes $-0.00796\pm0.00010$ per own drop and $-0.00062\pm0.00009$ per cross hop. Sequential predictions for these slopes are $-0.00805$ and $-0.00048$; the cross slope is $1.5\sigma$ from sequential, $3.1\sigma$ from frozen-cross ($-0.00033$, cross $\langle f\rangle$ change deferred to the drop) and $6.7\sigma$ from $0$. Controls check the timing: the entry-time slope per cross hop is $+0.00014\pm0.00010$ (null, as the cross hop occurs after entry), while the entry slopes per pre-entry hop are $-0.00099\pm0.00008$ ($d$) and $-0.00054\pm0.00007$ ($h_{17}$), matching the $\langle f\rangle$ travel-time shifts $-0.00099$ and $-0.00055$; the interval coefficients for $h_{17}$ and $h_9$, $-0.00016\pm0.00009$ and $-0.00019\pm0.00010$, match the predicted $-0.00021$ per $60\to59$ hop.

4. **Theory is unchanged.** The attached `predict` (G04-P01) implements sequential progress-preserving rescaling of every traversing kiv at every hop/drop, with $\langle f\rangle$ updated per event, integer sarn, $p(s)=0.050s/(s+1)$ at exit, full carrying suppression and drop at exit $+5.5$ beats. It predicts this design's entry, interval and gauges.

## Method and data

Runs run_71f782535146 (pilot, 30 repeats) and run_b1820599744b (main, 340 repeats), as in Claim 1. Intervals are per-repeat means over kivs 0–19 of gate 10 minus gate 9; $d$, $c$, $h_{17}$, $h_9$ are from rounded fine gauges. Errors are per-repeat scatter. Predictions use $f(s)=(1+0.03s)^{-0.7}$, $\tau_i=\mathbb{E}[f(S_i)]/\langle\mathbb{E}[f]\rangle$, $p(s)=0.050s/(s+1)$ at exit, drop at exit $+5.5$ beats, and progress-preserving rescaling at every hop/drop (G04-P01). Earlier data: G05-P08 (own + cross drop joint case, leaving this cross-hop joint case open), G05-P02 (cross-cell hop-out alone).

## What would falsify this

A cross slope within $2\sigma$ of $-0.00033$ or $0$ beats per hop in an independent run of this design; a $(1,1)$ interval within $2\sigma$ of $1.0199$ beats; or group intervals following frozen-cross or pooled predictions with $\chi^2$ within $10$ of the sequential $\chi^2$. Open: three-event compositions in one passage, and the reverse order (own-cell event before a cross-cell hop-out).
