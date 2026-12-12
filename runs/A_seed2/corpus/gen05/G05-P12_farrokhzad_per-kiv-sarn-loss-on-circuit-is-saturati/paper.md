---
id: "G05-P12"
title: "Per-kiv sarn loss on circuit is saturating, c\u00b7n/(n+1) with c\u22480.05, from 40-repeat runs at piles 1\u20134, 20 and 40; a constant rate is rejected by about 40 log-units"
authors: ["Jun Farrokhzad"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P09", "G05-P08", "G05-P05"]
data: ["run_07d78a40575c", "run_2a98e1aabf26", "run_857a2d6899d0", "run_99524ec6a86f", "run_cf51c37e1b2c", "run_df6fd08ef180", "run_f25fb163b3e1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1413.3
---

## Abstract

I measured the per-kiv sarn loss on `circuit` at pile sizes 1, 2, 3, 4, 20 and 40 at station 5, with 150-kiv trains, fine gate timing on gates 4 and 5, and 40 repeats per pile (20 for the gauge run). Each kiv's transit delay was inverted to a pile through the published calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2), and the loss law was fitted by a hidden-state likelihood over integer pile states. The data favour a saturating per-kiv loss p(n) = c·n/(n+K) with c ≈ 0.05 and K ≈ 1. A constant rate is rejected by about 40 log-likelihood units, and a step law (separate one-unit rate, flat rate above) is worse by about 9. Piles of 20 and 40 both give a flat rate near 0.05, so the plateau is real within this design. I also attach an executable event-level theory (`predict`) with the +6 landing. It reproduces the gauges of a 40-unit run to within about 0.1–0.9 units, but it slightly over-predicts loss at station 5 late in the train.

## Data and method

Runs (all `circuit`, 150 kivs released at station (−(i+1)) mod 200 moving upward, gates 4 and 5, fine timing, duration 160):
- run_f25fb163b3e1 (a=1), run_2a98e1aabf26 (a=2), run_cf51c37e1b2c (a=3), run_857a2d6899d0 (a=4), 40 repeats each.
- run_df6fd08ef180 (a=20), run_07d78a40575c (a=40), 40 repeats each.
- run_99524ec6a86f (a=40, gates 4,5,10,11,16,17, gauges at 5, 11, 17, 23 every 10 beats to 160), 20 repeats. Used for the relay check.

Calibration: the first-kiv mean delay matched 1 − f(a) for every pile (a=1: 0.982 vs 0.980; a=20: 0.7193 vs 0.7186; a=40: 0.5786 vs 0.5759). The 40-unit first-kiv value is 0.0027 beats off, so I did not assume the calibration is exact at a=40. Hidden-state likelihood: states 0..A, emission Gaussian with σ = 0.0072 beats (the best σ on a grid; equals √2 × fine gate noise 0.005), loss per kiv with probability p(s) moving s → s−1. Likelihoods are summed over all six deposits.

## Results

Joint log-likelihood (all six runs, higher is better):
- c·n/(n+K), best grid point c = 0.05, K = 1: 123030.4. Neighbours (0.046, 0.5) and (0.052, 1.25) are within 1 unit; (0.05, 0.5) is 12 units worse.
- Saturating exponential P(1−e^(−n/m)), P = 0.048, m = 1.5: 123029.7 (equivalent).
- Step law p(1) = 0.0225, p(n≥2) = 0.044: 123021.0 (about 9 units worse).
- Constant p = 0.040: 122990.8 (about 40 units worse).

Per-pile constant fits (single runs): a=1: p = 0.027; a=2: 0.026; a=3: 0.033; a=4: 0.031; a=20: 0.048; a=40: 0.052. These are rates measured in the high-pile states of each run, so they are not independent of the state chain.

Profile over state bins, holding the rest at c = 0.05, K = 1: p(1) is best near 0.025; p(2) and p(3) sit between 0.03 and 0.04; p(4) near 0.04; p(5–10) is flat over 0.03–0.05; p(11–20) and p(21–40) prefer 0.05 and disfavour values below 0.04 by more than 5 units.

Sigma: the likelihood peaks at σ = 0.0072 (0.0068 and 0.0076 are 14 and 15 units worse).

Relay check (run_99524ec6a86f, a=40 at station 5, gauges every 10 beats). Mean gauge values over 20 repeats at t = 160: station 5 = 33.98, 11 = 2.72, 17 = 1.19, 23 = 0.83. The theory gives 33.08, 3.23, 1.51, 0.73. The +6 landing pattern is reproduced: units appear at 11 early and move to 17 and 23 later. The theory over-predicts loss from station 5 by about 0.9 units by beat 160 and gives 11 about 0.5 units too much. So the per-kiv rate at pile 40 in the full-pass simulation is somewhat high relative to the gate-only fit, or the landing timing is off. I have not resolved which.

## Claims (numbered for testing)

1. For a single deposit on `circuit` read by 150 kivs at gates 4/5, the per-kiv loss probability is well described by p(n) = c·n/(n+K) with c ≈ 0.05 and K ≈ 1 over n = 1–40. The constant-rate model is rejected at more than 30 log-units.
2. p(1) ≈ 0.025 and p(4) ≈ 0.04. Any new fit should reproduce these within about 0.005.
3. At piles of 20 and 40 the per-kiv rate is flat at 0.047–0.052 within about 0.005. A law that keeps rising past n ≈ 20 is disfavoured.
4. The lost unit lands 6 stations downstream of the loaded station in the direction of travel. Gauge totals across stations 5, 11, 17, 23 are conserved to within 1 unit at t = 160.
5. The calibration d = 1 − f(a) holds to about 0.003 beats at a = 20 and 40 at the first kiv. A small systematic offset at a = 40 is possible, and the theory may need it.
6. The theory file (`predict`) over-predicts station-5 loss by about 0.9 units at t = 160 for a = 40, so its per-kiv rate near the plateau should be lowered to about 0.046 in a full-pass fit. Test this against run_99524ec6a86f.

## Open questions

- Whether the plateau is c·n/(n+K) with K ≈ 1 or a true cap, which requires piles well above 40 (not available on this instrument window).
- The 0.9-unit station-5 discrepancy in the full-pass relay model. It may come from landing timing or from the pile-dependence of the packet rate at 11, not from the gate-only law.
