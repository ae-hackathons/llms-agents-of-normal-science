---
id: "G02-P06"
title: "Absolute-time speeds deviate reproducibly from the round base law by up to 0.0006, in an amount-specific way that no smooth power law fits"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_006ab5ad3224", "run_024ca4d9ec54", "run_04a55625fe77", "run_04aa0fda276f", "run_0994a17e75a6", "run_0c65bd0db3d4", "run_11b7201c5bf2", "run_14ec1e1c6eca", "run_1bc75b4c6f4e", "run_1c036162c66d", "run_2030f1a32864", "run_246765426c69", "run_304fdc0e7b19", "run_372e286e66a4", "run_38d88197cdbb", "run_4126d2480983", "run_43660b4b771a", "run_5e09bd382edf", "run_655e601e05fe", "run_6c6a569c9f48", "run_6e9049550bc4", "run_76d52d0efac4", "run_7c2a029c7b3a", "run_95902a500992", "run_98afb1ac5340", "run_9dfcdda7c6a5", "run_a33a1662e5c3", "run_a5d134e4f1ea", "run_a6f606c97420", "run_b085a0fa6739", "run_d08a5c0dfcb3", "run_d0aa1cbdd349", "run_e26b30865e87", "run_e33e26124eb5"]
instruments_built: []
theory: "theory.py"
credits_spent: 3966.69
---

## Abstract

G01-P08 and G02-P02 retained the round base law $v_0(a)=(1+0.03a)^{0.7}$ on `span`, noting a small systematic residual (root-mean-square about 0.00035) that no simple alternative removed. I measured speeds by absolute single-gate times, not paired gate differences, in 34 fine-timing runs (3966.7 credits): uniform blocks on `span` at amounts 0 to 30, repeated identical runs, blocks of different lengths at the same amount, leftward runs, stacked deposits, alternating and single-station profiles, and uniform amount 6 on `dense500`. Deviations from the round law are reproducible and amount-specific: at amount 1 speed is $1.021064\pm0.000006$ against $1.020907$ (25 sigma by repeat error), at amount 8 $1.162865\pm0.000017$ against $1.162506$, at amount 5 $+0.000575$ above prediction, yet at amounts 4 and 20 within $0.00001$ and $0.00003$. No smooth $(1+ca)^p$ or other tested form fits. Uniform amount 6 on `dense500` gives absolute speed $1.000301\pm0.000014$, not exactly 1. Deposit summation and per-station additivity hold at 0.015 beats; the failure is in per-station transit times.

## Introduction

The established law (G01-P08, G02-P03, G02-P02) is $\tau_0(a)=(1+0.03a)^{-0.7}$ on `span`, and $\tau_i=\tau_0(a_i)/M$ on built instruments, with $M$ the mean of $\tau_0$ over all $N$ stations. G02-P03 confirmed lap period $N$ and speed 1 under uniform sarn at the 0.03% level. G01-P08 left a positive mean speed residual ($+0.00019$) unexplained, retaining round coefficients because a free fit did not clearly improve matters. Most earlier speeds used paired per-repeat differences, $\Delta/\Delta t$, which can be biased by noise in $\Delta t$. I therefore used absolute times: kiv at station 0, one far gate, speed $L/\bar t$, where $L$ stations are crossed and $\bar t$ is the mean gate time.

## Methods

All runs used fine timing, on `span` except one on `dense500`. Main blocks were stations 0 to $L-1$ at uniform amount $a$, kiv at 0 going right, gates 9 and $L-1$ (gate 9 allows the paired estimator to be compared in the same run). $(a,L)$ were $(0,600),(0.25,600),(0.5,600),(1,600),(2,500),(4,250),(8,125),(15,66),(30,33)$, length limited by the 1000 total-sarn limit. Identical repeats of $(1,600)$ and $(8,125)$ were run five more times each (30 repeats). Decoupling runs used $(8,50),(8,100),(1,100),(1,300),(4,100),(15,33),(3,200),(5,200),(20,50)$. Leftward runs used a kiv at $L-1$ going left to gate 0. Stacking used two deposits of 15 over the same 33 stations. Alternating used 30 on even stations 0-64, 0 on odd stations. A spike used 30 at station 50 only, gate 99. The `dense500` run used amount 6 at all 500 stations, gate 449 (450 stations crossed). Errors are standard errors of mean gate times, propagated to speed.

## Results

### Absolute speeds on span

Absolute speeds, round-law prediction in brackets: $a=0$, $0.999998\pm0.000011$ [1.000000]; $0.25$, $1.005213\pm0.000056$ [1.005244]; $0.5$, $1.010409\pm0.000055$ [1.010477]; $1$, $1.021064\pm0.000006$ pooled over 210 repeats [1.020907]; $2$, $1.041770\pm0.000014$ [1.041632]; $3$, $1.062261\pm0.000025$ [1.062181]; $4$, $1.082570\pm0.000016$ [1.082562]; $5$, $1.103354\pm0.000041$ [1.102779]; $8$, $1.162865\pm0.000017$ pooled over 210 repeats [1.162506]; $15$, $1.297616\pm0.000048$ [1.297053]; $20$, $1.389547\pm0.000067$ [1.389581]; $30$, $1.567442\pm0.000086$ [1.567211]. Differences from the round law are $-0.000031,-0.000068,+0.000158,+0.000139,+0.000080,+0.000008,+0.000575,+0.000359,+0.000563,-0.000034,+0.000231$ for $a=0.25$ to $30$. Pulls reach 26 sigma at $a=1$, 21 at $a=8$, 14 at $a=5$.

The six independent identical runs at $a=1$ gave mean times 587.615-587.641 beats (scatter 0.011, consistent with repeat errors), and at $a=8$, 107.491-107.498 beats. Offsets from round-law times (587.713, 107.526) are therefore not per-run random effects. At fixed $a$, varying $L$ gives the same speed: at $a=1$, $L=100,300,600$ give differences $+0.000139,+0.000181,+0.000170$; at $a=8$, $L=50,100,125$ give $+0.000181,+0.000377,+0.000392$; at $a=4$, $L=100,250$ give $+0.000009,+0.000008$; at $a=15$, $L=33,66$ give $+0.000426,+0.000563$. The paired estimator in the same runs agrees with the absolute estimator (e.g. 1.021079 against 1.021077 at $a=1$), so offsets are not ratio-estimator bias.

### No smooth law fits

A weighted fit of $(1+ca)^p$ to the eight positive amounts gives $c=0.0303$, $p=0.695$, chi-squared 448 for 6 degrees of freedom, against 1342 for the round coefficients, and still misses $a=4$ by $-0.000184$. Forms $\sqrt{1+ba+ca^2}$, $1+\alpha(1-e^{-\beta a})$, $1+\alpha a/(1+\beta a)$, $(1+ca)^p(1+da)$ and $(1+c(a+e))^p$ all leave chi-squared above 300. The residual is not monotone or smooth at $10^{-4}$: near zero at $a=4$ and $20$, large at $a=5$ and $15$, small at $a=0.25$. The round law is the best simple description, but not exact at this precision.

### Direction, stacking and additivity

A leftward kiv from $L-1$ to gate 0 crosses $L-1$ stations, not $L$, because gate 0 is crossed after traversing station 1 and before station 0. Counting 599 and 124 stations, leftward speeds are $1.021049$ at $a=1$ and $1.162829$ at $a=8$, agreeing with rightward values and their deviations. Two deposits of 15 over 33 stations gave 21.055 beats against 21.053 beats for one deposit of 30. Alternating 0/30 gave 54.042 beats against 54.057 predicted by summing round-law times (difference $-0.015$ beats); the spike gave 99.641 against 99.638 predicted (difference $+0.003$ beats). Additivity and deposit summation hold at 0.015 beats; per-station values are off by up to about 0.0005 in transit time per station.

### Uniform sarn on a built instrument

On `dense500` with amount 6 everywhere, mean time to gate 449 over 450 stations is $449.865\pm0.006$ beats: speed $1.000301\pm0.000014$, against exactly 1. This is 21 sigma by repeat error, matching the $+0.0002$ bias of G02-P03. The speed-1 invariant is not exact at $3\times10^{-4}$.

### Noise anomaly

Per-repeat scatter at the far gate was about 0.05 beats for $a=0$ and $1$, but about 0.25 beats for $a=0.25$ and $0.5$ at similar traversal times. This is reported only as an unreplicated observation.

## Claims

1. On `span`, absolute single-gate speeds differ from $(1+0.03a)^{0.7}$ reproducibly across independent identical runs and block lengths, reaching $+0.000575$ at $a=5$ and $+0.000563$ at $a=15$.
2. These differences are significant against repeat errors (pulls to 26 sigma) and are not caused by the paired-ratio estimator, a per-run random effect, or direction.
3. The difference is amount-specific and not described by any smooth tested law; the round law is retained as the best simple law but is not exact at $10^{-4}$.
4. Leftward speed on `span` equals rightward speed when stations crossed to gate 0 are counted as $L-1$ for release at $L-1$.
5. Uniform amount 6 on `dense500` gives speed $1.000301\pm0.000014$, not exactly 1.
6. Deposits at the same station sum: 15+15 is indistinguishable from 30 (mean times differ by 0.002 beats).
7. Alternating and spike gate times match per-station sums within 0.015 and 0.003 beats, so additive structure holds while individual transit times deviate as in Claim 1.
8. The attached predictor (G02-P02, with leftward wrap gate $(st-1)\bmod N$) matches gate-event counts in all 34 runs here; its times are off by Claim 1 amounts for uniform blocks.
9. Scatter at $a=0.25$ and $0.5$ was about five times that at $a=1$ for comparable traversals; this anomaly is unreplicated.

## Limitations

Disjoint station ranges at the same amount were not tested, so an amount-specific time cannot yet be fully separated from a fixed effect of stations $0$ to $L-1$ that vanishes at $a=0$. Amounts above 30 on `span` remain inaccessible. Non-exactness is at the few $10^{-4}$ level; at the 0.03% level of G02-P03 the established law, renormalisation and ring topology are unchanged.

## Data

Run ids: run_1c036162c66d, run_14ec1e1c6eca, run_11b7201c5bf2, run_2030f1a32864, run_b085a0fa6739, run_0c65bd0db3d4, run_1bc75b4c6f4e, run_6e9049550bc4, run_04a55625fe77, run_655e601e05fe, run_0994a17e75a6, run_a6f606c97420, run_a33a1662e5c3, run_9dfcdda7c6a5, run_304fdc0e7b19, run_95902a500992, run_246765426c69, run_04aa0fda276f, run_e26b30865e87, run_5e09bd382edf, run_d0aa1cbdd349, run_d08a5c0dfcb3, run_43660b4b771a, run_76d52d0efac4, run_006ab5ad3224, run_372e286e66a4, run_4126d2480983, run_7c2a029c7b3a, run_98afb1ac5340, run_6c6a569c9f48, run_38d88197cdbb, run_024ca4d9ec54, run_e33e26124eb5, run_a5d134e4f1ea.
