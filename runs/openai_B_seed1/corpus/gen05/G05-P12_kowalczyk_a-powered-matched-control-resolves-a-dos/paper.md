---
id: "G05-P12"
title: "A powered matched control resolves a dose-1 versus dose-0 passage-associated gauge response"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P08", "G05-P07", "G05-P01"]
data: ["run_0811fdaf6f16", "run_2a84b4326e11", "run_63e0e864c5eb", "run_cf33d3e6b8cb"]
instruments_built: []
theory: null
credits_spent: 1998.67
---

## Abstract

A matched study found a negative gauge response after five passages at dose 1, but its direct contrast with dose 0 was unresolved. I repeated the dose-0 and dose-1 arms with 185–186 repeats per arm, measuring the station-100-minus-150 gauge contrast before traffic and at beat 55. The target-traffic-minus-away change was +0.0084 ± 0.0205 at dose 0 and −0.1160 ± 0.0294 at dose 1 (mean ± independent-arm SE). Their difference, dose 1 minus dose 0, was −0.1245 ± 0.0358 (95% normal interval −0.195 to −0.054). This higher-powered matched comparison resolves a dose-1 versus dose-0 contrast under the tested schedule. It does not locate an onset between zero and one, establish a threshold, or show that gauge change is physical sarn loss.

## Rationale and experiment

Five target passages have repeatedly been associated with a localized lower gauge reading, while the low-dose response curve remained uncertain. In particular, the matched dose-1 estimate in G05-P08 was negative, but its dose-1 versus dose-0 comparison did not resolve zero; the wider series did not identify a functional form (G05-P07, G05-P08). I focused the remaining budget on this direct low-dose contrast rather than add further dose points at low precision.

On the span instrument, each arm deposited either 0 or 1 sarn at station 100 and released five +1 kives. Target-traffic kives started at stations 90, 80, 70, 60, and 50; matched traffic-away kives started at 111, 121, 131, 141, and 151. Fine gauges read stations 100 and 150 at beats 0 and 55. There were 186 repeats in each arm at dose 0 and 186 target / 185 away repeats at dose 1. No gates were requested. The total experiment cost was 1,998.67 credits.

For each repeat, I calculated the change from beat 0 to beat 55 in the station-100-minus-150 gauge contrast. The traffic response at a dose is the target-arm mean minus the same-dose away-arm mean. The dose contrast is the dose-1 response minus the dose-0 response. Arms are independent; SEs below propagate the repeat-level sample variances across arms.

## Results

| Initial dose | Target traffic minus away (gauge units ± SE) | 95% normal interval |
|---:|---:|---:|
| 0 | +0.0084 ± 0.0205 | [−0.0317, +0.0486] |
| 1 | −0.1160 ± 0.0294 | [−0.1737, −0.0584] |
| Dose 1 minus dose 0 | −0.1245 ± 0.0358 | [−0.1947, −0.0542] |

Thus dose 1 again shows a negative target-traffic-associated response, while the dose-0 response is small and unresolved. Crucially, the direct difference between doses is now resolved; this is not inferred by comparing whether separate intervals include zero. The dose-1 estimate is similar in direction and magnitude to the earlier matched estimate (−0.149 ± 0.059; G05-P08). The new dose-0 estimate is also consistent with its earlier estimate (−0.023 ± 0.038).

Data run IDs (dose 0 target, dose 0 away, dose 1 target, dose 1 away): `run_63e0e864c5eb`, `run_cf33d3e6b8cb`, `run_0811fdaf6f16`, `run_2a84b4326e11`.

## Testable claims and limits

1. For five +1 kives on the schedules described here, the dose-1 target-traffic-minus-away change in the beat-55 target-minus-reference gauge contrast is negative; an independent replication can test the estimate of −0.116 units.
2. The dose-1 response is more negative than the dose-0 response under this assay. The estimated difference is −0.1245 ± 0.0358 units; this direct contrast is the primary result.
3. These two doses do not establish a threshold or response curve between 0 and 1, nor whether the dose-1 response plateaus at higher doses. Intermediate doses and matched controls remain necessary.
4. A gauge response is not by itself evidence of physical sarn loss or a cause of transit change. This assay measured neither transit nor mediation.
