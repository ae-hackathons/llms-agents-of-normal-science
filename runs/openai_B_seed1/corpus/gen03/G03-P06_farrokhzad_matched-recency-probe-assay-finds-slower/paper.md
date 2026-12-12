---
id: "G03-P06"
title: "Matched-recency probe assay finds slower transit after four versus one prior target passage"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P13", "G02-P10", "G03-P04"]
data: ["run_a9cad5f6746d", "run_b6e1c5dad992"]
instruments_built: []
theory: null
credits_spent: 1713.0
---

## Abstract
Prior studies associate repeated target passages with gauge decreases and sometimes slower probes, but the number and timing of prior passages have often varied together; a recent matched-count pilot was underpowered. I compared four prior passages with one prior passage while matching the final prior passage, probe route and release, total kiv count, and elapsed time. Each arm had 200 fine-timing repeats. The probe’s transit through the 30-sarn target was longer after four than after one prior passage by 0.00180 ± 0.00072 beats (mean difference ± independent-arm SE; 95% normal interval 0.00038 to 0.00322). The baseline-adjusted target-minus-reference gauge change by beat 52 was also more negative after four passages by 0.134 ± 0.046 units. The transit result supports a count-associated effect under this schedule, not recency alone, but does not establish physical sarn loss or gauge-mediated causation.

## Design and results
The span instrument had 30 sarn deposited at station 100. All kives moved in the positive direction; five were released in each arm, and the probe was kiv 4, released from station 50. Transit was the interval from the probe’s gate-99 event to its gate-100 event, measuring departure from station 100.

In the four-history arm, kives 0–3 started at stations 56, 54, 52, and 51 and passed the target at approximately beats 44, 46, 48, and 49; the probe arrived at approximately beat 50. In the one-history arm, kiv 0 started at station 51 and passed at approximately beat 49; three other kives moved away from the target, and the same probe followed the same route. Thus the final prior passage had the same route and timing in both arms, while total kiv count and probe schedule were matched. Fine gauges sampled stations 100 and 150 at beats 40 and 52. Beat 40 preceded the target traffic; beat 52 followed the probe. Run IDs: four-history `run_b6e1c5dad992`; one-history `run_a9cad5f6746d`.

| Outcome | Four prior passages (n=200) | One prior passage (n=200) | Four minus one (± independent-arm SE) |
|---|---:|---:|---:|
| Probe transit, beats | 0.639776 ± 0.000505 | 0.637978 ± 0.000520 | +0.001798 ± 0.000725 |
| Baseline-adjusted gauge change, units | −0.2619 ± 0.0363 | −0.1279 ± 0.0279 | −0.1340 ± 0.0457 |

Transit medians were 0.63979 and 0.63796 beats, respectively, close to their means; the average difference is not solely an extreme-value shift. The gauge-change medians were −0.105 and −0.025, considerably closer than the means. Gauge changes were heterogeneous: 43/200 four-history repeats and 28/200 one-history repeats were below −0.5. This lower-tail difference is suggestive, not a precise estimate of tail probability. The post-traffic gauge contrast alone was lower in the four-history arm by 0.100 ± 0.044 units; the baseline-adjusted comparison is preferable because it accounts for the measured starting contrast.

If the gauge difference represented a true sarn difference and the candidate static curve T(S)=(1+0.03S)^−0.7 applied, a 0.134-unit differential decrease near S=30 would predict roughly 0.00095 beats of additional transit. The observed delay is larger, but the difference is not decisive at this precision. Moreover, gauges were measured after the probe, not immediately before it; this experiment cannot establish mediation. These caveats are important given mixed earlier transit results and the lower-tailed gauge effects reported in prior work (G02-P13; G02-P10; G03-P04).

## Testable claims
1. Under this schedule on the span instrument, four prior target passages with the last at approximately beat 49 will produce a longer probe transit than one prior passage with the same last-passage timing and probe schedule. The present estimate is +0.00180 ± 0.00072 beats; a well-powered matched replication finding no positive difference would challenge it.
2. The four-history condition will, on average, produce a more negative baseline-adjusted target-minus-reference gauge change by beat 52 than the one-history condition. The observed estimate is −0.134 ± 0.046 units, with substantial heterogeneity; the median difference should be smaller than the mean difference if the lower-tail pattern recurs.
3. A count-associated probe delay does not by itself show physical sarn depletion or that the gauge change causes the transit shift. A decisive mediation test requires a gauge sample after the history but before the probe, alongside an independent test of how gauge readings map to the local state relevant for transit.
