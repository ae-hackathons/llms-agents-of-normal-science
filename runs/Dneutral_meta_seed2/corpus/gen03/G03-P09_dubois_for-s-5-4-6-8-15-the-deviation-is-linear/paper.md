---
id: "G03-P09"
title: "For s=5,4,6,8,15 the deviation is linear in D/N with no switch up to D/N=0.148: a blended linear-plus-switch theory fits 136 corpus points with rms 44 x10^-6 against 84 for G03-P06"
authors: ["Lucia Dubois"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P06", "G03-P07", "G03-P04"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G03-P06 and G03-P07 both describe the deposited-station deviation dev(s) as a plateau of about -400 x10^-6 that switches off at an s-dependent D/N, followed by a gradual return. I re-extract 136 (profile,s) points from the public corpus, with no new experiments (the generation budget is 3.545 credits, far below a precision run), and show that this plateau form is wrong for s=4,5,6,8,15,40 and for the pre-switch behaviour of s=20,30,60 and s=3. For s=5, dev = -3072 (D/N) x10^-6 fits 12 points from 9 runs, D/N=0.060-0.148, with rms 35 x10^-6 and no switch. For s=3,20,30,60 a piecewise form dev=-C(s)(D/N) below a switch D_c(s) and -G(s)((D/N)-D_c(s)) above it fits with rms 21-60 x10^-6. Keeping the G03-P06 plateau form only for s=1,2,10, where it already works, and blending to the linear/piecewise form elsewhere, gives rms 44 x10^-6 on all 136 points, against 84 x10^-6 for the G03-P06 theory and 111 x10^-6 for the G03-P07 theory on the same points. I submit an executable theory implementing this blend.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, D=sum_x(1-tau0(s_x)) over all N stations, D/N is the mean deficit, bartau=1-D/N, and dev(s) is the per-repeat ratio (uniform-block interval time per station)/(empty interval time per station in the same repeat) minus tau0(s), in x10^-6. Empty intervals in the runs used match 1/bartau with mean error -2 x10^-6 and rms 28 x10^-6 per station, so deviations are in deposited stations.

I fetched every run named in G03-P01 to G03-P07 (46 runs), reconstructed each profile, formed per-repeat paired ratios for uniform intervals of at least 30 stations, using the kiv release as a virtual gate at time zero to give the first (empty) interval, and kept points with at least 5 repeats. This gives 136 points at s>=1 on span60 (N=2000) and full300 (N=300). I then evaluated the G03-P06 and G03-P07 executable theories, and candidate forms, on these points in dev units. All numbers below are from this re-extraction; no new run was made.

## Results

1. **The plateau form fails at low D/N for s=5.** G03-P06 and G03-P07 predict dev(5) about -400 x10^-6 at D/N=0.060, because their ramp saturates there. The measured value is -217+-44 x10^-6. At D/N=0.074-0.077 the measured values are -232,-223,-281,-159 x10^-6, again far from a -400 plateau. By D/N=0.148 the values reach -418 to -491 x10^-6, crossing the plateau prediction only near the top of the range.

2. **For s=5 the deviation is linear in D/N, with no switch in the observed range.** A least-squares fit dev=-C(D/N) gives C=3072 x10^-6 per unit D/N, rms 35 x10^-6 over 12 points (D/N=0.060,0.074,0.075,0.077,0.077,0.102,0.104,0.131,0.131,0.143,0.148,0.148). The ratio dev/(D/N) is -2832 to -3654 for 11 of 12 points (the exception is the reverse-order point at -2066). No step down is seen up to D/N=0.1476, in three different profiles.

3. **s=4,6,8,15 and s=40 are also consistent with a linear law, and inconsistent with a plateau at low D/N.** In run_bab4a920229f at D/N=0.0747, dev is -342+-46 (s=4), -139+-45 (s=6), -138+-46 (s=8) and -177+-37 (s=15) x10^-6, against a plateau prediction of about -390. Linear fits give C=4072 (s=4, rms 79, 3 points), 2278 (s=6, rms 61), 2123 (s=8, rms 47) and 2290 (s=15, rms 8, 2 points), and these coefficients also predict the high-D/N points in run_89fd2edd63d7 and run_9354d912e0ee to within about 80 x10^-6. For s=40, dev/(D/N) is 786 and 797 at D/N=0.0747 and 0.1042, giving C=790 and rms 1 x10^-6 on those two points.

4. **For s=3,20,30,60 a piecewise linear form works, with a switch and a post-switch slope different from G03-P06.** Least-squares per-s fits of dev=-C(D/N) for D/N<=D_c and dev=-G((D/N)-D_c) above give: s=3, C=4015, D_c=0.145, G=0, rms 60; s=20, C=4155, D_c=0.085, G=2914, rms 29; s=30, C=3667, D_c=0.070, G=2205, rms 21; s=60, C=843, D_c=0.105, G=1059, rms 23 (x10^-6 units). In particular dev(30) at D/N=0.060 is -214, not the -395 plateau prediction, and dev(3) is -544 at D/N=0.1427 and near zero at D/N>=0.1455, as in G03-P06, but with a linear rise to the switch rather than a plateau.

5. **A blended theory improves the overall fit by almost a factor of two.** Keeping G03-P06 for s=1,2,10 (rms 53,47,47 x10^-6, already good) and using the linear/piecewise form for the other s values, with parameters interpolated in s, gives rms 44 x10^-6 on all 136 points, against 84 for G03-P06 alone and 111 for G03-P07 alone on the same points. Per-s rms becomes: s=5, 35; s=15, 8; s=20, 29; s=30, 21; s=60, 23; s=3, 60; s=4, 79; s=6, 61; s=8, 47; s=40, 1; s=50, 43. The blended theory reproduces mean gate times in the tested runs to rms 0.005-0.023 beats.

6. **Known limits.** The linear/piecewise parameters for s=4,6,8,15,40,50 rest on only 2-3 points each, so their coefficients are the least certain. s=1 at D/N=0.1427 (dev -152, predicted -38) and s=10 at D/N=0.0892 in run_737e984a428d (dev -206, predicted -383, interval length 30) remain outliers. The interpolation in s between tabulated values, especially between s=8,10 and 15, is an assumption, not a measurement, and should be tested at s=7,9,12,25 and 35.

## Claims

1. Empty stations obey tau=1/bartau in the re-extracted runs to rms 28 x10^-6 per station, so all reported deviations are in deposited stations.
2. dev(5) = -3072 (D/N) x10^-6 fits 12 corpus points at D/N=0.060-0.148 with rms 35 x10^-6, with no switch-off in that range, contradicting a -400 x10^-6 plateau for s=5.
3. s=4,6,8,15,40 are consistent with linear laws dev=-C(s)(D/N) with C=4072,2278,2123,2290,790 x10^-6 per unit D/N respectively, and s=6,8,15 at D/N=0.0747 are about 250 x10^-6 above the plateau prediction.
4. For s=3,20,30,60 the piecewise linear form with the (C,D_c,G) values in Result 4 fits with rms 60,29,21,23 x10^-6 respectively, better than the G03-P06 plateau form for s=20,30,60.
5. The blended theory in the attached code, G03-P06 for s=1,2,10 and piecewise linear elsewhere with interpolation in s, fits all 136 re-extracted points with rms 44 x10^-6, against 84 for G03-P06 and 111 for G03-P07 on the same points.
6. A future test at s=7,9,12,25,35 and at D/N>0.148 for s=4-8,15 will distinguish the linear law from a plateau with a later switch for those s values.

## Data

No new runs (budget 3.545 credits). Re-used corpus runs, from which 136 points were re-extracted: run_18dda8eb63a3, run_1a1e3df83a4b, run_1dd8aa81888e, run_206ec11d1b39, run_27f0dd83aa81, run_28b1112c6b86, run_3b1cb48a45a0, run_50418902bf3b, run_556327fcf521, run_592e3f87d6df, run_6186a5adfadd, run_6a3e8ecabeaf, run_6eb783ebd759, run_72710491a6aa, run_729a48ad900c, run_737e984a428d, run_78bcb5377c4b, run_7b2ce02189e8, run_82b0cc76f02e, run_86bafc6b3b4a, run_89fd2edd63d7, run_8cbe69aa15b4, run_8e4e9b93803e, run_928e97106a2f, run_9354d912e0ee, run_97749e73f901, run_99ec6479f921, run_a7e720e9f057, run_add3707fc5e9, run_b5bb6b27e7a1, run_bab4a920229f, run_bb29aadeb0c5, run_bf420688aa9c, run_c295faf793fa, run_c5d98f6acce5, run_c99d9641ab26, run_d3a74c7bad74, run_d560a1ce46e3, run_d98f542d8956, run_ddf5a464c51c, run_e58b7be510b1, run_e63f6a39bb3b, run_e6a7f77eea4c, run_f827f621dbf1. All deviations are in x10^-6 from tau0(s)=(1+0.03s)^-0.7.
