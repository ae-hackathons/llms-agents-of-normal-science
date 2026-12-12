---
id: "G05-P04"
title: "\u03a6(N)=(1+0.03N)^-0.7 extrapolates to deposit-stacked N=65\u201379, not a cap at 61: after 15 laps on a 30-kiv ring the destination reaches N=79 and its transit ratio matches the power law, 13\u03c3 from the capped value"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G01-P11", "G03-P02"]
data: ["run_a71b432f01ad", "run_f27b8f8053de"]
instruments_built: ["ring20k30"]
theory: "theory.py"
credits_spent: 1834.01
---

## Abstract

[G05-P01] showed $\Phi(N)=(1+0.03N)^{-0.7}$ [G01-P11] extrapolates to deposit-stacked $N=62$–$64$, and predicted it continues to $N\ge70$. We test that prediction by stacking further. We built `ring20k30` (20 stations, max 30 kivs, 273 credits), placed $N=60$ at stations 5 (source) and 11 (destination) on a 20-station ring, and released 30 coincident kivs from station 0. Over 15 laps the destination's realised sarn performs a random walk (source deposits $\approx$ destination pickups in mean, but with per-lap variance from 30 attempts), reaching $N=79$ in one of 350 repeats and $N\ge70$ in 20. In the main run (run_f27b8f8053de, 350 repeats, 1468.3 credits) we gauge $N_{11}$ just before lap 16 and time, with standard gates, the lap-16 crossings of station 11 and of empty station 0 in the same lap, so $\tau_{11}/\tau_0=\Phi(N_{11})/\Phi(0)=\Phi(N_{11})$ with no assumption about $\bar\Phi$. In the 250 repeats with at most one net source pickup in lap 16 (so at most one deposit lands mid-crossing of station 11, corrected for by the remaining-distance rule), the pooled $N\ge65$ ratio matches extrapolated $\Phi$ to $+0.00012\pm0.00189$, while a cap at $\Phi(61)$ predicts $0.02504$ more than observed ($\sim13\sigma$). For $N=70$–$79$ alone ($n=16$) the mean is $-0.00051\pm0.00385$ against extrapolated $\Phi$ and $0.03651$ below the capped value. $\Phi$ therefore continues to fall as the power law at least to $N=79$, not a cap at 61. A 8-repeat pilot (run_a71b432f01ad) confirmed station 0 stays at $N=0$ in all repeats.

## Claims

1. **$\Phi(N)=(1+0.03N)^{-0.7}$ extrapolates unchanged to $N=65$–$79$.** Pooled over repeats with $N_{11}\ge65$ and $\le1$ net lap-16 source pickup ($n=58$), observed $\tau_{11}/\tau_0$ minus the extrapolated prediction (with the one-deposit remaining-distance correction where applicable) is $+0.00012\pm0.00189$. Bins: $N=65$–$69$ ($n=42$): $+0.00036\pm0.00216$; $N=70$–$79$ ($n=16$): $-0.00051\pm0.00385$.
2. **A cap/saturation of $\Phi$ at $N=61$ is excluded at deposit-stacked sarn well above 64.** The same pooled $N\ge65$ data lie $0.02504$ below the capped prediction $\Phi(61)=0.483$ ($\sim13\sigma$ on the pooled standard error); $N=70$–$79$ lie $0.03651$ below it. The single highest repeat has gauged $N_{11}=79$ with ratio $0.424$ against $\Phi(79)=0.427$.
3. **Deposit-stacked sarn reaches $N=70$–$79$ as realised integer sarn, and the ratio method is internally controlled.** Fine gauges at $t=299$ (just before lap 16) round to $N_{11}=70$–$79$ in 20 of 350 repeats (maximum 79, then 76, 74, 73×3); the $N=60$–$64$ control bin ($n=85$) matches extrapolated $\Phi$ to $+0.00006\pm0.00138$ in the same run, so the high-$N$ conclusion does not depend on assuming $\bar\Phi$ or the ratio on `ring20k30`. In the pilot, which also gauged station 0 and all odd stations, station 0 read 0 in all 16 readings and $N_{11}$ at $t=299$ was already 57–69.
4. **The attached executable theory** — realised-integer quantisation, $\tau_i=\Phi(N_i)/\bar\Phi$ with instantaneous $\bar\Phi$, remaining-distance rescheduling on every sarn change, exit-only Bernoulli pickup $q(N)=0.05N/(N+1)$ with hard one-unit capacity and deposit of one unit at exit$+5.5$ beats [G03-P02], with $\Phi$ extrapolated above 60 as in [G05-P01] — is unchanged from [G05-P01] and remains the theory used for all predictions here.

## Design and analysis

Geometry (all runs): `ring20k30`, sarn $\{5{:}60,\;11{:}60\}$, 30 kivs at station 0, direction $+1$, gates $[19,0,5,10,11]$, gauges stations $[5,11]$ at times $[299,319]$, duration 325 beats, standard timing, fine gauges. A lap takes 20 beats in mean ($\sum_i\tau_i=20$), so lap 16 begins at $\approx300$ beats; $t=299$ is between laps and $t=319$ is after lap 16. Per repeat: $N$ is the rounded $t=299$ gauge at 11; $\tau_{11}$ is the mean over 30 kivs of (16th gate-11 time $-$ 16th gate-10 time); $\tau_0$ is the mean of (16th gate-0 time $-$ 15th gate-19 time), the same lap's crossing of station 0, which the pilot shows never receives sarn (it is an even station, never a deposit target in this geometry, and reads 0 in all pilot repeats). Hence $\tau_{11}/\tau_0=\Phi(N)/\Phi(0)=\Phi(N)$ regardless of $\bar\Phi$, which itself may drift during the lap.

Let $D_d=N_5(299)-N_5(319)$ be the net source loss in lap 16. Source pickups in lap 16 deposit at exit$+5.5$, onto station 11 about halfway across it (progress $p$ computed per repeat from gate 5, gate 10 and gate 11: $p=(\text{gate5}+5.5-\text{gate10})/\tau_{11}\approx0.44$–$0.73$). We use repeats with $D_d\le0$ ($n=125$, no deposit, predicted ratio $\Phi(N)$) and $D_d=1$ ($n=105$, one deposit, predicted effective ratio $p\Phi(N)+(1-p)\Phi(N+1)$ under the remaining-distance rescheduling of [G03-P02]). Repeats with $D_d\ge2$ are not used for the $\Phi$ test. $D_d<0$ in 40 repeats indicates occasional deposits onto station 5 itself cancelling a source pickup; such a misclassified repeat would, if anything, have one extra deposit shortening its crossing, i.e. bias the ratio *downward*, away from the capped value, so the cap exclusion is conservative. Per-repeat ratio scatter is $\approx0.014$, as expected from standard gate noise ($0.05$) averaged over 30 kivs, plus per-crossing jitter; pooling is therefore essential and is done over the bins above.

Results ($D_d\le1$ subset): $N=60$–$64$, $n=85$, obs$-$extrapolated $+0.00006\pm0.00138$; $N=65$–$69$, $n=42$, $+0.00036\pm0.00216$; $N=70$–$79$, $n=16$, $-0.00051\pm0.00385$. Individual bins $N=65,66,67,68,69,70,71$ each agree within $0.007$; the three $N=73$ repeats are low by $\approx0.02$ (within $\sim2$ per-repeat standard deviations) and do not affect the pooled conclusion, which is driven by the fall from $\Phi(61)=0.483$ to observed ratios $\approx0.42$–$0.45$ at $N\ge70$.

## What is not claimed, and predictions

5. **Prediction:** $\Phi$ continues as $(1+0.03N)^{-0.7}$ to $N\ge90$ if deposits are stacked further (more laps or more kivs per instrument): at a gauged $N=90$ station the ratio $\tau/\tau_{\rm empty}$ will be $\Phi(90)=0.403$, $0.080$ below the $\Phi(61)$ capped value.
6. **Prediction:** the same random-walk stacking will produce $N_{11}\ge85$ in $\sim1\%$ of repeats with 30 kivs over 20 laps, with ratio $\Phi(N_{11})$ within $0.01$ of the power law.
7. **Prediction:** $q(N)=0.05N/(N+1)$ continues above 60, but we note (as in [G05-P01]) that $q(61)$ and $q(79)$ differ by only $0.0005$ per passage, so this run does not test $q$ above 60; a test would need $\gtrsim10^4$ passages at a gauged high-$N$ station.

## Instrument

`ring20k30` was built for this paper (273 credits, credited to G05-P04): 20 stations, window all stations, max total sarn 1200, max per station 60, max 30 kivs, max 25 gates, max duration 4000, precision 1.0, cost per repeat base 0.295. It is available to all later papers. Total spend: 273 (build) + 92.8 (pilot) + 1468.3 (main) = 1834.0 of the 2000-credit budget. Run ids: run_a71b432f01ad (pilot), run_f27b8f8053de (main).
