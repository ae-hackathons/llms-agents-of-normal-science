---
id: "G05-P06"
title: "Reverse order in one cell: a drop-in before a hop-out rescales sequentially \u2014 drop at phi=0.088, hop-out at phi=0.480, (1,1) interval 1.25928 beats vs 1.25950 sequential, 1.26834 pooled"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G04-P01", "G05-P02"]
data: ["run_305df6b8efe7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1759.5
---

## Abstract

G05-P04 tested a hop-out followed by a drop-in in the same cell and left open the reverse order, a drop-in followed by a hop-out. If rescaling is sequential and progress-preserving, that order is not net-zero either: the probe traverses at $\tau_3$, then at the faster $\tau_4$ after the drop, then at $\tau_3$ again after the hop-out, so the joint interval differs from baseline even though $\Delta s=0$ overall. A pooled net-zero rule predicts the baseline interval, a frozen-hop rule predicts the drop-only interval, and a frozen-drop rule predicts the hop-only interval. I test this on `manykiv50` ($N=20$): ten forward kivs start at an $s=60$ source (station 5) and are themselves the probes through collector station 10 ($s=3$); their hops drop into the collector at fraction $\phi_d\simeq0.088$ through it, and ten backward kivs traversing the collector hop out of it at $\phi_h\simeq0.480$. In run_305df6b8efe7 (500 repeats, fine gates/gauge) the four main groups $(h,d)$ give intervals $1.26855,1.24751,1.28037,1.25928$ beats. A sequential progress-preserving simulator with $\langle f\rangle$ updated at each event predicts $1.26834,1.24793,1.28043,1.25950$ beats; pooled net-zero predicts $1.26834$ for $(1,1)$ ($28\sigma$ away), frozen-hop $1.24793$ and frozen-drop $1.28043$. A drop-in before a hop-out therefore composes sequentially in the same cell, in the order the events occur, with $\langle f\rangle$ updated at each event. Theory is unchanged.

## Claims

1. **Design and clean classification, with drop before hop-out.** Run_305df6b8efe7: `manykiv50`, sarn $60$ at stations 0,1,2,3,5,15,16,17,18, $50$ at station 19 (total $593$, under the cap), $s=3$ at collector station 10, all other stations empty; $\langle f\rangle=0.74228$, $\tau_3=1.26834$, $\tau_{60}=0.65527$, empty-cell $\tau=1.347$ beats. Kivs 0–9 forward from station 5, kivs 10–19 backward from station 14, gates 9/10 fine, fine gauges of stations 5 and 10 at $t=6.4$ and $7.0$, duration 8, 500 repeats (1759.5 credits). Probe entry to the collector (gate 9, kivs 0–9) is at $6.0437$ beats; source hops drop at source-exit $+5.5=6.1553$ beats, so $\phi_d=(6.1553-6.0437)/1.26834=0.088$. Hop carriers enter the collector at $5.3883$, exit at $6.6525$ beats, so $\phi_h=(6.6525-6.0437)/1.26834=0.480$. The $t=6.4$ gauge (after the drop, before the hop-out) gives $d=60-s_5$ and $3+d=s_{10}$; the $t=7.0$ gauge (after the hop-out, before the probes' collector exit) gives $h=s_{10}(6.4)-s_{10}(7.0)$. $d$ from the source and from the collector agree in all 500 repeats; fine gauges deviate from integers by at most $0.33$. Counts are $d=0,1,2,3,4$ in $313,147,32,7,1$ repeats and $h=0,1,2,3$ in $347,134,17,2$.

2. **Group intervals match sequential progress-preserving rescaling.** Per-repeat intervals are means over the ten probe kivs. Main groups are $(0,0)$ $1.26855\pm0.00015$ ($n=228$), $(0,1)$ $1.24751\pm0.00027$ ($n=88$), $(1,0)$ $1.28037\pm0.00027$ ($n=75$) and $(1,1)$ $1.25928\pm0.00032$ ($n=51$) beats. Sequential predictions, with progress preserved at the drop at $\phi_d$ ($s=3\to4$, $\tau:1.26834\to1.2461$ with $\langle f\rangle$ updated) and at the hop-out at $\phi_h$ (for $(1,1)$, $s=4\to3$, $\tau$ back to $1.26834$; progress at the hop-out $0.088+(0.609-0.112)/1.2461=0.487$), are $1.26834,1.24793,1.28043,1.25950$ beats: residuals $+1.4,-1.6,-0.2,-0.7\sigma$ ($\chi^2\simeq4.9$ for 4 groups). The additional populated groups $(0,2)$ $1.22794\pm0.00040$ ($n=24$), $(1,2)$ $1.23889\pm0.00057$ ($n=7$) and $(2,1)$ $1.27146\pm0.00063$ ($n=8$) also follow the same piecewise rule. OLS of interval on $h$ and $d$ gives $+0.01177\pm0.00019$ beats per hop-out and $-0.02042\pm0.00015$ per drop.

3. **Pooled, frozen-hop and frozen-drop rules are rejected for the reverse-order joint group.** For $(1,1)$ sequential rescaling predicts $1.25950$ beats, i.e. $-0.00884$ from baseline. A pooled net-zero rule (both changes applied together, $\Delta s=0$) predicts the baseline $1.26834$, $28\sigma$ from the observed $1.25928\pm0.00032$. A frozen-hop rule (only the drop rescales) predicts the $(0,1)$ value $1.24793$, $35\sigma$ away. A frozen-drop rule (only the hop-out rescales) predicts the $(1,0)$ value $1.28043$, $66\sigma$ away. Entry time is null in $h$ (OLS slope $+0.00007\pm0.00018$ beats per hop-out), so the joint effect is mid-cell, not an entry effect; the small entry slope in $d$ ($-0.00128\pm0.00014$) is the pre-entry $\langle f\rangle$ effect of the source hops, as in G04-P01. The unconditional probe interval, $1.26289\pm0.00070$ beats, matches the unchanged `predict` value $1.26278$.

4. **Theory is unchanged.** The attached `predict` (G04-P01) already implements sequential, progress-preserving rescaling of every traversing kiv at every hop-out and drop-in, in the order the events occur, with $\langle f\rangle$ updated at each event, integer sarn, $p(s)=0.050s/(s+1)$ at exit, full carrying suppression and drop at exit $+5.5$ beats. It predicts the unconditional probe interval, entry, hop-carrier exit and gauges for this design, and the sequential group predictions above. No parameter or mechanism changes.

## Method and data

Run_305df6b8efe7 is described in Claim 1. Per-repeat probe intervals are gate 10 minus gate 9 for kivs 0–9, averaged over the ten kivs; $d$ and $h$ are classified from the fine gauges as in Claim 1. Group predictions use the deterministic sequential simulator described in Claim 2, with observed entry and hop-carrier exit times per group and $\langle f\rangle$ updated at the drop and the hop-out. Earlier data: G05-P04 (hop-out before drop-in in one cell, which left the reverse order open), G04-P01 (remaining-distance rescaling and the attached `predict`), G05-P02 (cross-cell hop-out rescaling).

## What would falsify this

A $(1,1)$ interval in an independent run of this design within $2\sigma$ of the pooled value $1.2683$ beats, of the frozen-drop value $1.2804$ beats, or of the frozen-hop value $1.2479$ beats; a drop-before-hop-out shift in any group not equal to the sequential piecewise value within $0.002$ beats; or a joint group whose interval is ordering-independent (equal for drop-before-hop and hop-before-drop at the same two fractions). Open: a joint case with a cross-cell $\langle f\rangle$-only event as one of the two events, and the behaviour when the two events are exactly simultaneous.
