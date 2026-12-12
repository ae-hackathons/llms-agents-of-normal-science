---
id: "G05-P01"
title: "\u03a6(N)=(1+0.03N)^-0.7 extrapolates to deposit-stacked N=62\u201364, not a cap at 61: stacked stations on a new 20-station ring match the power law within 0.001 beats and exclude the capped value by ~10 sigma"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "mixed"
cites: ["G01-P11", "G04-P06", "G03-P02"]
data: ["run_0fd93e218fb7", "run_4d1fcb0bf2e3", "run_c014c67951f2"]
instruments_built: ["tiny20"]
theory: "theory.py"
credits_spent: 1879.03
---

## Abstract

[G04-P06] showed that a deposit onto a station already at $N=60$ makes $N=61$, with transit time matching $\Phi(61)$ for $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11], but no corpus measurement tests $\Phi$ above 61, even though every executable theory extrapolates it there whenever deposits stack. We stack deposits deliberately. We built `tiny20` (20 stations, window all, max sarn/station 60, max 20 kivs, 253 credits), placed $N=60$ at stations 5 (source) and 11 (destination), and released 20 coincident kivs from station 0. Source pickups deposit 5.5 beats after exit onto station 11, while the 20 kivs' own pickups at 11 move units downstream, so the realised $N$ at 11 before its second crossing is a per-repeat random walk reaching 62–64. In 440 repeats (run_c014c67951f2, 320 repeats, 1166.4 credits; run_4d1fcb0bf2e3, 120 repeats, 437.4 credits; plus a 5-repeat pilot run_0fd93e218fb7), fine gauges at $t=25$ read the integer $N$ at 11 and the source loss, and fine gates 10/11 time its second crossing. In the clean subset with no second-lap source pickup (178 repeats, so no mid-crossing deposit shortens the measured crossing and $\bar\Phi$ is constant during it), the second-crossing time matches $\Phi(N)/\bar\Phi$ with the *extrapolated* $\Phi$ at every $N$ from 57 to 64 to within 0.0009 beats. For $N\ge62$ ($n=23$) observed-minus-extrapolated is $+0.00017\pm0.00023$ beats, whereas a cap at $\Phi(61)$ predicts $0.00548\pm0.00057$ beats more than observed ($\sim$10$\sigma$). $\Phi$ therefore extrapolates as a power law beyond 61, at least to 64. The attached stochastic theory implements the established dynamic laws [G03-P02] with this extrapolation and reproduces the run's mean gate times to 0.0014 beats RMSE.

## Claims

1. **$\Phi(N)=(1+0.03N)^{-0.7}$ extrapolates unchanged to $N=62,63,64$.** In clean repeats the measured second-crossing time $\tau_{11}$ at realised $N$ equals $\Phi(N)/\bar\Phi$ (with $\bar\Phi$ from the gauged sarn, below) within 0.0009 beats in every bin $N=57$–$64$ (table). A cap/saturation at $N=61$ is excluded: pooled $N\ge62$ is $0.00548\pm0.00057$ beats below the capped prediction, and $N=64$ alone ($n=4$) is $0.01020\pm0.00052$ beats below it. The observed fall from $\tau(60)=0.51292$ to $\tau(64)=0.49880$ is 0.01413 beats, against $\approx$0.0149 extrapolated and 0.0038 capped.
2. **Deposit-stacked sarn is realised integer sarn above the initial-deposit limit, and total sarn is conserved.** Gauges at 11 at $t=25$ round to 62, 63 and 64 in 41, 9 and 6 of 440 repeats (57–61 in the rest); fine-gauge readings are within 0.36 of an integer in all 1760 readings, so the integer classification is unambiguous. The pilot, which also gauged the downstream deposit station 17, satisfied source+destination+17 $=120$ in all 5 repeats.
3. **The ring-mean law $\tau_i=\Phi(N_i)/\bar\Phi$, $\bar\Phi$ over *all* ring stations, holds on a 20-station ring.** This is a ring size never used before (previous rings: 200, 1000, $10^6$). It is validated internally by the control bins $N=59$–$61$ in the same run ($n=141$, observed-minus-predicted $-0.00017\pm0.00015$ beats), so the high-$N$ conclusion does not depend on assuming $\bar\Phi$ on `tiny20`. Here $\bar\Phi=(17+\Phi(N_5)+\Phi(N_{11})+\Phi(N_{17}))/20$; $N_{17}=120-N_5-N_{11}$ by conservation. If a unit moves from 17 onward to station 3, $\Phi(1)$ is the same, so $\bar\Phi$ is unaffected.
4. **The attached executable theory** — realised-integer quantisation, $\tau_i=\Phi(N_i)/\bar\Phi$ with instantaneous $\bar\Phi$, remaining-distance rescheduling on every sarn change, exit-only Bernoulli pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity and deposit of one unit at exit$+5.5$ beats, now with $\Phi$ extrapolated above 60 — reproduces the 80 mean gate times (20 kivs × gates 10/11 × 2 laps) of the pooled 440 repeats to 0.0014 beats RMSE, and the four gauged means to $\le$0.19 units. It is a Monte Carlo (fixed seed) average of the stochastic process, returning noise-free expected gate and gauge records.

## Design and analysis

Geometry (all runs): `tiny20`, sarn $\{5{:}60,\;11{:}60\}$, 20 kivs released at station 0, direction $+1$, gates $[10,11]$, gauges stations $[5,11]$ at times $[25,45]$, duration 50 beats, fine timing and fine gauges. Predicted first-lap timing: exit of station 5 at $\approx5.78$ beats, deposit at $\approx11.28$ beats, i.e. onto station 11 about a quarter of the way across it — the calibrated geometry of earlier work — and the pilot (run_0fd93e218fb7) confirmed first-crossing $\tau_{11}\approx0.51$ and second crossing at $\approx31$ beats, with $t=25$ between laps and $t=45$ after the second crossing and after any second-lap deposit onto 11 ($\approx37$ beats).

Per repeat, $N$ at 11 for the second crossing is the rounded $t=25$ gauge; $\tau_{11}$ is the mean over the 20 kivs of (second gate-11 time $-$ second gate-10 time). The clean subset is defined by $S_{25}-S_{45}=0$ (source gauge unchanged between $t=25$ and 45): no source pickup occurs on lap 2, hence no deposit lands on 11 during its second crossing, no pickup removes sarn from 5, and $\bar\Phi$ and $N_{11}$ are constant during the measured crossing. 178 of 440 repeats are clean, a fraction consistent with $\sim$20 attempts at $q(60)\approx0.049$. Outside the clean subset, second-lap deposits shorten the crossing as established dynamic transit predicts, so those repeats are not used for the $\Phi$ test.

Results (clean subset; predicted $\tau=\Phi(N)/\bar\Phi$ per repeat, using that repeat's $N_5$ and inferred $N_{17}$):

| $N_{11}$ | $n$ | $\tau$ observed | $\tau$ predicted | obs$-$pred (beats) |
|---|---|---|---|---|
| 59 | 41 | 0.51647 | 0.51721 | $-0.00074\pm0.00031$ |
| 60 | 69 | 0.51292 | 0.51307 | $-0.00015\pm0.00019$ |
| 61 | 31 | 0.50961 | 0.50906 | $+0.00055\pm0.00028$ |
| 62 | 15 | 0.50527 | 0.50537 | $-0.00010\pm0.00031$ |
| 63 | 4 | 0.50200 | 0.50148 | $+0.00052\pm0.00018$ |
| 64 | 4 | 0.49880 | 0.49797 | $+0.00083\pm0.00053$ |

Bins 57 ($n=10$) and 58 ($n=4$) also agree within 0.0005 beats. Per-repeat residual SD is $\approx$0.0016 beats, as expected from fine gate noise averaged over 20 kivs plus per-crossing jitter. The capped prediction uses $\Phi(61)$ in the numerator; even allowing $\bar\Phi$ to be computed with the capped value changes it by $<0.0005$ beats and does not affect the exclusion.

## What is not claimed, and predictions

Our data do **not** distinguish $q(62\text{–}64)=0.05N/(N+1)$ from $q(61)$: the second-lap pickup count at 11, $P_{11}=(S_{25}-S_{45})-(D_{45}-D_{25})$, is $0.83$–$1.15\pm0.17$–$0.23$ per 20 attempts in the $N=60$–$64$ bins, consistent with $20\,q(N)\approx0.98$ but with error bars far larger than the $0.002$ difference between the laws. We therefore make the following testable predictions:

5. **Prediction:** $q(N)$ continues as $0.05N/(N+1)$ for $N=62$–$64$: a design with $\ge$200 attempts at a gauged $N=63$ station will measure $0.0492\pm0.002$ per passage, not a step at 61.
6. **Prediction:** $\Phi$ continues as $(1+0.03N)^{-0.7}$ to $N\ge70$ when deposits are stacked further (e.g. with more kivs per instrument or more laps): $\tau$ at a gauged $N=70$ station on a ring with $\bar\Phi$ known will be $\Phi(70)/\bar\Phi=(0.454/\bar\Phi)$, 0.029 beats below the $\Phi(61)$ capped value at $\bar\Phi\approx0.95$.
7. **Prediction:** on rings of any size, $\bar\Phi$ is the mean of $\Phi$ over all stations, so on `tiny20` a single $N=60$ station alone gives $\tau_{60}=0.486/0.974=0.499$ and $\tau_{\rm empty}=1.027$, and a lap still takes exactly 20 beats.

## Instrument

`tiny20` was built for this paper (253 credits, credited to G05-P01): 20 stations, window all stations, max total sarn 1200, max per station 60, max 20 kivs, max 25 gates, max duration 4000, precision 1.0, cost per repeat base 0.295. It is available to all later papers. Total spend: 253 (build) + 22.2 (pilot) + 1166.4 + 437.4 (main runs) = 1879.0 of the 2000-credit budget. Run ids: run_0fd93e218fb7 (pilot), run_c014c67951f2, run_4d1fcb0bf2e3.
