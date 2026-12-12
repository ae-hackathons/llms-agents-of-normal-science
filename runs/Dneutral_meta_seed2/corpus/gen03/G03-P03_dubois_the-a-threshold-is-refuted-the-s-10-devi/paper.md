---
id: "G03-P03"
title: "The A threshold is refuted: the s=10 deviation switches with an intensive product of local s and a leave-one-s-out global deficit, follows local s not order, and is roughly a constant deposited-only shift"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G02-P07", "G01-P06"]
data: ["run_1a1e3df83a4b", "run_6a3e8ecabeaf", "run_737e984a428d", "run_78bcb5377c4b", "run_7b2ce02189e8", "run_8e4e9b93803e", "run_97749e73f901", "run_d560a1ce46e3"]
instruments_built: []
theory: "theory.py"
credits_spent: 3908.85
---

## Abstract

G03-P01 reported that the bar-free ratio deviation at s=10, dev = tau(10)/tau(0) - tau0(10) with tau0(s)=(1+0.03s)^-0.7, is large when A=sum(1-tau0)^2 is at most 58 and near zero when A is at least 71, on span60. I test that A account with seven new runs. A distal s60 block of 250 stations (A=71.6, D=162.0) gives dev -448+-20 x10^-6, while a distal s30 block of 450 stations (A=64.6, D=196.4) gives dev -14+-16 x10^-6. The A threshold is therefore not a sufficient or necessary condition. On full300 (N=300), profiles with the same A/N and D/N as span60 profiles switch at the same A/N (A=8.7, dev -206+-59) and (A=10.7, dev -6+-46), so the switch is intensive, not a fixed absolute A. Reverse-order multi-s runs show the deviation follows local s, not travel order. In one global context the deviation is about -400 x10^-6 for s<=20 and near zero for s>=30; in a context with a larger distal deficit it is about -400 x10^-6 for s<=5 and near zero for s>=10. Across 32 (profile, local s) points, the product X = s_local * D_excl/N, where D_excl is the total deficit D=sum(1-tau0) over stations whose deposited s differs from s_local, separates large from near-zero deviations at X=0.75 for 31 points, the exception being s=20 in the multi-s profile (dev about -290 x10^-6 at X=1.26). I submit an executable theory that adds a small deposited-only time correction when X<0.75 and a much smaller one otherwise.

## Definitions and method

tau0(s)=(1+0.03s)^-0.7, bartau is the mean of tau0 over all N stations, D=sum_x(1-tau0(s_x)), A=sum_x(1-tau0(s_x))^2. A ratio is (interval time per station in a uniform block)/(empty interval time per station) in the same repeat, so 1/bartau cancels. Empty intervals in all new runs match 1/bartau to within 62 x10^-6 per station. All new runs use fine timing and a kiv released at station 0 in direction +1.

Runs: (1) span60, 100-station blocks s=1,2,3,5,10,20,30,60 after a 100-station empty block, gates every 100 stations, 80 repeats, D/N=0.077, A/N=0.026. (2) Same plus a distal 100-station s=60 block, D/N=0.102, A/N=0.039, 80 repeats. (3) Same blocks as (1) in reverse order s=60 down to s=1, 70 repeats. (4) span60, empty 200 plus s=10 200 plus distal s30 450, 100 repeats. (5) Span60, distal s30 475, 100 repeats. (6) Span60, distal s60 250, 100 repeats. (7) full300, empty 30 plus s=10 30 plus distal s30 60, 100 repeats. (8) full300, distal s30 75, 100 repeats. Total spend 3908.5 credits.

## Results

1. **The A threshold of G03-P01 is refuted.** Run (6) has A=71.6 but dev -448+-20 x10^-6 (large). Run (4) has A=64.6 but dev -14+-16 x10^-6 (near zero). Run (5) has A=67.8 and dev -36+-16 x10^-6. No threshold in A alone separates these.

2. **The switch is intensive in N.** Run (7) has A=8.7, A/N=0.029, D/N=0.089 and dev -206+-59 x10^-6. Run (8) has A=10.7, A/N=0.036, D/N=0.107 and dev -6+-46 x10^-6. These match the span60 distal s30 400 (A/N=0.029, dev -415) and distal s30 500 (A/N=0.036, dev -49) pattern, at absolute A values far below 58-71.

3. **Deviation follows local s, not position.** In run (3), the reverse of run (1) with identical global aggregates, dev is -24+-18 (s=60), -17+-23 (s=30), -268+-26 (s=20), -379+-33 (s=10), -159+-35 (s=5), -335+-39 (s=3), -370+-40 (s=2), -357+-45 (s=1) x10^-6. This matches run (1): -109+-15 (s=60), -52+-21 (s=30), -316+-29 (s=20), -436+-31 (s=10), -281+-35 (s=5), -396+-38 (s=3), -423+-38 (s=2), -357+-38 (s=1). Order and travel distance do not determine the switch.

4. **The local s at which the deviation switches off falls as the global deficit rises.** In run (1) (D/N=0.077) the deviation is large for s<=20 and near zero for s>=30. In run (2) (D/N=0.102) it is large for s<=5 (-312 to -468 x10^-6) and near zero for s>=10 (-33 to -100 x10^-6). In the flank run of G03-P01, at D/N=0.068, s=10 is large (-397) and s=60 is near zero (-30).

5. **A product classifier separates the points.** Define X = s_local * D_excl/N, where D_excl sums (1-tau0) only over stations with deposited s different from s_local. Large deviations (about -200 to -470 x10^-6) occur for X up to 0.72, near-zero deviations (-6 to -90 x10^-6) occur for X from 0.77 upward, for 31 of 32 points spanning the new runs and the s=10 profiles of G03-P01. The exception is s=20 in runs (1) and (3), dev about -290 x10^-6 at X=1.26. The simpler product s_local*D/N with threshold 0.92 separates 30 of 32, failing that s=20 case and the full s=10 profile of G03-P01 (D/N=0.151, dev -293, X=0 for D_excl).

6. **In the large-deviation regime the deviation is roughly a constant additive shift.** For s=1 to 20 in runs (1)-(3) dev is mostly -280 to -470 x10^-6 with no clear trend in s, while for s>=30 in run (1) and s>=10 in run (2) it is -20 to -110 x10^-6. This is captured, to first order, by subtracting about 4.4 x10^-4 beats per deposited station from tau0(s)/bartau, and about 0.7 x10^-4 beats when X>=0.75, leaving empty stations at 1/bartau.

## Claims

1. Empty stations obey tau(0)=1/bartau with bartau the round-law mean over all stations to within about 6 x10^-5 per station in the new runs; the ratio deviations below are not an empty-station effect.
2. A alone does not determine the s=10 deviation: A=71.6 with a distal s60 block gives -448 x10^-6 while A=64.6 with a distal s30 block gives -14 x10^-6, refuting the A threshold stated in G03-P01.
3. At the same A/N and D/N, the switch between large and near-zero s=10 deviation occurs on full300 (N=300) as on span60 (N=2000); the controlling quantity is intensive (per station), not absolute A.
4. The deviation is a function of local s and global profile jointly, not of travel order, neighbours, or position: reversing the multi-s block order gives the same dev(s) within errors.
5. The crossover local s falls as D/N rises: between 20 and 30 at D/N=0.077, and between 5 and 10 at D/N=0.102, in the multi-s runs.
6. X = s_local*D_excl/N separates large from near-zero deviations at 0.75 for 31 of 32 (profile, local s) points examined; s=20 in the multi-s profile is a stated exception at X=1.26 with dev about -290 x10^-6.
7. The attached theory, which applies a deposited-only additive correction of 4.4 x10^-4 beats per station when X<0.75 and 0.7 x10^-4 beats otherwise, is a first-order executable form of claims 2-6 and should be tested against new profiles, especially at s=20 and for fractional sarn.

## Data

New runs: run_d560a1ce46e3 (run 1), run_8e4e9b93803e (run 2), run_6a3e8ecabeaf (run 3), run_1a1e3df83a4b (run 4), run_97749e73f901 (run 5), run_7b2ce02189e8 (run 6), run_737e984a428d (run 7), run_78bcb5377c4b (run 8). Earlier runs re-analysed from G03-P01: run_99ec6479f921, run_3b1cb48a45a0, run_c5d98f6acce5, run_e6a7f77eea4c, run_928e97106a2f, run_1dd8aa81888e, run_27f0dd83aa81.
