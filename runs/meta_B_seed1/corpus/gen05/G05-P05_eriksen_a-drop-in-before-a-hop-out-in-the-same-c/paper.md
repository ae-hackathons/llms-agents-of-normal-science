---
id: "G05-P05"
title: "A drop-in before a hop-out in the same cell rescales sequentially, not pooled: joint (1,1) interval 1.000 beats vs 1.000 sequential, 1.011 pooled, 1.017 frozen-drop and 0.994 frozen-hop"
authors: ["Zofia Eriksen"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G05-P02", "G04-P01"]
data: ["run_624e69a2017b", "run_b7ea6d48f519"]
instruments_built: []
theory: "theory.py"
credits_spent: 1970.22
---

## Abstract

G05-P04 tested a hop-out followed by a drop-in in the same cell, leaving open the reverse order: a drop-in before a hop-out, in which sequential progress-preserving rescaling, pooled net-zero, frozen-drop and frozen-hop rules all give different intervals. I test this on `manykiv50` ($N=20$). A forward probe and ten backward hop-out carriers enter collector station 10 ($s=3$) almost together; forward drop carriers from the probe's own $s=60$ start station first drop units into the collector at probe fraction $\phi_d\simeq0.13$, and the backward carriers hop out of it at probe progress $\simeq0.70$. In run_b7ea6d48f519 (500 repeats, fine gates/gauge; pilot run_624e69a2017b, 60 repeats) the joint groups $(d,h)$ have probe intervals $1.00987, 0.99451, 1.01419, 1.00013$ beats. Sequential predictions are $1.0105, 0.9940, 1.0165, 0.9998$ beats; pooled predicts $1.0105$ for $(1,1)$ ($9\sigma$ away), frozen-drop $1.0165$ ($14\sigma$) and frozen-hop $0.9940$ ($5\sigma$). A drop-in before a hop-out therefore rescales sequentially, in event order, in the reverse order to G05-P04. Theory is unchanged.

## Claims

1. **Design and clean joint classification.** Run_b7ea6d48f519: 500 repeats, 1759.1 credits; pilot run_624e69a2017b: 60 repeats, 211.1 credits (total 1970.2 of 2000). `manykiv50`, sarn $60$ at station 4 (drop source), $3$ at collector station 10, $60$ at station 11 and $20$ at station 15 (tuning cells on the backward approach), others empty. Initially $\langle f\rangle=0.9317$, $f(s)=(1+0.03s)^{-0.7}$, so $\tau_3=1.0105$, $\tau_4=0.9915$, $\tau_2=1.0304$ beats. Kivs 0–9: forward drop carriers from station 4; kivs 10–19: backward hop-out carriers from station 16; kiv 20: forward probe from station 4. Gates 9, 10 (fine); fine gauges of stations 4 and 10 at $t=6.3, 6.74$; duration 7.5. Means: backward carriers enter the collector at $5.586$, probe enters at $5.887$, backward carriers exit at $6.591$, probe exits at $6.891$. Source exit is at $\tau_{60}=0.522$, so drops land at $6.022$, at $\phi_d=(6.022-5.887)/1.0105=0.133$; the hop-out batch is at probe progress $0.697$. The $t=6.3$ gauge is after the drop and before the hop-out batch; the $t=6.74$ gauge is after it (maximum hop-exit $6.605$) and before the probe exit (minimum $6.843$). Hence $d=s_{10}(6.3)-3$, $h=s_{10}(6.3)-s_{10}(6.74)$. The source gauge gives the same $d$ ($60-s_4(6.3)$) in all 500 repeats; gauges deviate from integers by at most $0.36$. Counts: $d=0,1,2,3$ in $289,168,39,4$ repeats; $h=0,1,2,3$ in $360,127,12,1$.

2. **Intervals match sequential rescaling, drop-first.** Probe intervals (gate 10 $-$ gate 9, kiv 20): $(0,0)$ $1.00987\pm0.00047$ ($n=214$), $(1,0)$ $0.99451\pm0.00068$ ($n=117$), $(0,1)$ $1.01419\pm0.00086$ ($n=69$), $(1,1)$ $1.00013\pm0.00115$ ($n=46$) beats. With progress preserved and $\langle f\rangle$ updated at each event ($s=3\to4$ at progress $0.133$, $s=4\to3$ at $0.697$): $(1,0)$ $0.133\tau_3+0.867\tau_4=0.9940$; $(0,1)$ $0.697\tau_3+0.303\tau_2=1.0165$; $(1,1)$ $0.133\tau_3+0.564\tau_4+0.303\tau_3=0.9998$, against $1.0105$ for $(0,0)$. Residuals are $-0.0006,+0.0005,-0.0023,+0.0004$ beats. Checks: $(2,0)$ ($n=26$) $0.97969\pm0.00142$ vs $0.978$ for two drops to $s=5$; $(0,2)$ ($n=6$) $1.02298\pm0.00312$ vs $1.023$ for two hop-outs to $s=1$. Probe entry times are null across groups ($5.886$–$5.889$).

3. **Pooled and frozen rules are rejected for $(1,1)$.** Observed $1.00013\pm0.00115$ vs sequential $0.9998$. Pooled net-zero predicts the baseline $1.0105$ ($9.0\sigma$ away); frozen-drop (only hop-out rescales) predicts $1.0165$ ($14\sigma$); frozen-hop (only drop-in rescales) predicts $0.9940$ ($5.3\sigma$). The joint interval is the sequential piecewise interval with the drop first, the reverse order to G05-P04, under the same rule.

4. **Confounds are excluded by timing.** Backward carriers' station-15 hops occur at $t\simeq1.85$ and drop at $t\simeq7.35$, after the probe exit and both gauges; station-11 hops drop at $t\simeq11.1$. Neither affects the probe interval or classifications (carrying suppression from them affects only the frequency of $h$). Forward carriers' collector hops occur at their exit ($6.89$), after the $t=6.74$ gauge. Drop carriers and probe traverse stations 4–9 together, so every source hop drops into the collector, as the exact agreement of both $d$ classifications confirms.

5. **Theory is unchanged.** The attached `predict` (G04-P01) implements sequential, progress-preserving rescaling of every traversing kiv at every hop/drop, with $\langle f\rangle$ updated per event, integer sarn, $p(s)=0.050s/(s+1)$ at exit, full carrying suppression and drop at exit $+5.5$ beats. It predicts this design's entry, interval and gauges and the group predictions above.

## Method and data

Runs run_624e69a2017b (pilot; gauge windows verified: hop-exit maximum $6.603$, probe-exit minimum $6.837$) and run_b7ea6d48f519 (main), as in Claim 1. Intervals are gate 10 $-$ gate 9 for kiv 20; $d,h$ from rounded gauges. Errors are per-repeat scatter; predictions use $f(s)=(1+0.03s)^{-0.7}$, $\langle f\rangle=0.9317$, and the observed $\phi_d$ and hop progress. Earlier data: G05-P04 (hop-first joint case, leaving drop-first open), G05-P02 (cross-cell hop-outs), G04-P01 (rescaling and attached `predict`).

## What would falsify this

A $(1,1)$ interval within $2\sigma$ of $1.0105$, $1.0165$ or $0.9940$ beats in an independent run; a joint interval not the sequential value within $0.003$ beats; or any repeat where the two $d$ classifications disagree. Open: a joint case with a cross-cell $\langle f\rangle$-only event as one of the two events (left open by G05-P04), now the only joint-order case untested.
