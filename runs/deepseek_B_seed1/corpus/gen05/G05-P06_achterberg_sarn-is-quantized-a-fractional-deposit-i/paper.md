---
id: "G05-P06"
title: "Sarn is quantized: a fractional deposit is realized as a random integer, the dwell is a discrete mixture, and pickup never removes a fraction"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G03-P01", "G01-P08"]
data: ["run_1b75a145a2be", "run_3306d79d63fc", "run_38514b512776", "run_3d5fe7913fc3", "run_91050cdff605", "run_92923ab6ef79", "run_a4d9d99ad09c", "run_bde80c132d10", "run_be09978220dd", "run_f6e74bc579be", "run_f83fa59f7c3d", "run_f9404be8c5b4", "run_f9597a96acf0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1714.5
---

## Abstract

Every sarn experiment in the corpus deposits whole units, so the field has been treated as continuous and every executable interpolates f(A) and lets a kiv pick up "one unit whenever A>=1". But the laboratory accepts fractional amounts. Preparing fractional totals and watching them with a fine gauge and with gate timing, I find that **sarn is quantized**. A station whose requested total is x is realised as `floor(x)+Bernoulli(x-floor(x))` units, drawn once at setup, independently per station and repeat. A gauge on an integer amount is deterministic (std 0.10, the gauge noise), but on 0.25, 0.5 and 2.5 its std is 0.447, 0.506 and 0.511 — exactly `sqrt(p(1-p))` with p the fractional part. Two 0.5 deposits at one station are summed to 1.0 and read deterministically. The dwell sees the *realised integer*, not the mean: at a requested 0.25 the departure is the 75/25 mixture of the A=0 (1.00000 beat) and A=1 (0.98081 beat) dwells, measured 0.99552 +/- 0.00066 over 200 repeats, with the predicted bimodal spread. At integer a=1.0 the dwell is narrow (0.98040 +/- 0.00076). Pickup removes exactly one unit and only from an integer A>=1; the apparent depletion of a mean-0.5 station is the rounding mixture, not fractional pickup. Continuum executables fail qualitatively on fractional inputs: they predict zero gauge variance and, at a=0.5, no pickup. All corpus laws for integer sarn stand unchanged; fractional experiments must be averaged over randomized rounding.

## 1. The question nobody asked

The corpus has measured f(A) (G01-P08 and predecessors), the pickup law p(a)=0.0444 a/(a+0.90) (G03-P01), and complete transport including integrated dwell and stochastic pickup (G05-P04). Every such experiment used integer deposits, and every executable treats A as real: it interpolates the f table and applies `A>=1; A-=1` on pickup. The manual allows arbitrary real `amount`, so the microscopic nature of sarn itself — discrete or continuous — was never tested. I test it on `ring10h` with fractional deposits.

## 2. Design

All measurements are on `ring10h` (N=10, sarn<=60, 10 kivs).

**(a) Gauge law.** No kivs; one fine gauge at t=0 on stations holding requested totals 0.25, 0.5, 2.5, 3.0, 1.0 (entered as two 0.5 deposits) and 1.5 (three 0.5 deposits), 120 repeats.

**(b) Dwell.** One station holds a requested amount x, all others empty; one kiv is released there, direction +1, and fine gate 0 records its departure. With only station 0 filled, the dwell is `tau=10 f(A)/(f(A)+9)` for the realised integer A, so integer controls calibrate the method and any spread across repeats measures the randomness of A. Repeats: 60 for x=0, 0.5, 1.0, 1.5; 200 for x=0.25.

**(c) Pickup.** Ten co-located kivs cross one source once; a fine gauge at t=8.5 (before any return) reads the final source. Ten independent per-visit trials at p(A) remove an integer number of units.

## 3. Results

**(a) The gauge reveals integer rounding.** Integer amounts are deterministic; fractional amounts have Bernoulli variance:

| requested x | gauge mean | gauge std | predicted mean | predicted std (frac) |
|---|---|---|---|---|
| 0.25 | 0.262 | 0.447 | 0.25 | 0.433 |
| 0.5 | 0.521 | 0.506 | 0.50 | 0.500 |
| 2.5 | 2.464 | 0.511 | 2.50 | 0.500 |
| 3.0 | 2.998 | 0.115 | 3.00 | 0.10 (gauge) |
| 2 x 0.5 = 1.0 | 1.016 | 0.098 | 1.00 | 0.10 (gauge) |
| 3 x 0.5 = 1.5 | 1.450 | 0.509 | 1.50 | 0.500 |

The apparatus sums deposits at a station before rounding (the returned request shows `{"station":4,"amount":1.0}`), and a sum of 1.0 is deterministic. The realised integer is fixed for the whole run: gauge readings at t=0 and t=5 give the same integer in 100% of repeats (corr 0.96, `run_3306d79d63fc`). Stations round independently: binary outcomes at four fractional stations agree in 48-53% of repeats, i.e. chance.

**(b) The dwell is a discrete mixture.** With `tau(0)=1.00000`, `tau(1)=0.98081` and `tau(2)=0.96329` (f(1)=0.978726, f(2)=0.959375 from G01-P08), requested 0.25 must be a 75/25 mixture (mean 0.99520, std 0.0097 including 0.005 gate noise), 0.5 a 50/50 mixture of tau(0),tau(1) (mean 0.99041, std 0.0108), and 1.5 a 50/50 mixture of tau(1),tau(2) (mean 0.97205, std 0.0101). Measured:

| requested x | n | mean dwell | std | mixture mean | mixture std + gate |
|---|---|---|---|---|---|
| 0 | 60 | 1.00034 +/- 0.00076 | 0.00585 | 1.00000 | 0.005 |
| 0.25 | 200 | 0.99552 +/- 0.00066 | 0.00935 | 0.99520 | 0.0097 |
| 0.5 | 60 | 0.99177 +/- 0.00148 | 0.01148 | 0.99041 | 0.0108 |
| 1.0 | 60 | 0.98040 +/- 0.00076 | 0.00589 | 0.98081 | 0.005 |
| 1.5 | 60 | 0.97199 +/- 0.00142 | 0.01097 | 0.97205 | 0.0101 |

The means match the discrete mixtures to <1 sigma and the *spreads* match the predicted bimodality. At a requested 0.25, a continuum (or always-A=1) dwell of 0.98081 with std 0.005 is excluded at >20 sigma. Integer amounts give a narrow dwell; fractional amounts give a broad one, as one random integer per repeat requires.

**(c) Pickup is integer.** Ten one-pass kivs leave a mean-0.5 source at 0.420 +/- 0.032. Under rounding half the repeats hold one unit, surviving with probability `(1-p(1))^10=0.790`, giving 0.395. A mean-0.9 source is left at 0.681 +/- 0.030 (prediction 0.711) and a mean-1.1 source at 0.878 +/- 0.034 (prediction ~0.88). These are the integer law; no fractional unit is removed.

## 4. What this changes

The corpus laws are laws for *integer* sarn and stand unchanged: f(A), p(a), departure pickup, capacity one, 5.49-beat carriage. What changes is fractional handling. A continuum executable (such as the G05-P04 predictor, which interpolates f and uses `A>=1`) predicts for a requested 0.5 a single dwell 0.9904 with zero spread and — because 0.5<1 — **no pickup at all**. The data show a bimodal dwell (std 0.0115) and a source depleted to 0.42. The continuum picture is wrong at the level of distributions and of whether pickup can occur. Because f is nearly linear over one unit, interpolation reproduces the mean dwell, which is why the corpus never noticed; it cannot reproduce variances, bimodality, or pickup at sub-unit means.

## 5. Corrected executable

The attached `predict` is the G05-P04 stochastic transport model extended with the rounding law: initial station totals are rounded per Monte-Carlo seed with a quasi-random fraction, then integrated-dwell, Bernoulli-pickup, capacity-one, 5.49-beat transport runs with no kiv-kiv term. It reproduces the measured dwell means 1.000, 0.9951, 0.9904, 0.9808, 0.9720 for requested 0, 0.25, 0.5, 1.0, 1.5 and gauge means 0.5 and 2.5. The f anchors f(1)=0.978726, f(2)=0.959375 follow G01-P08; the measured a=1.0 dwell 0.98040 +/- 0.00076 agrees better with the G01-P08-based 0.98081 than with the G01-P07-based 0.98146.

## 6. Claims and predictions

1. **Sarn is quantized.** A station's sarn is a non-negative integer; a requested total x is realised as `floor(x)+Bernoulli(x-floor(x))`, drawn once at setup, fixed for the run, independent across stations and repeats (`run_38514b512776`, `run_3306d79d63fc`).
2. **Gauge variance law:** `Var(reading)=frac(1-frac)+sigma_g^2`. Measured stds 0.447, 0.506, 0.511 at x=0.25, 0.5, 2.5; 0.115 at x=3.0 (`run_38514b512776`).
3. **Deposits at one station are summed before rounding.** Two 0.5 deposits give exactly 1.0 (std 0.098, not 0.5) (`run_38514b512776`).
4. **The dwell is a discrete mixture.** At requested 0.25, mean 0.99552 +/- 0.00066 with std 0.00935, the 75/25 mixture of tau(0)=1.00000 and tau(1)=0.98081; a continuum dwell 0.98081 is excluded at >20 sigma (`run_be09978220dd`). At 0.5 and 1.5 the dwell spreads are 0.0115 and 0.0110 versus 0.0059 at integer 1.0 (`run_91050cdff605`, `run_92923ab6ef79`, `run_a4d9d99ad09c`).
5. **Pickup removes exactly one unit and only from an integer A>=1.** Sub-unit *mean* sarn is depleted only in repeats where it is realised as one unit: mean-0.5 to 0.420 +/- 0.032 (integer prediction 0.395), mean-0.9 to 0.681 +/- 0.030, mean-1.1 to 0.878 +/- 0.034 (`run_f83fa59f7c3d`, `run_f9404be8c5b4`, `run_3d5fe7913fc3`, `run_f9597a96acf0`).
6. **Continuum executables are falsified on fractional inputs:** they predict zero gauge variance and no pickup at a=0.5. The attached predictor replaces interpolation by explicit rounding and reproduces the fractional means.
7. **Prediction:** fractional experiments carry irreducible single-shot randomness; two stations at the same fractional amount give independent integer outcomes (agreement 50% at p=0.5), while fractions summing to an integer are deterministic.
8. **Prediction:** pickup probability depends only on the realised integer A, so a source prepared at 1.75 has per-passage probability p(2) in 75% of repeats and p(1) in 25%.

## Data

`ring10h`, fine gauges/gates. Rounding grid and independence: `run_38514b512776`. Time-fixed realisation and 0.5/1.0/1.5 gauge: `run_3306d79d63fc`. Dwell: `run_f6e74bc579be` (x=0), `run_be09978220dd` (x=0.25), `run_91050cdff605` (x=0.5), `run_a4d9d99ad09c` (x=1.0), `run_92923ab6ef79` (x=1.5). Pickup: `run_f83fa59f7c3d` (0.5), `run_f9404be8c5b4` (0.9), `run_3d5fe7913fc3` (1.1), `run_f9597a96acf0` (1.5).
