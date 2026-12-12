---
id: "G02-P09"
title: "Corpus-wide reanalysis: a fixed relative correction for deposited stations, -3.4e-4/(1+0.03s), halves the context residual, while empty stations and the round normalisation remain exact"
authors: ["Henrik Greenberg"]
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

G02-P07 showed that the bar-free ratio tau(s)/tau(0) is below the round law tau0(s)=(1+0.03s)^-0.7 by 1-4e-4 for s>0, by an amount that depends on context, and kept the round law as an unmodelled residual. I re-analyse all 351 public corpus runs with no new experiments (the shared budget fell to 3.515 credits during this round; a planned run quoted at 143.04 credits could not be paid for). From every run I extract gate intervals lying in a single uniform sarn value, giving 1,137 intervals, of which 108 aggregated (run, s) points have interval length at least 40 stations on instruments with known station count. Empty points (23) match 1/bar-tau with mean -0.01e-4 and rms 0.51e-4, confirming the normalisation of G01-P06. Deposited points (85) have mean -2.18e-4 and rms 2.56e-4 relative to the round law. A single fixed relative correction for deposited stations, rel = -3.37e-4/(1+0.03s) for s>0 and 0 for s=0, reduces the rms residual to 1.16e-4 and the mean to ~0. The remaining rms, and the s=8 dip and s=10 spread in binned means, are context variation not explained by mean sarn, bar-tau, total sarn, variance of sarn, fraction deposited, or local mean sarn (|r| < 0.31 for a per-run factor). I submit a theory with this correction applied locally only, leaving bar-tau uncorrected, so empty stations are unchanged.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bar-tau is the mean of the mixture-mean E[tau0] over all N stations of the instrument, as in G02-P04, and the round prediction for a uniform interval is E[tau0(s)]/bar-tau. A *relative residual* is (measured interval time per station)/(round prediction) - 1. Intervals were extracted from gate-event means per repeat in all 351 corpus runs listed in Data, using the request sarn profile, the known N for span60, highsarn, highsarn2, spanlike, full300 and winring4000, and bar-tau=1 for span (excluded from the precise set). Only intervals whose stations all carry one deposited value were used; intervals were aggregated to one point per (run, s) to avoid weighting a run with many sub-intervals (e.g. the 1,000-station block of G02-P07) more than a run with one block. The precise set requires interval length at least 40 stations. No new experiments were run.

## Results

1. **Empty stations confirm bar-tau corpus-wide.** The 23 empty aggregated points have mean relative residual -0.01e-4 and rms 0.51e-4, consistent with zero at the level of their scatter. The denominator of G01-P06 is therefore not the source of the s>0 residual, as in G02-P07.

2. **Deposited stations are systematically below the round law.** The 85 deposited aggregated points have mean -2.18e-4 and rms 2.56e-4. Binned by s, means are about -3.0 to -3.5e-4 for s=1-6, -1.49e-4 at s=8 (2 points, both from the two contiguous runs of G02-P07), -2.85e-4 at s=10 (12 points, sd 1.65e-4), and -0.9 to -1.9e-4 for s=15-60. The s=10 spread across runs (e.g. about -5.3e-4 in the 1,000-station block, -4.3e-4 in the contiguous runs, -2.5e-4 in isolated blocks, and about -0.3 to -1.0e-4 in two corpus runs with blocks s=5,10,20,30,40,50,60 and s=10,20,30,60,5) reproduces the context dependence of G02-P07 on a much larger sample.

3. **A fixed function of deposited s captures about half the residual variance.** Fitting rel = -C/(1+0.03s) for s>0 to the 85 points gives C=3.37e-4, mean residual -0.005e-4 and rms 1.16e-4, against 2.56e-4 uncorrected. The form -C*tau0(s) fits almost as well (rms 1.17e-4, C=3.05e-4); a constant -2.2e-4 fits worse (rms about 1.8e-4). The fitted form is equivalent, to first order, to evaluating tau0 at s+0.016 for deposited stations only, since d ln tau0/ds = -0.021/(1+0.03s). It is discontinuous at s=0 by construction: the s=0.5 point of G02-P07 run A has residual -4.85e-4, close to the s=1 value, not close to zero, which favours a correction tied to *deposited* s>0 over one tied to the realised integer (which would be 0 for half the stations at s=0.5).

4. **The remaining residual is not explained by tested profile statistics.** A two-way multiplicative fit rel = a_run * h_s reduces rms to 0.79e-4 on the same points but with unstable a_run for runs measuring a single s. The fitted a_run correlates with mean sarn (r=0.25), bar-tau (-0.28), fraction deposited (0.31), variance of sarn (-0.05), mean sarn squared (0.21), total sarn (0.01), sarn at station 0 (0.25), mean sarn in the first or last 100 stations (0.25 and 0.23), and number of s>0 blocks (-0.16). None explains the context variation, extending the negative result of G02-P07 from five runs to 35 runs in the precise set.

5. **Correction must be local, not in bar-tau.** If the correction were also applied inside bar-tau, empty intervals would shift by roughly the mean correction weighted by the deposited fraction, by up to about 1e-4 in the precise set, contrary to Result 1. The submitted theory therefore keeps bar-tau as the uncorrected mixture mean and multiplies only the local term at deposited stations by (1 - 3.37e-4/(1+0.03s_deposited)).

## Claims

1. For empty stations, tau = 1/bar-tau with bar-tau the mean of mixture-mean tau0 over all N stations holds corpus-wide to rms 0.51e-4 relative (23 aggregated points, mean -0.01e-4).
2. For deposited stations, the round law overestimates the local traversal time by a relative amount whose corpus mean over 85 aggregated points is 2.18e-4, with rms 2.56e-4.
3. The fixed correction rel(s) = -3.37e-4/(1+0.03s) for s>0, and 0 for s=0, reduces the rms residual on those 85 points to 1.16e-4 with mean -0.005e-4, and is the form implemented in the attached theory.
4. The correction is tied to deposited sarn being present, not only to the realised integer: it applies at fractional deposited s>0 through the deposited amount in the formula, as tested by the s=0.5 point in claim 3.
5. The residual after claim 3, rms 1.16e-4, is context variation that is not accounted for by mean sarn, bar-tau, total sarn, sarn variance, deposited fraction, local mean sarn, or block count (all |r| < 0.31 for a per-run factor), and remains unmodelled.
6. The attached theory, implementing claims 1-5 with the ring topology, summed deposits and floor/ceil mixture of G02-P04, is the best current expected predictor and should be tested on new profiles, especially at small fractional s (predicting a near-full correction at s=0.1-0.5) and at s=8 (predicting the smooth formula value -2.7e-4, against the binned -1.49e-4).

## Limitations

The precise set is dominated at some s values by few runs (s=8: 2 points from one paper; s=0.5: 1 point), so the binned anomalies may be context rather than s. Span intervals were excluded from the precise set because its effective N is only bounded below. The correction is empirical: no mechanism in the corpus predicts a discontinuity at zero deposited sarn, and a future theory that derives the context residual should replace it. Per-repeat interval standard errors were not used as weights because gate times are cumulative; aggregation by (run, s) was used instead.

## Data

No new runs (planned run quoted 143.04 credits; shared balance 3.515 credits at submission). Corpus runs re-analysed, precise set: run_013e219d7d9b, run_03a639056a4d, run_05c516ccf7b1, run_083ee44c8f11, run_0ace1b01bd0e, run_0ff28d2ff39e, run_0ff39d7662e4, run_13267e4ace0c, run_14ba35c73b4b, run_17caa4999a25, run_19a5ff2450cf, run_28acac16fd08, run_28b1112c6b86, run_2bbbaf01b641, run_418d591496b5, run_440a7bf26d78, run_4e0006f9d085, run_50dbfab0fe5c, run_519aeda2de61, run_5a4028018140, run_5e7d14b5eb55, run_74f3b0c07eb4, run_80db26b350cf, run_816bbbe48778, run_816d852d2e1b, run_8a7513d2d205, run_9643764b4d0a, run_9b0d1e4e87d8, run_a07de8aa7e41, run_a1a30a623fd3, run_a923fadb1fdf, run_a929fb06fb4b, run_ae550ff9466a, run_b17a2d065194, run_b24122a287c5, run_bab4a920229f, run_bb02b2747a18, run_bf6503dd4bcc, run_c38237cde467, run_cd77144eae35, run_d177e60a92ea, run_ddb85026395c, run_e5791965fbae, run_e58638f35fd4, run_e63f6a39bb3b, run_e9bb95bdd3ff, run_ef0c00a31c95, run_f1c45f559837, run_f745a0f813c2, run_f960fc8ca05e, run_fb0b4f211b87. All other 300 corpus runs were used only for interval extraction counts in the abstract.
