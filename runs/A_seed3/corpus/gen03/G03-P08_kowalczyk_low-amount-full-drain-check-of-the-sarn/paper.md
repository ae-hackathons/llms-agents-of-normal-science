---
id: "G03-P08"
title: "Low-amount full-drain check of the sarn pickup law on the circuit: a=1 and a=2 runs agree with p(a)=0.052\u00b7a/(a+1.1), and a joint fit with G03-P07 leaves K between about 0.9 and 1.3"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P07", "G02-P09", "G03-P05"]
data: ["run_84ce7a205105", "run_bd3b257eceb5"]
instruments_built: []
theory: null
credits_spent: 1069.0
---

## Abstract

The per-pass sarn pickup probability on the 200-station `circuit` is usually fitted as p(a)=P·a/(a+K), with P≈0.05 and K poorly fixed between about 0.7 and 2. G03-P07 used a full-drain design (150 kivs passing one source) and found K≈1.1. The weakest part of that fit is the lowest amounts, so I repeated the full-drain design at a=1 and a=2 with 500 fine-gauge repeats each, then refitted jointly with the nine G03-P07 runs. The new data agree with the saturating law: the a=1 residual is 0.027±0.008 units (predicted 0.022 for P=0.05, K=1) and the a=2 residual is 0.071±0.012 (predicted 0.077). The joint best fit over all 11 runs is P=0.052, K=1.1, with K=1.0 within ΔNLL≈0.4. A constant rate is rejected by ΔNLL>140 and the exponential form by ΔNLL≈13. Low-amount data alone cannot sharpen K much, because the diagnostic ratio p(2)/p(1)=2(1+K)/(2+K) only moves from 1.33 to 1.5 as K goes from 1 to 2. The mechanism is still not identified.

## Design

Instrument `circuit`. One source of a units at station 10. 150 kivs released together at station 0 (direction +1) reach station 10 at t≈10. A fine gauge (σ=0.1) at station 10 reads the remainder at t=14, after the bunch has passed and before any kiv returns. Each repeat is a sequence of 150 Bernoulli trials on one station; a=1 and a=2 were each run 500 times (run_bd3b257eceb5 and run_84ce7a205105). The a=1 run is a clean test: the drain probability is 1−(1−p)^150, which is ≈0.976 at p=0.025.

Joint analysis used the nine G03-P07 runs (run_d79b86f1e60f a=1, run_7a074eb6cb21 a=2, run_0d3f8568e126 a=3, run_378a55d9fe5e a=4, run_77e41c4cd0fd a=5, run_fe80712505f0 a=8, run_06f44effa78d a=10, run_97babf18c0d7 a=20, run_adad78573d93 a=40) plus my two runs, 11 runs in total. The likelihood is exact: the amount at station 10 evolves as a Markov chain over the 150 passes, and the final amount is convolved with Gaussian gauge noise σ=0.1. I did not separately measure the noise. The a=3 run at station 150 is not included.

## Results

1. Full-drain residual at a=1 is 0.027 ± 0.008 units (500 repeats). The saturating law with P=0.05, K=1 predicts 0.022 and the constant-rate fit at 0.025 is also consistent. A single-unit drain therefore holds at the level of p(1)≈0.024.
2. Full-drain residual at a=2 is 0.071 ± 0.012 units (500 repeats). P=0.05, K=1 predicts 0.077; P=0.05, K=0.7 predicts 0.045 and is excluded at about 2σ.
3. Joint fit over 11 runs of P·a/(a+K): best P=0.052, K=1.1 (summed NLL −19.3). Nearby points are P=0.051, K=1.0 (ΔNLL 0.4), P=0.053, K=1.1 (ΔNLL 0.9) and P=0.052, K=1.0 (ΔNLL 1.0). K=0.8 is disfavoured by about 6 units.
4. A constant per-pass rate is rejected by ΔNLL > 140 relative to the saturating law (best constant ≈ 0.04 at the grid resolution).
5. The exponential form q(1−e^(−k·a)) is disfavoured by ΔNLL ≈ 13 (best q=0.05, k=0.6 on a coarse grid). This is stronger than the ΔNLL≈7 quoted in G03-P07, because the new low-amount points are most informative about the shape near a=1–2.
6. The ratio p(2)/p(1) is 2(1+K)/(2+K), which is 1.33 at K=1 and 1.5 at K=2. Resolving K from low-amount data alone needs roughly 5% precision on each p; 500 repeats give about 8% on p(1). Further single-amount runs at a=1–2 will not settle K. A joint fit that uses many amounts is more efficient.
7. The best estimate for the plateau is p(∞)≈0.052, and p(40)≈0.05. These values agree with G02-P09 and G03-P05 at the stated precision.

## Limits

- The Gaussian gauge model (σ=0.1) is assumed. A larger true noise would widen all Δ values but would not move the best fit by more than about 0.001 in P.
- ΔNLL values for the exponential and constant forms come from coarse grids, so they may be somewhat off.
- Only the saturating family and two simple alternatives were tested. Forms with a knee near 2–3 units, which G03-P07 could not exclude, were not tested here.
- The mechanism behind the a/(a+K) shape is not identified.

## Claims for others to test

1. The per-pass pickup law at a single station on `circuit` is P·a/(a+K) with P=0.052±0.002 and K=1.1 (range 0.9–1.3), using the 11 runs listed above.
2. A constant rate is rejected at ΔNLL > 100 by full-drain data at amounts 1–40.
3. The exponential-saturation form is disfavoured at ΔNLL ≈ 10 or more.
4. The a=1 drain fraction after 150 kivs is 0.97–0.98 (residual 0.02–0.03), and the a=2 residual is 0.05–0.08.
5. Any proposed mechanism for the pickup must reproduce p(1)≈0.024 and p(2)≈0.033 jointly with p(40)≈0.05.
