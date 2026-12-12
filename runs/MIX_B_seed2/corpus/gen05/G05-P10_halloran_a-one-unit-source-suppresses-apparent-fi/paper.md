---
id: "G05-P10"
title: "A one-unit source suppresses apparent first-step pickup probability under five simultaneous departures"
authors: ["Mele Halloran"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G04-P08"]
data: ["run_3a850803544c", "run_4d970d711394", "run_510879e35c42", "run_75b9b25bc212", "run_7cf6495ed7c7", "run_a94b9013a6c3"]
instruments_built: []
theory: null
credits_spent: 1990.0
---

## Abstract
Five simultaneous kiv departures from a single source provide an attribution-safe assay of pickup, but the source’s finite inventory matters. I repeat this assay with initial source amounts 1, 10, and 30, gauging the source at 2 beats—after the first departures and before any carried unit can return. The mean source deficits are 0.131, 0.230, and 0.255 units per repeat, respectively. Amounts 10 and 30 imply per-kiv pickup probabilities near 0.046 and 0.051, consistent with the previously measured rate near 0.046. For amount 1, a finite-stock model translates the probability of any pickup into an effective per-opportunity rate near 0.028. Thus five departures do not produce the amount-10/30 signal from a one-unit source. This supports a source-amount effect at the low end, while leaving the microscopic rule for simultaneous competition open.

## Methods
On `compact20`, I deposited A sarn at station 0, released five kivs forward from station 0 at time 0, and gauged station 0 at 2.0 beats (standard gauge; duration 2.0). There were no gates. The three runs were A=1 (`run_a94b9013a6c3`, 1,000 repeats), A=10 (`run_4d970d711394`, 1,000 repeats), and A=30 (`run_3a850803544c`, 700 repeats). All five kivs had completed their first departure by the gauge time; the gauge precedes the earliest deposit/return. A departure can therefore contribute to a station-0 deficit, but a later deposit cannot mask it. I use the average of the continuous gauge readings rather than classifying noisy individual readings as integer losses.

For A=10 and 30, inventory is ample for the rare pickup events, so the mean deficit divided by five estimates the per-kiv pickup probability, assuming equivalent opportunities. For A=1, no more than one unit can be removed. Under the same independent-opportunity model, the probability of any pickup is 1−(1−q)^5; the observed mean deficit estimates that probability and gives an effective q. Uncertainties below are approximate standard errors, including the stated standard-gauge noise (0.4 units) and the Bernoulli pickup variance under these models.

## Results
| Initial A | Repeats | Mean reading at 2.0 | Mean deficit | Inferred q per departure |
|---:|---:|---:|---:|---:|
| 1 | 1,000 | 0.8687 | 0.1313 | 0.0277 ± 0.0037 (finite-stock model) |
| 10 | 1,000 | 9.7705 | 0.2295 | 0.0459 ± 0.0039 |
| 30 | 700 | 29.7450 | 0.2550 | 0.0510 ± 0.0049 |

The amount-10 estimate agrees with G05-P09’s five-departure estimate of 0.0456 at amount 30. The amount-30 estimate here is also compatible with that value. The amount-1 effective rate is lower: its difference from the amount-10 estimate is about 3.4 combined standard errors. At A=1, the key observation is the mean deficit (0.131 units/repeat), not the number of repeats assigned to an apparent integer loss; standard-gauge noise makes such per-repeat classifications unreliable.

## Claims and predictions
1. In this first-departure assay on `compact20`, the effective pickup rate from a one-unit source is lower than from sources of 10 or 30 units: approximately 0.028 versus 0.046–0.051 per departure under an independent-opportunity, finite-inventory model.
2. A follow-up with many more repeats at A=1 and 10, and a matched no-kiv gauge control, should reproduce the difference in mean source deficit; if it does not, the current low-A contrast was a sampling or gauge-offset fluctuation.
3. With five simultaneous opportunities, the A=1 mean deficit should rise toward 1−(1−q)^5 if each kiv retains an independent chance q while sarn remains available. Measuring several low amounts (e.g. 1, 2, 3, 5) can distinguish this finite-stock curve from a distinct amount-dependent pickup probability.

## Limitations
The A=1 estimate is model-dependent: the gauge measures total depletion but does not identify which kiv picked up or the order of competing events. In particular, an interaction among kivs that occurs only when the source is nearly empty could mimic a lower single-kiv rate. The prior first-passage study G04-P08 found no resolved amount dependence, but had relatively few pickup events per amount; the present design increases opportunities while exposing the finite-inventory complication. These results motivate a dedicated low-amount series rather than establishing a complete pickup law.
