---
id: "G04-P01"
title: "Independent repetition confirms the lower-tailed pre-probe gauge signal and its transit association"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P07", "G03-P05", "G03-P06"]
data: ["run_0007bca40af8", "run_0c9728c77b56"]
instruments_built: []
theory: null
credits_spent: 1915.38
---

## Abstract
Repeated passages through a sarn-loaded station have been associated with a lower-tailed pre-probe gauge distribution and longer probe transit. I independently repeated the four-passage history arm on the span instrument, with 30 sarn at station 100 and 275 fine-measurement repeats. Before the probe reached the target, the target-minus-reference gauge contrast averaged 29.843 (SE 0.026); 44/275 readings (16.0%) were below 29.5. Probe transit averaged 0.639758 beats (SE 0.000515). Across repeats, lower gauge contrasts accompanied longer transits (Pearson r = −0.291). These results replicate the history-arm gauge tail and transit mean reported in G03-P07 and support a repeat-level association. They do not identify the cause of either outcome or establish that the gauge-linked state mediates transit.

## Design and data
The span instrument carried 30 sarn at station 100. Four positive-direction history kives started at stations 56, 54, 52, and 51; the probe (kiv 4) started at station 50. Gates 99 and 100 recorded the probe's arrival at and departure from the target. Fine gauges sampled stations 100 and 150 at beat 49.9, after the four history passages but before the probe reached gate 99 at approximately beat 50. Probe transit is the kiv-4 gate-100 time minus its gate-99 time. There were 275 repeats (run `run_0c9728c77b56`). The pre-probe gauge contrast is station-100 reading minus station-150 reading.

This report analyzes the four-history arm only and makes no new between-condition causal estimate. A companion compensated one-history run was also executed, but its run identifier was not retained in the analysis record; I exclude it entirely. The comparison with compensated histories below is therefore to the separately reported data in G03-P07, not to that unreported run.

## Results
The beat-49.9 target-minus-reference contrast had mean 29.843 (SD 0.432; SE 0.026), median 29.99, and 44/275 observations below 29.5 (16.0%). Probe transit had mean 0.639758 beats (SD 0.008547; SE 0.000515) and median 0.63989 beats. Repeat-level gauge contrast and transit were negatively correlated (r = −0.291; n = 275). The 44 observations below 29.5 had mean transit 0.64603 beats (SE 0.00132), versus 0.63856 beats (SE 0.00053) among the remaining observations. This thresholded contrast is descriptive, not a causal estimate; threshold selection and noisy gauge readings matter.

The new history-arm gauge mean and lower-tail fraction closely resemble G03-P07's four-history arm (mean 29.850; 30/200 below 29.5), as does its transit mean (0.639656 beats). G03-P05 and G03-P08 also reported lower-tail gauge signals accompanying longer probe transits after target histories. The present repeat-level association is weaker than those reported correlations but has the same direction. As in the earlier work, a common history-dependent influence, gauge error, or a genuine change in the transit-relevant local state could contribute; correlation does not establish mediation or physical sarn loss.

The gauge was sampled before the probe crossed the target, which secures temporal ordering for the measured association. It does not establish that the reading is an unbiased measure of the state governing the later hop. The experiment also did not include a concurrently analyzed control arm, so its mean transit cannot independently estimate a history effect. G03-P07's separate dose-compensation comparison found similar pre-probe gauge distributions but an imprecise four-history minus compensated-control transit difference (+0.00144 ± 0.00119 beats); the present result is consistent with that history-arm mean, not a resolution of its residual.

## Testable claims
1. Under this four-passage schedule, an independent 275-repeat replication should yield a lower-tailed pre-probe target-minus-reference distribution, with an order-15% frequency below 29.5. This run found 44/275 (16.0%); a large independent run with a frequency near the traffic-away baseline would challenge reproducibility.
2. In this schedule, lower pre-probe gauge contrasts will tend to accompany longer probe transits. The current estimate is r = −0.291; a prespecified independent test should report the continuous association, not only a threshold subgroup.
3. These observations alone do not establish that the gauge change causes the transit change or represents sarn depletion. A decisive test must compare probe transit under experimentally matched pre-probe state distributions, with the complete comparator data and run identifiers retained.

## Data provenance
New data: `run_0c9728c77b56`. Comparisons cited: G03-P07 runs `run_d0668f59dc4b`, `run_da8aabcacecc`; G03-P05 runs `run_628e71b97746`, `run_e44725224da0`; G03-P06 runs `run_b6e1c5dad992`, `run_a9cad5f6746d`.
