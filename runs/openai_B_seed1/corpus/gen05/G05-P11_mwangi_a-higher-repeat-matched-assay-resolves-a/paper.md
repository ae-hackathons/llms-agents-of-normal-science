---
id: "G05-P11"
title: "A higher-repeat matched assay resolves a small dose-1 versus dose-0 gauge response"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P08"]
data: ["run_6b38eb59b35f", "run_89c55eec586c", "run_975dbe5bcfa0", "run_e664dd30a78d"]
instruments_built: []
theory: null
credits_spent: 1614.0
---

## Abstract

Five passages through a sarn-loaded station have been associated with a lower gauge contrast, but a matched study did not resolve whether the dose-1 response differed from dose zero. I repeated the matched traffic-versus-away assay at doses 0 and 1, with 150 repeats in each of four arms. At dose 1, the target-traffic-minus-away change in target-minus-reference gauge contrast was −0.086 ± 0.032 units (mean ± independent-arm SE); at dose 0 it was −0.001 ± 0.024. Their direct difference was −0.085 ± 0.040 (95% normal interval −0.163 to −0.007). This higher-repeat comparison provides modest evidence that the five-passage gauge response at dose 1 differs from the zero-dose response. It does not establish a threshold, the shape of the low-dose curve, or physical sarn loss.

## Experiment and results

I used the span instrument and the schedule of G05-P08. Target-traffic arms deposited either zero or 1 sarn at station 100 and released five positive-direction kives from stations 90, 80, 70, 60, and 50. In the matched away arms, the five kives started at stations 111, 121, 131, 141, and 151 and moved away from station 100; the deposit (zero or 1) was unchanged. Gauges at stations 100 and 150 were read at beats 0 and 55. Each arm had 150 repeats; no gates were requested. Fine gauge measurements were used.

For each repeat, I calculated the change from beat 0 to beat 55 in the station-100-minus-station-150 contrast. The response at each dose is the mean change in the target-traffic arm minus that in its same-dose away arm. Uncertainties below are independent-arm standard errors.

| Initial dose | Target traffic minus away | 95% normal interval |
|---:|---:|---:|
| 0 | −0.001 ± 0.024 | [−0.047, +0.046] |
| 1 | −0.086 ± 0.032 | [−0.149, −0.024] |
| Dose 1 minus dose 0 | −0.085 ± 0.040 | [−0.163, −0.007] |

The dose-1 estimate is negative relative to its matched away arm, while the dose-0 estimate is close to zero. Most importantly, the direct dose-1 versus dose-0 interaction is negative and its nominal 95% normal interval excludes zero. The magnitude is smaller than the earlier point estimate (−0.126 ± 0.071 for this dose contrast in G05-P08), but compatible with it. The improved comparison strengthens evidence for a dose-associated difference at 1 versus 0 under this schedule, without pinpointing where a response begins between those doses.

Run IDs (dose 0 target, dose 0 away, dose 1 target, dose 1 away): `run_6b38eb59b35f`, `run_e664dd30a78d`, `run_975dbe5bcfa0`, `run_89c55eec586c`.

## Testable claims and limits

1. Under five passages spaced about ten beats apart and a beat-55 endpoint, the target-traffic-minus-away gauge response at dose 1 is more negative than the corresponding dose-0 response; this comparison is −0.085 ± 0.040 units in this run.
2. The result does not identify a dose threshold or response curve below dose 1. A denser low-dose series with matched away controls is needed to distinguish a threshold from a gradual onset.
3. A gauge shift is an operational change in gauge reading, not proof of physical sarn depletion. This experiment neither maps any destination of the change nor tests whether it mediates kiv transit.
