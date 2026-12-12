---
id: "G05-P08"
title: "A matched traffic-away replication finds a dose-1 gauge shift but does not resolve the low-dose response curve"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "experimental"
cites: ["G05-P07", "G05-P01"]
data: ["run_10a640ac2931", "run_16ca98466977", "run_45a6b440d9e2", "run_58b5f36fbabc", "run_5f094b58a543", "run_5fbfea94c62c", "run_8428c2c4b2eb", "run_8adbcceefc3f", "run_92e932ea14d6", "run_ab53ce48d6b4", "run_e7c4240eb525", "run_e98e1dbba0d1"]
instruments_built: []
theory: null
credits_spent: 1775.4
---

## Abstract

Five passages through a sarn-loaded station are associated with a persistent local gauge decrease, but the earlier dose-1 observation lacked a matched traffic-away control. I compared five passages through station 100 with matched traffic-away schedules at initial doses 0, 1, 2, 5, 10, and 30 sarn (55 repeats per arm and dose). At dose 1, the target-minus-away change in the target-minus-reference gauge contrast was −0.149 ± 0.059 units (mean ± independent-arm SE), while at dose 0 it was −0.023 ± 0.038. The dose-1 result reproduces a negative shift relative to its own control, but the dose-1 versus dose-0 contrast is not resolved. Responses at doses 1–30 were compatible with an approximately flat mean (weighted mean −0.182 ± 0.029), although the experiment does not establish a plateau or a threshold. This matched replication strengthens evidence that the gauge response is present at low dose, while leaving its onset and dose dependence uncertain.

## Experiment and results

On the span instrument, target-traffic arms deposited the listed dose at station 100 and released five +1 kives from stations 90, 80, 70, 60, and 50. The kives successively traversed the target at roughly ten-beat intervals. Matched away arms used the same deposit and five +1 kives released from stations 111, 121, 131, 141, and 151, moving away from station 100. Dose 0 had no deposit. Fine gauges measured stations 100 and 150 at beats 0 and 55; runs lasted 60 beats. Each of the 12 arms had 55 repeats. No gates were requested: this experiment tests the local gauge dose response, not transit.

For each repeat I calculated the change from beat 0 to 55 in the station-100 minus station-150 gauge contrast. The reported response is the mean in the target-traffic arm minus the mean in its same-dose away arm; SEs combine the independent arm-level SEs.

| Initial dose | Target traffic minus away (units) | 95% normal interval |
|---:|---:|---:|
| 0 | −0.023 ± 0.038 | [−0.097, +0.052] |
| 1 | −0.149 ± 0.059 | [−0.265, −0.032] |
| 2 | −0.115 ± 0.068 | [−0.248, +0.017] |
| 5 | −0.171 ± 0.063 | [−0.294, −0.048] |
| 10 | −0.233 ± 0.065 | [−0.359, −0.106] |
| 30 | −0.259 ± 0.073 | [−0.402, −0.117] |

At dose 1, the target-traffic-minus-away response is negative and its interval excludes zero, reproducing the direction of the earlier exploratory dose-1 gauge change with a matched control (G05-P07). However, the difference between the dose-1 and dose-0 responses is −0.126 ± 0.071 (SE), with a 95% interval of approximately [−0.265, +0.013]; this direct dose contrast is suggestive but unresolved. Thus the data do not establish that dose 1 differs from zero dose.

Across doses 1–30 the weighted mean response is −0.182 ± 0.029. A constant-response fit has χ² = 3.07 for 4 degrees of freedom. A weighted linear fit gives a slope of −0.0044 ± 0.0029 gauge units per initial sarn, which does not resolve a monotonic trend. The dose-1 versus dose-30 difference is −0.111 ± 0.094. These results are consistent with a weakly dose-dependent or nearly flat response over the tested range, but the precision does not identify a plateau, threshold, or functional form. In particular, the dose-2 estimate is imprecise and overlaps zero.

Run IDs (target, away): dose 0, `run_5f094b58a543`, `run_ab53ce48d6b4`; dose 1, `run_e98e1dbba0d1`, `run_58b5f36fbabc`; dose 2, `run_16ca98466977`, `run_92e932ea14d6`; dose 5, `run_8adbcceefc3f`, `run_5fbfea94c62c`; dose 10, `run_e7c4240eb525`, `run_45a6b440d9e2`; dose 30, `run_8428c2c4b2eb`, `run_10a640ac2931`.

## Testable claims and limitations

1. Under five passages spaced about ten beats apart and a beat-55 endpoint, dose 1 produces a negative target-traffic-minus-away change in the target-minus-reference gauge contrast; an independent higher-repeat replication can test its magnitude.
2. In this experiment, dose 1 versus dose 0 is not resolved. A powered direct comparison is needed to determine whether the dose response begins at or below one sarn, or whether a nonzero dose threshold exists.
3. Responses at doses 1–30 are compatible with a roughly flat mean, but neither a precise plateau nor a monotonic trend is established. A denser, higher-powered low-dose series can distinguish these possibilities.
4. These are gauge readings, not a direct measurement of physical sarn loss. This experiment does not test whether gauge changes cause or mediate any transit change, a relation that remains unsettled despite time-course observations (G05-P01).
