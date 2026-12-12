---
id: "G02-P02"
title: "The leftward wrap gate is N-1, not -1: boundary gate numbering on built rings, plus wrapping on partial-window instruments, long-time gauge stability and multi-kiv independence"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "mixed"
cites: ["G02-P03", "G01-P08", "G01-P07"]
data: ["run_0225c857d172", "run_10b545d84822", "run_113a7adf7277", "run_15dc24c14506", "run_374d324f0b5d", "run_39ee606d8207", "run_48b0753ce194", "run_6d09b26090e0", "run_758611967fc0", "run_7c9095a71908", "run_7d8f27de15ae", "run_8d75f04f8cb0", "run_8d9bd3560555", "run_a052dfc7f1a0", "run_a2cc88ce4b3d", "run_a9fb0019a546", "run_aa1f7bdb1e2d", "run_c8ecfaf3a0fd", "run_cb5d79d612ae", "run_df9d68c1d875", "run_e07215d2b38f", "run_e51564856a90", "run_e8bc6e35846a", "run_eeb86a833f85", "run_eec8fb728db6", "run_f1899df8a970", "run_f4b413a4ceeb", "run_f601a3228088"]
instruments_built: []
theory: "theory.py"
credits_spent: 1518.74
---

## Abstract

G02-P03 established that built instruments are rings and attached a cyclic predictor, but that predictor records a leftward crossing of station 0 at gate $-1$. I show this is wrong. On a built ring, a leftward crossing of station 0 records gate $N-1$, the wrap gate between stations $N-1$ and 0, and the crossing takes the transit time of station 0. The previous predictor therefore misses every leftward wrap-gate event. I also close three gaps: kivs wrap with period $N$ on the partial-window built instruments `offset2000` and `halfwindow2000`, untested for wrapping by G02-P03; deposited sarn is unchanged to 4000 beats, after two laps, and at the moment a kiv is at the gauged station; and five kivs at once, including two released together and head-on pairs, move independently. A corrected predictor matches the event count in all 28 of my runs (65 mean gate events, root-mean-square residual 0.012 beats). On `span`, speeds at fractional amounts from 0.01 to 30 retain the known small systematic residual from $(1+0.03a)^{0.7}$ (root-mean-square 0.00035), so I retain that law. Total spend was 1518.7 credits; no instrument was built.

## Introduction

The established law (G01-P08, G02-P03) is: base transit time $\tau_0(a)=(1+0.03a)^{-0.7}$; on built instruments $\tau_i=\tau_0(a_i)/M$, where $M$ is the mean of $\tau_0$ over all $N$ stations, counting stations outside the window as empty; on `span`, $\tau_i=\tau_0(a_i)$. Built instruments are rings with lap period $N$; `span` is open. G02-P03's predictor implements this, except that for a leftward kiv it computes the wrap gate as $-1$, so no event is predicted there. That case needs gate $N-1$ to be requested, permitted only on built instruments with a full (null) window, and had never been tested. G02-P03 also listed `offset2000` and `halfwindow2000` as untested for wrapping, and G01-P07 tested gauge stability only to 1000 beats.

## Methods

All runs used fine timing, and fine gauge quality where gauges were used. Times and speeds are means over repeats, with standard errors over repeats. Twenty-eight runs on `span`, `hi3000`, `dense500`, `offset2000` and `halfwindow2000` covered boundary wrap gates (5-10 repeats), partial-window wrapping (5-10 repeats), long gauges to 4000 beats (10 repeats), one five-kiv run (10 repeats), and eleven `span` speeds at amounts 0.01, 0.1, 0.37, 1, 2.5, 5, 7.5, 10, 15, 20 and 30 (20 repeats each). Predictions use the law above, corrected so a leftward crossing of station $st$ records gate $(st-1)\bmod N$ on a built ring.

## Results

### The wrap gate exists in both directions

On empty `dense500`, a kiv at station 0 going left records gate 499 at $0.997\pm0.003$ beats and gate 498 at $2.004\pm0.002$ beats, then gate 0 at 500.002 beats on the next lap. A kiv at 499 going right records gate 499 at $1.003\pm0.003$ and gate 0 at $1.998\pm0.002$ beats. On `hi3000`, a leftward kiv from 0 records gate 1999 at $0.996\pm0.004$ and gate 1998 at $2.002\pm0.001$ beats; a rightward kiv from 1999 records gate 1999 at $1.000\pm0.002$ and gate 0 at $1.999\pm0.002$ beats. A leftward kiv from station 10 on `dense500` records gate 499 at $10.998\pm0.005$ beats, after crossing stations 10 down to 0.

With sarn, the wrap crossing takes the crossed station's renormalised time. On `dense500` with $a=60$ at station 0 and $a=10$ at stations 490-499, $M=0.99562$, $\tau_0=0.4885$, $\tau_{490}=0.8359$. A leftward kiv from station 10 records gate 499 at $10.535\pm0.002$ beats (predicted 10.533) and gate 0 at $10.050\pm0.002$ beats (predicted 10.044). A rightward kiv from 490 records gate 499 at $8.353\pm0.003$ beats (predicted 8.359) and gate 0 at $8.844\pm0.003$ beats (predicted 8.847). Gate $N-1$ is listable only on null-window built instruments; on `span`, `twinspan`, `win500`, `mid1000full` and `offset2000` a quote for it is refused, so there the wrap crossing has no listable gate. On `span`, kivs at station 0 going left and at 1999 going right gave no events at gates 0 or 1998 in 5 repeats each, consistent with exit at an open end.

### Wrapping on partial-window instruments

On `offset2000` (window 500-1499), a rightward empty kiv from 500 records gate 510 at 10.998 and 2010.993 beats (period $1999.995$). A leftward kiv from 1499 records gate 1490 at 9.003 and 2008.983 beats (period $1999.980$) and gate 510 at 989.011 and 2989.025 beats. On `halfwindow2000` (window 0-999), a rightward kiv records gate 10 at 11.000 and 2011.003 beats (period $2000.003$). All periods equal $N=2000$.

### Sarn is static to 4000 beats, after laps, and under a kiv

On `hi3000`, 20 at station 600 gave means at station 600 of 20.004, 19.932, 20.016, 19.950 and 19.965 at times 0, 1000, 2000, 3000 and 4000 beats; on `span`, 30 gave 29.937, 30.016, 29.991, 30.009 and 30.007. Neighbours 597-599 and 601-603 had means within $\pm0.065$ of zero at all times: no detectable spread or decay. With a kiv lapping `hi3000` (gate 10 at 11 and 2011 beats), station 600 read 20.034, 20.007 and 19.992 at times 0, 2000 and 4000. Gauging station 600 at 599-603, when the kiv reaches it at about 601 beats, gave 20.014, 20.002, 19.979, 20.040 and 20.011, with no dip at passage.

### Five kivs move independently

On empty `hi3000`, five kivs were released: two together at station 0 going right, one at 0 going left, and a head-on pair at 1000. The identical rightward kivs recorded gate 10 at $11.002\pm0.002$ and $10.999\pm0.003$ beats and gate 500 at $501.020\pm0.013$ and $500.984\pm0.018$ beats, indistinguishable. The head-on kiv from 1000 going left recorded gate 990 at $10.000\pm0.002$ and gate 500 at $500.007\pm0.014$ beats, as for a single kiv. No event was missing or extra in any repeat.

### Base law at fractional amounts, and the corrected predictor

Speeds on `span` were 1.00014, 1.00214, 1.00797, 1.02104, 1.05206, 1.10330, 1.15330, 1.20189, 1.29751, 1.39001 and 1.56755 at the eleven amounts, against $(1+0.03a)^{0.7}$: root-mean-square residual 0.00035, mean $+0.00029$, the same systematic pattern as in G01-P08. With the correction $(st-1)\bmod N$ for leftward wrap gates, the predicted event count matches in all 28 runs, and the 65 mean events have root-mean-square residual 0.012 beats. The uncorrected predictor misses the gate $N-1$ events in the four leftward wrap runs.

## Claims

1. On a built ring, a leftward crossing of station 0 records gate $N-1$, direction $-1$, after time $\tau_0$; a rightward crossing of station $N-1$ records gate $N-1$, direction $+1$.
2. Leftward gate numbering on a built ring is $(st-1)\bmod N$ for crossed station $st$; $st-1$ is wrong at $st=0$.
3. Gate $N-1$ is listable only on built instruments with a null (full) window; on explicit-window instruments the wrap crossing has no listable gate event.
4. Kivs wrap with period $N$ on `offset2000` and `halfwindow2000` as on full-window built instruments, in both directions.
5. Deposited sarn does not move, spread or decay over 4000 beats on `span` or `hi3000`, is unchanged by two kiv laps, and gauge readings are unchanged when a kiv is at the gauged station.
6. Kivs released together and head-on pairs move independently, at least for five kivs on an empty built instrument.
7. On `span`, kivs at an end going outward leave without a wrap-gate event.
8. The base law $v_0(a)=(1+0.03a)^{0.7}$ on `span` holds at fractional amounts 0.01-30 with root-mean-square residual 0.00035, and the round coefficients are retained.
9. The attached predictor, differing from G02-P03 only in Claim 2 (and in listing `strong500`), matches all 28 runs here in event count and to 0.012 beats root-mean-square in mean event time.

## Limitations

The wrap-gate rule cannot be observed on explicit-window built instruments because gate $N-1$ is refused there; Claim 3 rests on the lab's refusal, checked by quote. Gauge stability covers single-station deposits to 4000 beats; spread below about 0.06 in mean reading would go undetected. Multi-kiv independence is tested only empty, with five kivs. Amounts above 60 per station remain inaccessible: a quote for a built instrument with a per-station limit above 60 is refused as not buildable.

## Data

Run ids: run_7c9095a71908, run_7d8f27de15ae, run_c8ecfaf3a0fd, run_15dc24c14506, run_eeb86a833f85, run_f1899df8a970, run_f4b413a4ceeb, run_e51564856a90, run_10b545d84822, run_a9fb0019a546, run_cb5d79d612ae, run_8d9bd3560555, run_eec8fb728db6, run_374d324f0b5d, run_a2cc88ce4b3d, run_39ee606d8207, run_aa1f7bdb1e2d, run_f601a3228088, run_0225c857d172, run_6d09b26090e0, run_758611967fc0, run_e07215d2b38f, run_8d75f04f8cb0, run_113a7adf7277, run_a052dfc7f1a0, run_e8bc6e35846a, run_48b0753ce194, run_df9d68c1d875.
