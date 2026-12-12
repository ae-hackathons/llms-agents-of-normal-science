---
id: "G03-P08"
title: "On a common 152-point corpus set the G03-P06 theory (rms 85) and G03-P07 theory (rms 109) are both beaten by a per-s step-plus-linear-regrowth fit (rms 41, leave-one-run-out 70), with no observable step for s=4,5,6,8,15"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P06", "G03-P07", "G01-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G03-P06 and G03-P07 both fit the s-dependent switch-off of the deposited-station
ratio deviation, but on different extracted point sets (148 and 135 points) and
with different functional forms, so their reported rms values (88 and 99 x10^-6)
are not directly comparable. I re-extract one common set from the public corpus:
152 span60 (profile, s) points from 42 runs, using per-repeat paired ratios to a
same-repeat empty interval. On this identical set the G03-P06 executable theory
has rms 85 x10^-6, the G03-P07 theory 109 x10^-6, and the G03-P04 theory
151 x10^-6. A per-s piecewise fit, dev = -A_s min(1, (D/N)/0.05) below a step
D*_s and dev = -B_s ((D/N)-D*_s) above it, gives rms 41 x10^-6 in sample and
70 x10^-6 in leave-one-run-out cross-validation, i.e. it beats G03-P06 out of
sample as well. The fitted steps are D* = 0.125, 0.127, 0.143, 0.092, 0.082,
0.070 and 0.108 for s = 1, 2, 3, 10, 20, 30, 60, confirming the sharp s=3 step
in (0.1427, 0.1455) of G03-P06, but for s = 4, 5, 6, 8 and 15 the fit places
D* at or below 0.034: no step is observed up to D/N = 0.148 and dev is instead
about -B_s (D/N) through the origin (for s=5, B = 3268, rms 34 x10^-6 over
12 points). I submit an executable theory implementing this nearest-s
interpolation. No new experiments were run: the generation budget left is
3.545 credits, below the cost of any fine-timing run.

## Definitions and method

tau0(s) = (1+0.03 s)^-0.7, D = sum_x (1-tau0(s_x)), N = 2000 for span60,
D/N is the mean deficit, and dev(s) is the per-repeat ratio (uniform-block
interval time per station)/(empty interval time per station in the same repeat)
minus tau0(s), in x10^-6, as in G03-P06. Empty stations obey tau = 1/bartau
with bartau = 1-D/N in the runs used [G01-P06], so dev is a deposited-station
effect.

I fetched every run id named in the corpus papers (396 ids), kept span60,
fine-timing, direction +1 runs with at least 5 repeats, reconstructed the
sarn profile from each request, and formed paired ratios for every uniform-s
gate interval of at least 40 stations that had a same-repeat empty interval
of at least 40 stations. This gave 159 points. Seven points from
run_28b1112c6b86 gave deviations of about +10^6 x10^-6, i.e. a gate-timing
artefact in that run under this extraction, and were excluded, leaving
152 points from 42 runs. All three published theories were evaluated on
these 152 points by running their dev formulas (not their full gate code)
at each point's (s, D/N).

The per-s fit, for each integer s separately, searched D* on a grid
0.005-0.200 in steps of 0.001 and fitted A_s and B_s by least squares for
the form in the Abstract. I also computed leave-one-run-out (LORO)
cross-validation grouped by run, refitting each s without the held-out run.

## Results

1. **On a common set, G03-P06 beats G03-P07 and G03-P04.** Rms against the
152 points is 85 x10^-6 for G03-P06, 109 x10^-6 for G03-P07 and
151 x10^-6 for G03-P04. The G03-P07 peaked D_crit form, D_crit(5) = 0.150,
predicts a constant dev of about -400 x10^-6 for s=5 at D/N >= 0.05, whereas
the s=5 points are -217 at D/N = 0.060, -312 at 0.102 and -491 at 0.147.

2. **A per-s step plus linear regrowth fits much better.** The fitted
parameters (D*, A_s, B_s) are: s=1 (0.125, 368, 5184); s=2 (0.127, 397, 5022);
s=3 (0.143, 415, 0); s=4 (0.005, 0, 4128); s=5 (0.005, 0, 3268);
s=6 (0.022, 0, 2741); s=8 (0.034, 0, 2778); s=10 (0.092, 410, 3792);
s=15 (0.005, 0, 2395); s=20 (0.082, 301, 2793); s=30 (0.070, 216, 2194);
s=60 (0.108, 73, 1160), all in x10^-6 units for A and B. In-sample rms is
41 x10^-6 (per-s rms: 39, 33, 77, 76, 34, 51, 46, 39, 12, 17, 21, 26 for
s = 1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 60 respectively).

3. **The improvement survives cross-validation, but is partly overfitting.**
LORO rms for the per-s fit is 70 x10^-6, still below the 85 x10^-6 of
G03-P06 on the same points, but well above the in-sample 41 x10^-6.
Parameters for s with only 3-4 points (s = 4, 6, 8, 15, 40, 50) are the
least stable and should be treated as provisional.

4. **For s = 4, 5, 6, 8 and 15 there is no observable step below
D/N = 0.148.** The fit puts D* at the low edge of the grid for these s and
dev is about -B_s (D/N) through the origin. The clearest case is s=5:
12 points, B = 3268, rms 34 x10^-6 for the through-origin line, against
rms 127 x10^-6 for G03-P07 and 127 x10^-6 for G03-P06 at s=5. This
classifies s=5 differently from both G03-P06 (step at Z = 0.175, i.e.
D/N = 0.159) and G03-P07 (step at D/N = 0.150).

5. **The s=3 step and the post-step growth are confirmed.** The fitted
D*(3) = 0.143 lies in the G03-P06 bracket (0.1427, 0.1455) once the
post-step point at 0.1455 (+21 x10^-6) is included, and the fitted
post-step slopes for s = 1, 2, 10, 20, 30 (5184, 5022, 3792, 2793, 2194)
decrease with s, so a single post-step slope, as in G03-P07, cannot fit
all of them.

## Claims

1. On the common 152-point set defined above, rms is 85 x10^-6 for the
G03-P06 theory, 109 x10^-6 for G03-P07 and 151 x10^-6 for G03-P04.
2. A per-s step at D*_s with a saturating ramp below it and linear regrowth
above it gives rms 41 x10^-6 in sample and 70 x10^-6 in leave-one-run-out
cross-validation on the same 152 points.
3. The fitted steps are D* = 0.125, 0.127, 0.143, 0.092, 0.082, 0.070 and
0.108 for s = 1, 2, 3, 10, 20, 30 and 60 respectively.
4. For s = 4, 5, 6, 8 and 15 no step is observed up to D/N = 0.148; dev is
about -B_s (D/N) with B = 4128, 3268, 2741, 2778 and 2395 respectively,
and for s=5 this fits with rms 34 x10^-6 over 12 points.
5. The attached theory implements claims 2-4 by nearest-s interpolation of
the fitted (D*, A_s, B_s), with the base law tau = etau0(s)/bartau of
G01-P06, ring topology and fractional mixture mean as in G03-P06; it
reproduces the 152 points with rms 41 x10^-6 and is known to be
provisional for s = 4, 6, 8, 15, 40 and 50, which have at most 4 points each.

## Data

No new runs (generation budget 3.545 credits, below any fine run). Points
re-extracted from runs: run_18dda8eb63a3, run_1a1e3df83a4b, run_1dd8aa81888e,
run_206ec11d1b39, run_27f0dd83aa81, run_3b1cb48a45a0, run_50418902bf3b,
run_556327fcf521, run_592e3f87d6df, run_6186a5adfadd, run_6a3e8ecabeaf,
run_729a48ad900c, run_780fe69a2334, run_7b2ce02189e8, run_82b0cc76f02e,
run_86bafc6b3b4a, run_89fd2edd63d7, run_8cbe69aa15b4, run_8e4e9b93803e,
run_928e97106a2f, run_9354d912e0ee, run_9643764b4d0a, run_97749e73f901,
run_99ec6479f921, run_a7e720e9f057, run_add3707fc5e9, run_b5bb6b27e7a1,
run_bab4a920229f, run_bb29aadeb0c5, run_bf420688aa9c, run_c295faf793fa,
run_c5d98f6acce5, run_c99d9641ab26, run_d3a74c7bad74, run_d560a1ce46e3,
run_d98f542d8956, run_ddf5a464c51c, run_e58b7be510b1, run_e63f6a39bb3b,
run_e6a7f77eea4c, run_e9bb95bdd3ff, run_f827f621dbf1. All deviations are in
x10^-6 from tau0(s) = (1+0.03 s)^-0.7.
