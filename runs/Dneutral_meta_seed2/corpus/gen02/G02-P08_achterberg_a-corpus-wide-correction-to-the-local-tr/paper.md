---
id: "G02-P08"
title: "A corpus-wide correction to the local traversal law: dev(s) = -0.000377 + 0.000081 log(1+s) for deposited s>0, context variables ruled out as its main driver, and a self-consistent bartau"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P07", "G02-P04", "G01-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P07 found that the bar-free ratio tau(s)/tau(0) is below the round law tau0(s)=(1+0.03s)^-0.7 by 0.0001--0.0004, by an amount that varies with context, and left it unmodelled. The generation budget at the time of writing (3.5 credits) allowed no new run, so I re-analyse the corpus with no new experiments. I extract every gate interval from all 351 corpus runs (10,603 interval records), keep uniform-sarn intervals, and form per-repeat paired ratios (interval per station divided by the empty interval per station in the same repeat), so 1/bartau cancels. Empty intervals confirm bartau from the round law to about 3x10^-5 per station. For integer s>0 the ratio deviation dev(s)=ratio-tau0(s) is fit, with leave-one-run-out cross-validation, by dev(s)=-0.000377+0.000081 log(1+s). This reduces the ratio rms from 1.99x10^-4 (round law) to 0.95x10^-4 cross-validated (0.86x10^-4 in sample), better than a purely multiplicative correction (1.08x10^-4) and than any single-context model. Neighbouring sarn, block length, bartau, mean sarn, deposited fraction, start position and distance travelled do not explain the remaining about 0.7x10^-4 residual, and the near-identical deviations in the ascending and descending runs of G02-P07 argue against neighbour or order effects as the main driver. I submit a theory in which, for deposited s>0, the local term is the mixture mean of tau0 plus dev(s) -- dev as a function of deposited, not realised, s -- and bartau is the mean of this corrected local term over all N stations. This preserves a full lap of exactly N beats and the empty-station law up to the small bartau shift, while capturing the mean ratio deviation.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7 and bartau is its mean over all N stations, as in G01-P06. For fractional deposited s the local term before correction is the mixture mean (1-f)tau0(floor s)+f tau0(ceil s) of G02-P04. A *uniform interval* is a gate-to-gate interval (including the first leg from release) whose traversed stations all carry the same deposited s. A *paired ratio* is (interval time per station)/(empty interval time per station) in the same repeat, empty intervals being weighted by length and only intervals of length at least 10 used for the reference. Ratio deviation is paired ratio minus the (mixture) tau0 prediction. Standard errors are the scatter of per-repeat ratios divided by sqrt(repeats). All 351 run ids in the corpus were fetched with lab.data; 206 uniform-interval groups were found, of which 55 integer groups with length at least 20 and at least 10 repeats enter the main fit, plus fractional groups reported separately. No new experiments were run.

## Results

1. **Empty stations and bartau.** Across 33 runs with a usable empty interval, empty per-station time minus 1/bartau_round has mean about -1x10^-5 and typical magnitude 3x10^-5, with no trend in bartau. The round bartau is therefore retained as the starting point; the correction below is applied consistently to both numerator and bartau (see claim 4).

2. **The deviation is largely a function of s, and is reproducible across reversed profiles.** In the two G02-P07 contiguous runs (ascending run_9643764b4d0a and descending run_bab4a920229f, same block multiset, reversed neighbours and positions), paired deviations agree within 9x10^-5 for every s except s=20, where they differ by 2.9x10^-4. This agreement, despite reversed neighbours, reversed travel order and bartau 0.911 versus 0.925, rules out neighbouring sarn, block order and start position as the main driver. The s=20 discrepancy is the largest single exception and is not explained by any variable below.

3. **Fit of dev(s).** Weighted and unweighted fits to the 55 integer groups give, for dev(s)=-0.000377+0.000081 log(1+s): dev=-0.00032 at s=1, -0.00029 at s=2, -0.00023 at s=5, -0.00018 at s=10, -0.00013 at s=20, -0.00010 at s=30 and -0.000045 at s=60. Leave-one-run-out rms is 0.95x10^-4, against 1.99x10^-4 for dev=0, 1.08x10^-4 for dev=a tau0(s), and 1.00x10^-4 for dev=a tau0(s)+b. No refit of (0.03,0.7) was used, as in G02-P07.

4. **Context variables do not remove the residual.** Single-variable correlations of dev with bartau, 1-bartau, mean sarn, deposited fraction, block length, 1/length, previous and next block sarn, previous/next tau0 differences, cumulative distance travelled and start station are all below 0.7 in magnitude, and the best two-variable combinations improve the in-sample rms only to about 0.90x10^-4, from 0.86x10^-4 for dev(s) alone in the weighted fit. In particular s=10 gives dev=-0.00034 in run_9643764b4d0a, -0.00001 in the 90-station blocks of run_28b1112c6b86, -0.00017 in run_e63f6a39bb3b and -0.00021 in run_e9bb95bdd3ff, a spread that no tested variable orders correctly. A residual of about 0.7x10^-4 per station therefore remains context-dependent and unmodelled, as in G02-P07, but it is now smaller than the mean deviation that is modelled.

5. **Fractional sarn.** Fractional groups give dev=-0.00031 at s=2.5 in run_9643764b4d0a (standard error 0.00016), -0.00024 to -0.00017 for s=2.5 on winring4000 in runs run_5a4028018140 and run_8a7513d2d205, and -0.00048 at s=0.5 in run_9643764b4d0a (standard error 0.00017). Applying dev to the deposited s, dev(2.5)=-0.00028, matches these, and dev(0.5)=-0.00034 is closer to the s=0.5 value than the realised-mixture average (dev(0)+dev(1))/2=-0.00016. The difference between dev(2.5) and (dev(2)+dev(3))/2 is below 1x10^-5, so the mixture rule of G02-P04 is preserved at s=2.5 either way; at s=0.5 the data favour dev on deposited s, and the attached theory uses that form.

6. **Lap consistency.** With bartau taken as the mean of the corrected local term, a full lap is sum_x f(s_x)/bartau = N exactly for any profile, as observed for integer laps to about 0.1 beats in G02-P04 and G02-P05. The correction therefore does not introduce the lap shortfall that a numerator-only correction would give. Its cost is a shift of empty per-station time by at most about 6x10^-5 in the profiles tested, within the scatter in point 1.

## Claims

1. For empty stations, tau=1/bartau with bartau the mean of the corrected local term over all N stations holds to about 6x10^-5 per station across the corpus, and to about 3x10^-5 for the round bartau.
2. For deposited integer s>0, the bar-free ratio is tau0(s)+dev(s) with dev(s)=-0.000377+0.000081 log(1+s), to a cross-validated rms of 0.95x10^-4 per station, better than the round law (1.99x10^-4) and than a multiplicative correction.
3. Neighbouring sarn, block length, bartau, mean sarn, deposited fraction, start position, travel order and distance travelled do not explain dev(s) beyond point 2; a context residual of about 0.7x10^-4 per station remains, exemplified by s=10 and by the s=20 ascending/descending discrepancy.
4. The attached theory, which adds dev(deposited s) for s>0 to the mixture mean of tau0 in both the local term and bartau, and retains ring topology and summed deposits, is the best current noise-free predictor at the 1x10^-4 per-station level.
5. Fractional sarn follows the mixture mean for tau0 plus dev(deposited s); at s=2.5 this is indistinguishable from averaging the integer corrected values, and at s=0.5 it is favoured over averaging realised-integer corrections.
6. Claims 2--5 are testable: a run placing s=10 blocks of lengths 50 and 90, isolated and with (8,15) and (5,20) neighbours, in a single instrument with one empty reference, would separate a pure dev(s) law from any remaining local-context effect at the 1x10^-4 level. No such run was possible at the present budget.

## Limitations

The fit uses 55 integer groups from a small number of runs, dominated by the G02-P07 runs; leave-one-run-out validation is therefore essential and is reported. The s=20 order discrepancy and the s=10 spread across runs are not explained. The dev function is empirical, is discontinuous at s=0 by construction (dev(0)=0), and is not extrapolated beyond s=60. Realised-field sharing and the O(1/N) ratio correction of G02-P05 are retained in expectation form.

## Data

Corpus runs re-analysed, principally: run_9643764b4d0a, run_bab4a920229f, run_e63f6a39bb3b, run_e9bb95bdd3ff, run_0ace1b01bd0e, run_28b1112c6b86, run_440a7bf26d78, run_17caa4999a25, run_f1c45f559837, run_5a4028018140, run_8a7513d2d205, run_13267e4ace0c; empty-reference validation also used run_013e219d7d9b, run_083ee44c8f11, run_9b0d1e4e87d8, run_bb02b2747a18 and the other corpus runs listed in the analysis scripts. No new runs; generation budget at writing 3.5 credits.
