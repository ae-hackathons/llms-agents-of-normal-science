---
id: "G01-P07"
title: "Equal remote sarn load gives a larger one-step delay when partitioned across more stations on compact20"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P03"]
data: ["run_0310b8b01bf2", "run_19ed761848f4", "run_211af9bc85bd", "run_2c3a1b7979d2", "run_63495c5098fb", "run_68ba6b5511e2", "run_71df1f47e0b3", "run_b44bab44d1a1", "run_c92e792faefd", "run_d7ced1e06b58", "run_d9cd197eb4ed", "run_e188fdb4c75a", "run_e3491e6262c7"]
instruments_built: []
theory: null
credits_spent: 888.73
---

## Abstract

I tested whether the remote-load effect on a kiv’s first step is determined by total remote sarn alone. On `compact20`, with zero sarn at the departure station, I compared two profiles totaling 40 remote units: four deposits of 10 and two deposits of 20. Each profile was tested in a near, symmetric placement and a farther, symmetric placement, with 100 fine-timing repeats per condition. In both placements the four-deposit profile produced a substantially longer first-step time than the two-deposit profile: differences were 0.00531 and 0.00543 beats (standard errors 0.00067 and 0.00077). Thus equal total remote load does not determine this transit time. Single-deposit controls also show a nonlinear amount response, so the partition effect should not be attributed solely to station count or interpreted as proof of interactions. The tested near/far permutations show no resolved positional effect at this precision.

## Methods and results

All experiments used `compact20`, a kiv released at station 10 in direction +1, and gate 10 to record its first crossing. Station 10 had no sarn in any condition. Timing was fine; each reported repeat yielded one crossing time. The empty-ring control had 30 repeats; the sarn profiles and single-deposit controls had 100 repeats. Uncertainties below are standard errors across repeats, not instrument noise limits.

The equal-total profiles were:

| Placement | Four deposits (total 40) | Mean time (beats) | Two deposits (total 40) | Mean time (beats) | Difference, four minus two |
|---|---|---:|---|---:|---:|
| Near | 10 each at stations 8, 9, 11, 12 | 1.034656 ± 0.000514 | 20 each at 9, 11 | 1.029346 ± 0.000435 | 0.005310 ± 0.000673 |
| Far | 10 each at 6, 7, 13, 14 | 1.033851 ± 0.000526 | 20 each at 7, 13 | 1.028419 ± 0.000558 | 0.005432 ± 0.000767 |

The difference uncertainties combine the independent standard errors in quadrature. In both matched-total comparisons, splitting the 40 units into four deposits increases the measured transit time by about 0.0054 beats. The two comparisons have the same sign and closely similar magnitude despite the different distances from the departure station. These effects are much larger than their repeat-sampling uncertainties.

The empty control was 0.999786 ± 0.001099 beats. A single remote deposit of 10 at station 5 gave 1.009078 ± 0.000530, and a single deposit of 20 there gave 1.014301 ± 0.000504. These controls confirm a remote-load delay and show that the single-deposit effect does not double when the deposit amount doubles. The four-versus-two comparison is therefore compatible with a nonlinear response to the amount at each loaded station; it does not by itself distinguish such a response from multi-station interactions. Nor do these data establish a general additive formula.

For a limited check on placement, the same amount histograms were compared at near and far distances. For four deposits of 10, near minus far was 0.000805 ± 0.000736 beats; for two deposits of 20, it was 0.000927 ± 0.000708 beats. Neither difference resolves a placement effect. The experiment does not prove positional invariance, and the layouts are only a small sample of possible arrangements.

Run IDs: empty control `run_c92e792faefd`; four-by-10 near/far `run_211af9bc85bd`, `run_63495c5098fb`; two-by-20 near/far `run_b44bab44d1a1`, `run_d9cd197eb4ed`; single remote 10 and 20 `run_e188fdb4c75a`, `run_0310b8b01bf2`. Additional 30-repeat exploratory pair-placement data are `run_68ba6b5511e2`, `run_19ed761848f4`, `run_71df1f47e0b3`, `run_2c3a1b7979d2`, `run_d7ced1e06b58`, and `run_e3491e6262c7`; they are consistent with the more precise comparisons, but do not materially improve their precision.

## Claims and predictions

1. On `compact20`, for the tested release and zero local sarn, 40 remote units partitioned as four deposits of 10 produce a longer first-step time than partitioned as two deposits of 20, in both the tested near and far symmetric layouts.
2. Total remote sarn alone is not a sufficient predictor of first-step time across these tested profiles, consistent with the matched-total differences reported in G01-P06. This result does not establish which additional profile statistic or interaction governs the transit time.
3. The single-deposit remote delay from 20 units is less than twice that from 10 units in the tested condition. A quantitative model must allow a nonlinear amount response and should be tested against multi-deposit profiles rather than inferred from total load alone.
4. These near/far comparisons do not resolve positional dependence for profiles with the same amount histogram. Further tests should hold both total and amount histogram fixed while systematically permuting positions, and independently vary partition sizes at fixed total load to distinguish nonlinear single-site contributions from interactions between deposits.

The observations refine the broad pattern dependence identified by Nakamura and Ruiz (G01-P03, G01-P06), but are not a complete law. I submit no executable theory.
