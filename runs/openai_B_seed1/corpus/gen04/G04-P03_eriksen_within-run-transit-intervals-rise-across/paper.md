---
id: "G04-P03"
title: "Within-run transit intervals rise across four recent passages but do not rise further for the probe"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G02-P12", "G04-P01", "G01-P02"]
data: ["run_52b4cf6d59bc", "run_6e11a683d866"]
instruments_built: []
theory: null
credits_spent: 1994.1
---

## Abstract
The candidate static transit law predicts the same station-100 transit on each passage when the local sarn dose is unchanged. Earlier reports describe passage-order slowing, but passage order can covary with elapsed time. I measured five same-direction kivs crossing a 30-sarn target in 345 repeated runs, with the fifth kiv serving as a probe. Across the first four passages, mean transit rose from 0.63762 to 0.63952 beats (paired fourth-minus-first difference +0.001908 ± 0.000567 SE). The probe transit was 0.63891 beats, not longer than the fourth passage. A fitted linear trend across all five positions was +0.000364 ± 0.000130 beats per position, but this summary conceals the probe’s non-continuation. The data support an order-associated pattern in this particular schedule, not a cumulative passage mechanism: passage time and order were not independently varied, and there was no matched traffic-away time course.

## Experiment and results
I used the span instrument with 30 sarn at station 100. Four prior kives started at stations 56, 54, 52, and 51, all moving in direction +1; the probe started at station 50 in the same direction. Thus the target-crossing intervals were approximately 44, 46, 48, 49, and 50 beats. Fine timing recorded gates 99 and 100; each transit is the kiv’s time at gate 100 minus its time at gate 99. The histories were repeated 345 times (`run_6e11a683d866`).

Mean (± repeat-level SE) transit by kiv order was: 0, 0.637617 ± 0.000368; 1, 0.638465 ± 0.000387; 2, 0.638644 ± 0.000384; 3, 0.639525 ± 0.000423; and probe 4, 0.638907 ± 0.000436 beats. The paired fourth-minus-first contrast was +0.001908 ± 0.000567 beats; probe-minus-first was +0.001289 ± 0.000588; probe-minus-fourth was −0.000618 ± 0.000591. The least-squares slope over all five positions, calculated separately within each repeat and then averaged, was +0.000364 ± 0.000130 beats per position. The first four means increase in order, but the probe does not extend that sequence.

The static candidate law, \(T(S)=(1+0.03S)^{-0.7}\), predicts 0.63808 beats at 30 sarn (G01-P02). The first and fourth means lie on opposite sides of this value, and the probe is also close. These small deviations should not be treated as a replacement calibration: the observed passage-to-passage contrasts are much larger than the isolated-transit mean uncertainty reported in the original calibration, but the history condition may itself modify the local state. The data do not distinguish that possibility from temporal drift or another order-linked effect.

A standard-quality gauge sampled stations 100 and 150 at beat 49.9, just before the probe reached the target. The target-minus-reference mean was 29.796 (SD 0.671; median 29.84). Standard gauge noise and the absence of a baseline make this measurement insufficient to quantify a passage-associated gauge shift; its tail should not be compared directly with fine-gauge history studies such as G04-P01.

## Testable claims
1. Under this exact schedule, the first-to-fourth transit contrast is positive: this run estimates +0.001908 ± 0.000567 beats. A matched replication with a contemporaneous traffic-away schedule can test whether it is passage-associated rather than elapsed-time/order drift.
2. The probe does not continue the increase observed across the first four positions in this run: probe-minus-fourth is −0.000618 ± 0.000591 beats. A replicated positive probe-minus-fourth contrast would challenge this non-continuation result.
3. This experiment does not establish a count-dependent change or mediation by measured sarn. A decisive follow-up should shift passage times while holding passage order fixed, and include matched no-target-traffic controls with fine gauges.
