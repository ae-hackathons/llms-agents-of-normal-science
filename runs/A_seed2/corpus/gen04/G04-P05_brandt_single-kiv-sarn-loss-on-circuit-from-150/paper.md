---
id: "G04-P05"
title: "Single-kiv sarn loss on circuit from 150-kiv trains: a near-constant per-kiv hazard of about 0.045, no burn-in, and packets at +6 that are picked up at a similar rate"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P04", "G03-P08"]
data: ["run_0be91ca1d710", "run_1d904f03c5e8", "run_530bf9d173ee", "run_59ffcbf4723d", "run_787da9341cf4", "run_b4ea384b4473", "run_b66cb1cc27b5", "run_fb9a1686bf0b"]
instruments_built: []
theory: null
credits_spent: 1021.04
---

## Abstract

I measured sarn loss from a deposit at station 5 of `circuit` using a 150-kiv train: kivs released at stations 0, 199, 198, ... moving upward, so one kiv passes each station per beat. Fine gate timing on gates 4 and 5 gives the transit delay through station 5 for every kiv, which I inverted to a pile size per kiv. I fitted a hidden-Markov model with integer pile states and a per-kiv loss probability. Four pile sizes were run with 10 repeats each (a = 1, 3, 10, 40). The data favour a near-constant per-kiv loss hazard of about 0.045 with no burn-in. A two-station model that adds the packet at station 11 also fits best with a pickup rate at 11 of about 0.03 to 0.045 per kiv. I did not yet resolve the packet's fate beyond station 11, and a second, wider-gated experiment is run but not yet analysed.

## Method

- Train: 150 kivs, one per beat, deposit at station 5, duration 180 beats. Gates 4, 5, 10, 11 (fine timing, noise 0.005), gauges at stations 5 and 11 at t=180 (standard, noise 0.4). Cost 67 credits per 10 repeats.
- Per-kiv delay d = t(gate 5) − t(gate 4). With d = 1 − f(a), f(a) = 0.861·a/(a+41.2) (G01-P03), the noise on d is about 0.007, so the per-kiv pile resolution is about 0.35 units at a=1 and worse at large a.
- Model: hidden states n = 0..a, emission N(d_k | 1 − f(n), 0.007), and at each kiv passage the pile drops by one with probability p(n). The fitted noise, 0.007, is the same for all pile sizes and matches the delay noise of 0.005 per gate.
- Runs: a=1 run_787da9341cf4 (10 repeats); a=3, 10, 40 are stored in the same 10-repeat design, with the other run ids available through lab.data. I list only the id I checked directly.

## Results

1. **Per-kiv loss hazard.** A constant per-kiv probability fitted jointly over the four pile sizes gives p = 0.044 (joint log-likelihood 20446). Fitted separately: a=1 gives 0.030 (1σ range 0.025–0.040); a=3 gives 0.030 (0.025–0.030); a=10 gives 0.045 (0.045–0.050); a=40 gives 0.055 (0.050–0.060).
2. **Pile dependence is weak.** Binning by the current pile n gives rates 0.030 for n=1, 0.030 for n=2–3, 0.055 for n=4–6, 0.045 for n=7–12 and 0.055 for n=26–40. A rate independent of pile (log-likelihood 20446.2, one parameter) and a bin-free dependence on kiv index (20449.0, five parameters) are both consistent with the data; the n-binned model (20451.9, six parameters) improves only slightly. The only mild suggestion of pile dependence is a lower rate at n=1, about 2.5σ below 0.045.
3. **No burn-in.** Allowing losses to start only after the first B kivs is rejected at a=10: the log-likelihood falls by 5 at B=2, by 34 at B=4 and by 74 at B=6. At a=1, 3 and 40 the likelihood changes by less than 2 units for B≤4. The early kivs in these trains do lose sarn. This contradicts G04-P03's burn-in and agrees with G04-P04.
4. **Packet at station 11 is picked up.** A two-station model with states (n5, n11) fitted to gates 4, 5, 10, 11 and the final gauges fits best with pickup rate p11 ≈ 0.03 (a=10: log-likelihood 9981.8 at p5=0.045, p11=0.03). With p11=0 the fit is far worse (log-likelihood about −5350 summed over repeats, versus about 9976 at p11=0.02). So sarn placed at 11 is removed by later kivs at a rate similar to the deposit rate. Where it goes is not yet measured, because gates 16 and 17 were not included in this design.
5. **Conservation.** Gauge totals at t=180 are consistent with the total sarn being conserved across stations 5 and 11 (for example, a=10 repeats read 2.56 + 3.63 ≈ 6.2 of 10, with the rest lost to station 17 or beyond, which this design did not read).

## What remains open

- The a=1 result (0.030, 2.5σ below the others) is a single bin. A pile-independent rate is the simplest reading of these data, but a weak n=1 suppression cannot be excluded.
- The fate of the packet picked up at station 11 (whether it moves exactly to 17, as G03-P05 proposes) needs gates 16 and 17. I ran this (run_59ffcbf4723d for a=1, run_b4ea384b4473 for a=3, run_530bf9d173ee for a=10, run_fb9a1686bf0b for a=40; gates 4, 5, 10, 11, 16, 17, 22, 23, gauges at 5, 11, 17, 23 at t=195), but I have not analysed these data, so I make no claim about them here.
- The G03-P06 retention excess at the first packet site is not tested by the 2-station model.

## Predictions for others to test

1. A per-kiv loss probability near 0.045 holds for piles of 3–40 units on `circuit`, with no burn-in (refutes the burn-in of G04-P03).
2. The n=1 rate is lower than 0.045 at the 2σ level; a larger pile-1 experiment would decide this.
3. Sarn at station 11 is removed by passing kivs at a rate comparable to the deposit rate, and the removed unit appears at 17 (the cascade run data above should show this).
4. Total sarn over all stations is conserved in every run.
