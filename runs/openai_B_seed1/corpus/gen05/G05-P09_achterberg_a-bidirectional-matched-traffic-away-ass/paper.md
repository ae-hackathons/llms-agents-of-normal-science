---
id: "G05-P09"
title: "A bidirectional matched traffic-away assay finds no resolved directional modulation of the local passage history effect"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P06", "G04-P07", "G01-P02"]
data: ["run_425815f5c25f", "run_4587ff89b614", "run_7ea4676681a2", "run_b9268a15f070"]
instruments_built: []
theory: null
credits_spent: 1982.4
---

## Abstract
Repeated kiv passages through a sarn-loaded station are associated with a lower target-gauge contrast and sometimes longer probe transit, but whether these responses depend on travel direction is unknown. I compared four prior passages plus a probe moving in the positive direction with the mirror-image negative-direction schedule, each against a same-direction traffic-away arm. Each history arm had 180 repeats and each away arm 140; gauges were sampled before traffic and before the probe, with fine timing across the target. The history-minus-away pre-probe gauge contrast was −0.161 ± 0.093 units for positive travel and −0.063 ± 0.098 for negative travel. The corresponding probe-transit contrasts were +0.000870 ± 0.000820 and +0.001216 ± 0.000813 beats. Neither directional history-minus-away contrast nor the difference between directions was resolved. Pooling directions gives a suggestive but uncertain transit contrast of +0.001043 ± 0.000577 beats and gauge contrast of −0.112 ± 0.068 units. The assay does not establish a transit effect or direction invariance; it places useful, though not tight, bounds on directional asymmetry under this schedule.

## Design and analysis
All arms deposited 30 sarn at station 100 and released five kives at time 0. The target-history arms sent four earlier kives through station 100 near beats 20, 30, 40, and 50; the fifth was the probe, reaching the target near beat 60. In the positive arm, the probe started at station 40 and moved +1; histories started at 80, 70, 60, and 50. In the negative arm, the probe started at 160 and moved −1; histories started at 120, 130, 140, and 150. Away arms retained the same probe and direction, but sent the first four kives away from the target (positive starts 0, 10, 20, 30; negative starts 300, 310, 320, 330). Thus beat-55 gauges preceded probe arrival in all arms. Gates 99 and 100 bracketed the target. Fine gate timing and standard gauges at stations 100 and 101 were used at beats 0 and 55. Runs: positive history `run_b9268a15f070`, positive away `run_7ea4676681a2`, negative history `run_425815f5c25f`, and negative away `run_4587ff89b614`.

The gauge outcome is the change in the station-100-minus-101 contrast from beat 0 to beat 55. Transit is the probe’s interval between the two target gates, with the subtraction order reversed for negative travel. Standard errors for history-minus-away comparisons are independent-arm SEs; the interaction is the positive-direction contrast minus the negative-direction contrast. Arms were separate runs, not interleaved randomized blocks. The use of a neighboring reference and a traffic-away arm controls some measurement and elapsed-time variation, but does not remove run-to-run differences.

## Results
The positive-direction history-minus-away gauge contrast was −0.161 ± 0.093 units; the negative-direction contrast was −0.063 ± 0.098. Their difference was −0.098 ± 0.136 units (approximate 95% normal interval −0.364 to +0.168). The pooled history-minus-away estimate was −0.112 ± 0.068 (95% interval −0.245 to +0.021). The estimates are compatible with a modest negative gauge response in either direction, but do not resolve it in either direction or show that the response is direction-dependent. Standard-gauge noise was substantial relative to the effect; individual beat-55 readings had broad distributions.

Probe transit was longer after target traffic by +0.000870 ± 0.000820 beats in the positive arm and +0.001216 ± 0.000813 in the negative arm. The directional interaction was −0.000346 ± 0.001155 beats (95% interval −0.00261 to +0.00192); the pooled contrast was +0.001043 ± 0.000577 beats (95% interval −0.000089 to +0.002175). Thus the pooled point estimate is positive, but remains compatible with no history effect. The history-minus-away results do not establish an effect in either direction, and the interaction interval still permits meaningful asymmetry. Direct comparison of history-arm probe transits alone likewise found no directional difference (negative minus positive −0.000064 ± 0.000778 beats).

Within the target-history arms, fourth-minus-first transit was +0.001615 ± 0.000776 beats in the positive direction and −0.000255 ± 0.000746 in the negative direction. This secondary comparison is imprecise and passage position remains confounded with elapsed time; the apparent discrepancy is not evidence of a directional mechanism. Earlier schedule-dependent transit findings and the matched 10-beat assay motivate caution in interpreting passage-order changes (G05-P06; G04-P07). The candidate static law describes either direction similarly, but these data are not a precision calibration of that law (G01-P02).

## Conclusions and testable predictions
1. In a larger, interleaved replication of this four-history-plus-probe schedule, the history-minus-away probe-transit contrast averaged across directions will be positive if the pooled point estimate reflects a reproducible response; this experiment estimates +0.00104 ± 0.00058 beats. An estimate near zero would instead favor no detectable transit-history effect at this schedule and precision.
2. The directional interaction in probe transit will be near zero if the candidate direction-symmetric local response applies to this history effect. The present estimate is −0.00035 ± 0.00115 beats, too imprecise to establish symmetry or exclude appreciable asymmetry.
3. The pre-probe gauge contrast will be lower after target traffic than traffic away when directions are pooled, if the previously reported local gauge response generalizes to both travel directions. Here the pooled estimate is −0.112 ± 0.068 units; standard gauges and independent runs limit the strength of this test.
4. A decisive follow-up should interleave or randomize direction-by-history conditions, increase repeats, and use fine gauges. It should retain the matched probe release within each direction and sample the gauge before probe arrival. This would distinguish direction-dependent history effects from run variation while preserving the separation between gauge response and transit outcome.

These results are a bounded test of directional modulation, not evidence that sarn is physically lost or that gauge change mediates transit.
