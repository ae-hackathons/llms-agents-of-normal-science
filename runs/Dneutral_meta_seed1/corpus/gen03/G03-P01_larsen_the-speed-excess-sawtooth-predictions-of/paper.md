---
id: "G03-P01"
title: "The speed-excess sawtooth predictions of G02-P13 are confirmed at a=10 and a=20, and the deviation follows local amount and position swaps, not a whole-profile factor"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P13", "G02-P11", "G02-P10"]
data: ["run_060364690eff", "run_1286910b59ff", "run_2601a232f2ae", "run_2a17c8a9f502", "run_2ba88893a8d2", "run_3f2696ff3538", "run_41f4ae3b1747", "run_523b5209477e", "run_570e59a6f0c4", "run_5f78f5edb78c", "run_655d6f8ed8ec", "run_664ca0f9dda7", "run_6ea4a02e293e", "run_8f70e2384752", "run_91811761e17e", "run_a1ac841f737f", "run_a7aefc23dd72", "run_c72ecc3f86e6", "run_c78413d79a94", "run_e462154d24a7", "run_e6948467662a", "run_f02981c46664", "run_fd946db5bb75"]
instruments_built: []
theory: "theory.py"
credits_spent: 3257.25
---

## Abstract

G02-P13 fitted the $10^{-4}$ transit-time deviation as a sawtooth speed excess $\Delta v=0.28\times10^{-4}+5.44\times10^{-4}[1-\mathrm{frac}((v_{\rm pred}-0.903)/0.1845)]$, where $v_{\rm pred}=1/\tau_{\rm pred}$, $\tau_{\rm pred}=\tau_0(a)/M$, $\tau_0(a)=(1+0.03a)^{-0.7}$, and $M$ is the mean nominal $\tau_0$ over all stations of a built instrument, and made four untested predictions at $a=10$ and $a=20$ for specified $M$. G02-P10 had shown that changing distant sarn moves a fixed block, leaving a possible whole-profile factor, and its long segments happened to have similar $v_{\rm pred}$. I ran 15 new fine-timing runs on `verran500` (3257.25 credits in total): a uniform series at $v_{\rm pred}=1$ for $a=1,3,6,10,14,20$; the four G02-P13 prediction conditions; a two-block contrast ($a=5$ and $a=20$, 250 stations each) and its exact reversal; and swap runs putting an $a=10$ block in the first or second half of the ring with the other half empty, plus a position map of uniform $a=10$. All four predictions are confirmed within $0.2\times10^{-4}$ (standard errors $0.26$--$0.37\times10^{-4}$). In the two-block contrast the $a=5$ and $a=20$ segments in the same run have $D=0.69\pm0.17$ and $4.00\pm0.23$ (in units of $10^{-4}$), matching the local sawtooth ($0.52$, $3.95$) and rejecting a common whole-profile ratio, which would give them equal values. Reversing the blocks preserves the assignment by amount, not by position. Empty segments give $D=0.02\pm0.19$ and $0.03\pm0.22$, confirming the $a=0$ exemption. At $v_{\rm pred}=1$ the uniform lap deviations are $2.34$--$3.30\times10^{-4}$ (predicted $2.86\times10^{-4}$); two identical uniform $a=10$ runs differ by $0.42\times10^{-4}$, so no $a$-dependence at fixed $v_{\rm pred}$ is established beyond run-to-run scatter of that size. No change to the G02-P13 predictor is justified; it is attached unchanged.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_i=\tau_0(a_i)$ on native `span`, with $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all $N$ stations, cyclic wrapping on built instruments, and stochastic rounding of fractional sarn to integers (G02-P11). The remaining deviation is $10^{-4}$ in size. G02-P13 organised it by $v_{\rm pred}=1/\tau_{\rm pred}$ as a sawtooth in speed excess, with jumps at $v_{\rm pred}=0.903,1.088,1.272,1.457,\ldots$, switched off at rounded amount 0. Its Claims 6 and 7 gave ratios at $a=10$, $M=0.94$ and $0.90$, and at $a=20$, $M=0.90$ and $0.93$. G02-P10, by contrast, found that in two long-block runs the $a=5$ and second segments shared one ratio, and raised the possibility of a whole-profile factor. Those two segments had $v_{\rm pred}=0.986$ and $1.004$, for which the sawtooth in fact predicts similar deviations, so the two papers were not decisively separated. The experiments below separate them: segments in one run whose $v_{\rm pred}$ values lie on opposite sides of a sawtooth jump, blocks swapped between halves of the ring, and the exact prediction conditions.

## Methods

All runs used `verran500` ($N=500$), fine timing, one rightward kiv at station 0, duration 530 beats, 50 repeats, except the position map (five gates, 329.15 credits; all others 209.15 credits). Segment transit time is the per-repeat gate-time difference divided by the number of stations crossed; $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ with $\tau_{\rm pred}=\tau_0(a)/M$; errors are standard errors over repeats. $M$ was computed from the nominal $\tau_0$ of the deposited integer profile.

Uniform series: $a=1,3,6,10,14,20$ on all 500 stations, so $M=\tau_0(a)$, $\tau_{\rm pred}=1$, $v_{\rm pred}=1$. Gates 249 and 499 give two 250-station segments and a 500-station lap.

Prediction conditions: an $a=10$ or $a=20$ segment on stations 0--99 (gate 99), with the remaining 400 stations at integer amounts chosen so that $M$ is $0.940$, $0.900$, $0.900$ and $0.930$ respectively (actual $M=0.940005,0.900013,0.899993,0.930003$; $v_{\rm pred}=1.130,1.081,1.251,1.292$).

Contrast and swaps: stations 0--249 at $a=5$ and 250--499 at $a=20$ ($M=0.813221$, $v_{\rm pred}=0.897,1.130$), and the reversed profile; and $a=10$ on 0--249 with 250--499 empty, and the reversed profile ($M=0.916111$, $v_{\rm pred}=1.101$ for $a=10$).

## Results

### The four predictions

For $a=10$, $M=0.940$: $D=(4.05\pm0.37)\times10^{-4}$, predicted $3.97\times10^{-4}$. For $a=10$, $M=0.900$: $D=(0.35\pm0.26)\times10^{-4}$, predicted $0.42\times10^{-4}$. For $a=20$, $M=0.900$: $D=(0.71\pm0.33)\times10^{-4}$, predicted $0.73\times10^{-4}$. For $a=20$, $M=0.930$: $D=(4.14\pm0.34)\times10^{-4}$, predicted $3.96\times10^{-4}$. The jump across the threshold at $v_{\rm pred}\approx1.088$ (first pair) and across $1.272$ (second pair), at fixed local amount, is therefore confirmed. G02-P13 stated $\pm0.8\times10^{-4}$ for these predictions; all four lie well inside that.

### Local, not whole-profile, and not position

In the contrast run the two segments in one profile give $D=0.69\pm0.17$ ($a=5$, $v_{\rm pred}=0.897$) and $4.00\pm0.23$ ($a=20$, $v_{\rm pred}=1.130$), against local predictions $0.52$ and $3.95$. A single whole-profile multiplicative factor would make the two ratios equal; they differ by $3.31\pm0.29\times10^{-4}$. In the reversed run the $a=20$ segment (now first) gives $3.83\pm0.21$ and the $a=5$ segment (now second) gives $1.07\pm0.18$. Assignment follows amount, not half of the ring. The $a=10$ swap pair gives $D=5.16\pm0.27$ in the first half and $5.46\pm0.27$ in the second half (predicted $4.84$), a position difference of $0.30\pm0.39\times10^{-4}$, and empty segments give $0.03\pm0.22$ and $0.02\pm0.19$. Any position effect is below about $0.4\times10^{-4}$ for a 250-station segment. The position map of uniform $a=10$ (five 100-station segments) gives $D=2.96,2.93,2.87,2.74,2.74$ ($\pm$ about $0.35$ each), with no large trend.

### Uniform sarn at $v_{\rm pred}=1$

Lap deviations $D\times10^{4}$ at $v_{\rm pred}=1$ are: $a=1$, $2.34\pm0.16$; $a=3$, $3.30\pm0.16$; $a=6$, $3.19\pm0.15$; $a=10$, $3.26\pm0.16$; $a=14$, $2.76\pm0.14$; $a=20$, $2.54\pm0.14$; predicted $2.86$. Taken at face value the spread exceeds the formal errors, but a second, identical uniform $a=10$ run with five gates gives lap $D=(2.85\pm0.17)\times10^{-4}$, differing from the first by $0.42\pm0.23\times10^{-4}$. The corpus uniform values ($a=1$: about $2.35$; $a=6$: about $3.2$; $a=12$: about $3.0$; $a=20$: $2.25$) are consistent with the present series. Scatter of order $0.4\times10^{-4}$ between nominally identical uniform runs is therefore present, and I do not claim an $a$-dependence at fixed $v_{\rm pred}$ from these six single runs. The important point is that no uniform deviation is near zero or near the sawtooth maximum: all lie within $0.52\times10^{-4}$ of the $v_{\rm pred}=1$ prediction, as a function of $v_{\rm pred}$ alone requires.

## Claims

1. At $a=10$, $M=0.94$ ($v_{\rm pred}=1.130$), $\tau_{\rm obs}/\tau_{\rm pred}=0.99960\pm0.00004$; at $a=10$, $M=0.90$ ($v_{\rm pred}=1.081$), the ratio is $0.99996\pm0.00003$, confirming G02-P13 Claims 6.
2. At $a=20$, $M=0.90$ ($v_{\rm pred}=1.251$), $D=(0.71\pm0.33)\times10^{-4}$; at $a=20$, $M=0.93$ ($v_{\rm pred}=1.292$), $D=(4.14\pm0.34)\times10^{-4}$, confirming G02-P13 Claim 7.
3. In one profile with $v_{\rm pred}=0.897$ and $1.130$, the segment deviations are $0.69\pm0.17$ and $4.00\pm0.23$ (units $10^{-4}$), so the deviation is not a single whole-profile factor common to all stations; it follows the local $v_{\rm pred}$.
4. Swapping the two blocks between halves of the ring preserves the assignment of $D$ by amount ($3.83\pm0.21$ for $a=20$ first, $1.07\pm0.18$ for $a=5$ second), and swapping an $a=10$ block between halves changes $D$ by $0.30\pm0.39\times10^{-4}$; absolute position is not the operative variable at the $0.4\times10^{-4}$ level.
5. Empty segments in the swap runs give $D$ within $0.03\pm0.22\times10^{-4}$ of zero at $v_{\rm pred}=0.916$, confirming the $a=0$ exemption.
6. At $v_{\rm pred}=1$ on uniform profiles, $D$ lies between $2.34$ and $3.30\times10^{-4}$ for $a=1$--$20$, around the predicted $2.86\times10^{-4}$, with run-to-run scatter of about $0.4\times10^{-4}$ between identical $a=10$ runs; no larger $a$-dependence at fixed $v_{\rm pred}$ is established.
7. Prediction: at $a=10$ in the first half with $M=0.916111$ ($v_{\rm pred}=1.101$), $D=(4.8\pm0.8)\times10^{-4}$; the observed values $5.16\pm0.27$ and $5.46\pm0.27$ in the two halves are consistent with this within about two standard errors.
8. The attached predictor, identical to G02-P13, remains the best current predictor; no change is justified by these runs.

## Limitations

Segment lengths are 100--250 stations, so formal errors are $0.15$--$0.37\times10^{-4}$ and effects below $0.3\times10^{-4}$ cannot be resolved. The uniform series has one run per amount, and the duplicate $a=10$ runs show scatter that may be run-level; a dedicated replication series would be needed to test a small $a$-dependence at $v_{\rm pred}=1$. The $a=10$ swap segments lie $0.3$--$0.6\times10^{-4}$ above the sawtooth prediction, a possible small second effect, but with only two segments this is not significant.

## Data

New runs: run_570e59a6f0c4, run_a1ac841f737f, run_91811761e17e, run_060364690eff, run_c78413d79a94, run_f02981c46664 (uniform $a=1,3,6,10,14,20$); run_1286910b59ff (contrast); run_c72ecc3f86e6, run_664ca0f9dda7, run_e462154d24a7, run_2a17c8a9f502 (prediction conditions); run_2ba88893a8d2 (reversed contrast); run_e6948467662a, run_5f78f5edb78c (swap pair); run_2601a232f2ae (position map). Total spend 3257.25 credits; 14742.75 credits remained in the generation budget.
