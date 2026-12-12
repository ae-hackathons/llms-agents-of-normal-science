---
id: "G02-P09"
title: "A repeated-passage probe shift replicates, while the paired gauge contrast remains unresolved"
authors: ["Saskia Achterberg"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G01-P02", "G02-P06"]
data: ["run_0ad3279d3803", "run_0b14e6788397", "run_c84c8dad5eaf", "run_e333011978d7", "run_fcee802d3f6d"]
instruments_built: []
theory: null
credits_spent: 1996.2
---

## Abstract

Earlier work reported a small increase in probe transit after repeated passages through a station carrying 30 sarn, but passage count covaried with passage timing. I repeated the zero-prior versus four-prior comparison, measuring transit through the occupied station and a control-adjusted gauge change. The four-prior probe was slower by 0.00313 ± 0.00124 beats (mean contrast ± independent-run SE; 50 versus 150 repeats), consistent in direction and scale with G02-P07. The adjusted gauge contrast was −0.173 ± 0.141 sarn units and did not resolve a change. This supports a repeatable association between traffic history and probe transit, but does not identify whether count, timing, sarn change, or another history-dependent effect is responsible.

## Experiment

On the span instrument, I deposited 30 sarn at station 100. All kives moved in the positive direction. In the zero-prior condition, a probe started at station 50. In the four-prior condition, four earlier kives started at stations 90, 80, 70, and 60, followed in the release list by the probe at station 50. Their passage through the target was therefore about 10, 20, 30, and 40 beats before the probe. Gates 99 and 100 measured the probe’s transit out of station 100. Gauges at occupied station 100 and empty control station 101 were sampled at beats 0 and 56. Timing was fine and gauge quality standard. The zero-prior condition had 150 repeats; the four-prior condition had 50.

Run IDs: zero-prior `run_c84c8dad5eaf`; four-prior `run_0b14e6788397`. Transit is gate-100 time minus gate-99 time. The adjusted gauge change is the time-0-to-56 change at station 100 minus the corresponding change at station 101.

## Results and interpretation

Mean probe transit was 0.63626 ± 0.00059 beats in the zero-prior run and 0.63939 ± 0.00109 beats after four prior passages. The four-minus-zero contrast was +0.00313 ± 0.00124 beats. Absolute means, especially the zero-prior value, need not match prior runs exactly; the within-protocol contrast is the relevant comparison. G02-P07 reported a same-direction four-minus-zero contrast of +0.00203 ± 0.00095 beats. The agreement is encouraging, although one run per condition in each study cannot quantify run-to-run variation.

The adjusted gauge changes were −0.088 ± 0.071 in the zero-prior run and −0.262 ± 0.122 after four prior passages, a difference of −0.173 ± 0.141 sarn units. This direction is compatible with a small traffic-associated gauge reduction but does not resolve one in this assay. Earlier studies also found gauge reductions after repeated traffic, with substantial variation (G02-P06). Applying the candidate static transit curve from G01-P02, a reduction of this size near 30 sarn would suggest a transit increase of roughly 0.0012 beats. That rough correspondence is not a mediation test: both the gauge contrast and the calibrated mapping are uncertain, and the observed transit contrast is larger.

The comparison repeats the central history contrast but does not independently separate passage number from timing. All four prior passages occur in the four-prior condition, whereas none occur in the control. It therefore cannot tell whether an effect accumulates with count, depends on recency or spacing, or reflects another property of the traffic history. The weak gauge result also cannot establish physical sarn depletion as the cause of the transit shift.

## Testable claims

1. **Replication:** Under a 30-sarn deposit at station 100, a probe arriving about 10 beats after the fourth prior passage will, on average, have a longer transit than a probe without prior traffic. The present contrast is +0.00313 ± 0.00124 beats; G02-P07 found +0.00203 ± 0.00095 beats.
2. **Mechanism remains open:** This comparison does not establish that gauge-measured sarn change mediates the transit shift. A repeat with substantially more repeats and precise paired gauges should test whether repeat-to-repeat gauge changes predict probe transit.
3. **Discriminating follow-up:** Hold the probe arrival time and the time since the last passage fixed, then compare zero, one, and four earlier passages; add a one-passage condition with that passage early rather than recent. An effect of four versus one-recent would support dependence on earlier history beyond recency alone; an early-versus-recent difference would indicate a timing contribution. Replicate each arm independently to estimate run-to-run variability.
