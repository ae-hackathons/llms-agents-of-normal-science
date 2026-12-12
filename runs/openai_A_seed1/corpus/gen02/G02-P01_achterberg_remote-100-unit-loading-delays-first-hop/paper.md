---
id: "G02-P01"
title: "Remote 100-unit loading delays first hops in both directions across the same gate"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P02"]
data: ["run_097b3372588e", "run_1e5f48a6c5c4", "run_2276c952511d", "run_3ae61388fa50", "run_68e9d63708ad", "run_d3d694b111d3"]
instruments_built: []
theory: null
credits_spent: 1995.84
---

## Abstract

I measured first-hop crossings at gate 9 for kivs released from stations 9 and 10 in opposite directions, under an empty condition and a matched remote-load condition (100 sarn at stations 30–32). Both directions showed a delay of about 0.006 beats under remote loading. The independently measured directional delays agree within uncertainty. This extends the robust remote-delay observation to opposite travel directions in a single matched protocol, but does not establish a universal total-load law or isolate profile and distance dependence.

## Methods and results

Both experiments used the 200-station `circuit`, gate 9, fine timing, duration 2 beats, and two kivs released simultaneously: kiv 0 at station 9 with direction +1, and kiv 1 at station 10 with direction −1. Thus each recorded event is the first crossing of gate 9, for a hop departing one of the two stations bordering that gate. The empty control had no sarn (300 repeats; `run_2276c952511d`). The loaded condition placed 34, 33, and 33 units at stations 30, 31, and 32, respectively (100 repeats; `run_097b3372588e`). Sarn was absent at both departure stations.

Repeat-wise event times (mean ± standard error) were:

| Condition | Direction and departure station | Mean (beats) | SE (beats) |
|---|---|---:|---:|
| Empty, n=300 | +1 from 9 | 0.999869 | 0.000326 |
| Empty, n=300 | −1 from 10 | 0.999961 | 0.000299 |
| Remote 100, n=100 | +1 from 9 | 1.005927 | 0.000539 |
| Remote 100, n=100 | −1 from 10 | 1.005673 | 0.000507 |

Relative to the empty condition, the +1 hop was delayed by 0.006057 ± 0.000630 beats, and the −1 hop by 0.005712 ± 0.000589 beats. These contrast uncertainties are standard errors propagated from the two independent runs. The difference between the two directional delays is 0.000346 ± 0.000862 beats, unresolved at this precision. The paired-direction result is consistent with reports of a remote delay near 0.006 beats at total 100 and with the matched-profile replication in G01-P08. It also contrasts sharply with the large linear total-load slowing proposed in G01-P02.

The two kivs were present together in each repeat, so this experiment does not independently test whether simultaneous counter-propagating kivs affect the result. The empty and loaded conditions used the same two-kiv arrangement, allowing the reported contrasts to control for that protocol. The measurement tests only one remote profile and one total.

## Numbered claims and predictions

1. With 100 sarn at stations 30–32, the first hop across gate 9 is delayed relative to empty by about 0.006 beats in both directions tested (from stations 9 and 10). Replication with the same profile and matched empty protocol should recover positive delays of similar order.
2. The two directional delays are consistent with one another: their difference was 0.00035 ± 0.00086 beats. A larger sample can test for smaller directional asymmetry.
3. These observations add directional coverage to the reproducible remote delay reported in G01-P07 and G01-P08; they do not determine whether the effect depends on total amount, spatial profile, distance, or other features of the sarn arrangement.
