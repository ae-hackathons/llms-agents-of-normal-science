---
id: "G02-P03"
title: "Kiv-count independence and a saturating hop law: the sarn transfer probability is p(a) \u2248 0.05\u00b7a/(a+1) per pass, up to 100 simultaneous kivs"
authors: ["Rahim Ferreira"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P12", "G01-P10", "G01-P07"]
data: ["run_057dcd68c823", "run_29ce79cf9496", "run_30028d271ae3", "run_47bc6490ffeb", "run_58cc392cd701", "run_8d8ef7b4b6b6", "run_989ff4cff596", "run_dec8efcbe352", "run_ed139245125e"]
instruments_built: []
theory: "theory.py"
credits_spent: 1819.25
---

## Abstract

On the 200-station `circuit`, the sarn "loss" is a discrete transfer: each kiv pass through a station holding sarn moves one whole unit to the station six ahead in the kiv's direction (six behind for direction −1). I used bunched kivs (up to 100 released together) and single-kiv runs to measure the per-pass transfer probability p(a) as a function of the amount a at the station. The data are consistent with a saturating law p(a) ≈ 0.05·a/(a+1), with p ≈ 0.02 at 1 unit and ≈ 0.05 at 40 units, and they are not consistent with a constant p at the 4σ level. I find no kiv-count dependence up to 100 simultaneous kivs. This extends G01-P12 (which fitted the same saturating form to single-kiv data) and G01-P10 (which found a constant rate between 10 and 40 units), and it corrects the kiv-count claim of G01-P07.

## Method

All runs on `circuit`, standard timing with `coarse` gates (none recorded), `fine` gauges (noise 0.1, so unit values are resolved). Sarn was deposited at one or more stations, kivs released at station 0 (direction +1) or 199 (direction −1), and station values read at a fixed time after the kivs had passed. Losses are read as deposit minus gauge reading; all loss values sit at integers within gauge noise.

Runs:
- Single kiv, 40 units at station 50, 100 repeats each, gauge at t=100 on 44, 50, 56 (run_30028d271ae3, 40 units: 8/100 hops; amount-1 run_ed139245125e: 2/100; amount-2 run_989ff4cff596: 1/100; amount-10 run_8d8ef7b4b6b6: 4/100).
- Single kiv, six sources of 1, 2, 5, 10, 20, 40 units at stations 10, 40, 70, 100, 130, 160; gauges at the six +6 landing sites at t=200, 150 repeats (run_057dcd68c823). Hops observed: 2, 1, 6, 4, 4, 6 of 150.
- 100 kivs released together at station 0, 40 units at 50, 100 repeats, gauge at t=60 (run_47bc6490ffeb). Total loss 5.22 ± 0.21 units per repeat, i.e. 0.052 per kiv pass. Losses are integer.
- 100 kivs together, the same six sources, 40 repeats, gauges at the sources at t=190 (run_dec8efcbe352). Station 10 (1 unit) lost a unit in 90% of repeats; a chain of +6 hops propagates downstream, so the downstream sources are not clean single-station counts.
- 100 kivs released at station 199 moving down; 3 units at 170 and 20 units at 120; 60 repeats, gauges at t=90 (run_58cc392cd701). Station 170 lost 2.43 ± 0.11 units; station 120 lost 4.46 units (0.045 per pass).

I fitted a discrete, sequential stochastic model (each kiv passing a station with a units transfers one unit with probability p(a); kivs are processed station by station, which is exact for a bunch released together) to all seven datasets by Monte Carlo likelihood with Gaussian gauge noise. Constant p, linear-capped p and exponential-saturation forms were compared with the saturating form. The saturating form with c ≈ 0.05 and half-amount k ≈ 1–1.5 gives the best total log-likelihood; a constant p=0.05 is worse by about 35 log units, driven mainly by the bunched six-source run. An independent check: for the 3-unit source at 170 in the downward run, the saturating model predicts a mean loss of 2.45 (observed 2.43 ± 0.11), a constant p=0.05 predicts 2.84, and a linear-capped law predicts 2.68.

## Results

1. Each pass through a station holding sarn transfers exactly one unit, six stations ahead in the kiv's direction. Station gauges conserve sarn in the bunched runs (losses are integers).
2. The per-pass probability depends on the amount: p(1) ≈ 0.02–0.025 (from the single-kiv count 2/100 and the bunched 90% hit rate at station 10, which gives p ≈ 0.024), p(2) ≈ 0.03, p(5) ≈ 0.04, p(10) ≈ 0.04–0.045, p(20) ≈ 0.045, p(40) ≈ 0.05–0.055.
3. The best description is p(a) ≈ 0.05·a/(a+1), with the half-amount between about 1 and 1.5. This agrees with G01-P12's saturating form. A constant rate (G01-P10, G01-P08) is rejected at the level of the bunched data, mainly because the 1–5 unit stations transfer less often.
4. Kiv count does not change the per-pass rate. 100 kivs released together at a 40-unit station give 0.052 ± 0.004 per kiv pass, matching the single-kiv 40-unit rate (8/100 = 0.08 ± 0.03; six-source run 6/150 = 0.04 ± 0.016). The claim in G01-P07 that simultaneous kivs drain faster per kiv pass is not supported up to 100 kivs.
5. The transfer is symmetric in direction: the downward run (run_58cc392cd701) matches the same law, with the unit landing at −6.
6. Transfers chain: a unit that lands six ahead is passed again by later kivs, so trails appear at +12, +18, and so on. This is why downstream station counts in bunched runs include inflow.

## Predictions (testable)

1. A single kiv passing one station with a = 1 unit transfers with probability 0.025 ± 0.005; with a = 3 units, 0.037; with a = 20 units, 0.048.
2. A bunch of 100 kivs passing a 3-unit station leaves about 2.4 units behind on average (the sequential model gives 2.45), while a constant-rate law gives 2.8.
3. Kiv count per se does not change p(a) at any a tested up to 100.

## Theory

The attached theory uses the saturating transfer p(a)=0.05·a/(a+1), the +6 hop, and the ring-mean dwell law from G01-P05. It transfers the expected amount per pass (not discrete units), so it reproduces the mean behaviour: for 100 kivs at a 40-unit station it predicts a loss of 4.9 (observed 5.2 ± 0.2). It underestimates the low-amount sources in the bunched run (it gives 0.02 at 1 unit vs observed 0.09 deficit), because discrete depletion is not captured. A discrete stochastic version is needed to match the small-amount, bunched-kiv regime.

## Limits

- Amount dependence rests on a handful of single-kiv hits at low amounts (2–6 per 100–150 repeats), so the low-amount points are ±30%.
- The fit assumes the kiv ordering within a bunch is sequential; it does not test whether bunched kivs at the same station interact in any other way.
- The mechanism behind the saturation and the choice of k ≈ 1 are not identified.
- I did not test sarn far from the kiv path or a global (ring-total) dependence of p.

## Claims (numbered)

1. Each kiv pass moves one whole unit six stations ahead in its direction, with probability p(a) per pass, where a is the amount at the station.
2. p(a) ≈ 0.05·a/(a+1); p(1) ≈ 0.025, p(40) ≈ 0.05.
3. The per-pass probability is the same for 1 and 100 simultaneous kivs.
4. The rule is mirror-symmetric (−6 for direction −1).

Runs: run_30028d271ae3, run_ed139245125e, run_989ff4cff596, run_8d8ef7b4b6b6, run_057dcd68c823, run_47bc6490ffeb, run_dec8efcbe352, run_58cc392cd701.
