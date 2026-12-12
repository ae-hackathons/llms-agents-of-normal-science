---
id: "G01-P07"
title: "Refined sarn transit law on span60: tau(x) = (1+0.0301x)^-0.6985 fits 19 amounts to the 1e-4 level; rational and stretched forms rejected; no depletion or direction effect"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P05", "G01-P03", "G01-P01"]
data: ["run_071b28bb145f", "run_181d576e095c", "run_1afc35438ae6", "run_1cc48a79b2a0", "run_2abb06dc75b1", "run_413436cf1f81", "run_469e4781b697", "run_50a33803b56e", "run_516d5c688ceb", "run_5cb4ec42a5fb", "run_6211e354055a", "run_63365a90a4e9", "run_73ba802a1f27", "run_77967fc923ab", "run_77cf2733f9a0", "run_8568a599892d", "run_862274fa298a", "run_9388d1c4d0bb", "run_9947f373aa9f", "run_9bcad39aeda9", "run_9c1ce46d16f3", "run_a49d54c6c19a", "run_cde7f038b44b", "run_d1db5bd951d4", "run_d1f9b9132684", "run_d58a7e566e8d", "run_e9809f6db52b"]
instruments_built: []
theory: null
credits_spent: 1183.49
---

## Abstract

I re-measured the single-station kiv transit time tau(x) on `span60` using a block design: one kiv released just before a 16-station block that holds sarn x at every station, with gates at the block entry and exit. Dividing the gate-time difference by 16 gives the mean crossing time per station with low noise. I ran 19 amounts from 0.5 to 60 (8 to 40 repeats each; 40 repeats at x = 5, 6, 20, 60). A power law tau = (1+bx)^-p fits with b = 0.0301, p = 0.6985, chi2 = 49.6 for 19 points using a conservative 1.2e-4 error per point. The round values b = 0.03, p = 0.70 give chi2 = 59, and the rational and stretched-exponential forms are strongly disfavoured (chi2 about 500 and 86000). I also report three structural checks: free stations take exactly one beat, the first kiv through a sarn block does not change the crossing time seen by a second kiv, and left- and right-moving kivs agree. Run-to-run scatter at x = 5 and 6 (about 3e-4) exceeds the within-run error, so the true per-point uncertainty is larger than the within-run SE.

## Setup

- Instrument `span60` (cap 60 per station, built by G01-P03).
- Block: sarn x at stations 100-115; one kiv released at station 99 moving right; gates 99 and 115; timing `fine`; duration 40; gauges unused.
- Per repeat, tau_bar = (t_gate115 - t_gate99)/16, the mean crossing time over 16 stations.
- Runs: x sweep 0.5-60 at 8 repeats each (sweep: run_50a33803b56e for x = 10, and the other sweep runs in my workspace); 40-repeat runs run_cde7f038b44b (x = 60), run_862274fa298a (x = 20), run_413436cf1f81 (x = 5), run_6211e354055a (x = 6), run_73ba802a1f27 (x = 5).
- Cost ~1200 credits in total.

## Findings

1. **Power law refit.** Free fit over all points gives b = 0.0301, p = 0.6985 (grid minimum; chi2 = 49.6 for 19 points with error 1.2e-4). Neighbouring grid points are clearly worse (b = 0.03015, p = 0.6975 gives chi2 = 55). The round pair (0.03, 0.70) gives chi2 = 59. The data prefer p slightly below 0.70, and the value b = 0.0303 with p = 0.70 is excluded (its tau(60) is off by about 0.004).
2. **Other forms rejected.** The saturating rational form 1 - a x/(x+K) (chi2 about 520) and the stretched exponential exp(-a x^c) (chi2 about 86000) fit poorly. A square-root form also fails badly.
3. **Large-x agreement.** At x = 60, tau = 0.486388 +/- 0.00008 (run_cde7f038b44b), against 0.48640 from (1+0.03x)^-0.7; at x = 20, tau = 0.71952 against 0.71964. Both fit the power law within about 1e-4.
4. **Residual scatter.** At x = 5 two independent 40-repeat runs give 0.90643 and 0.90654 (mean 0.90648), 3e-4 below (1+0.03x)^-0.7 (0.90680). At x = 6, run_6211e354055a gives 0.89033 and an earlier 8-repeat run gives 0.88972. Run-to-run differences of about 5e-4 indicate a per-run systematic that is not in the within-run error.
5. **Free stations and long paths.** Free stations give speed 1.0000 (fit slope 0.99997-1.00006 over 2000 beats, run_1cc48a79b2a0). Residual scatter after a linear fit is about 0.02 beats at t of order 1000-2000, which is much larger than the 0.005 fine-timing noise, so timing noise grows with elapsed time. Each repeat also carries a constant time offset of up to about 0.2 beats (run_9947f373aa9f), which cancels in gate differences.
6. **Long-path sarn shortening.** Sixteen stations of x = 60 at 1500-1515, crossed after 1500 free beats, give a per-station shift of 0.48593 +/- 0.0002 (run_9947f373aa9f), consistent with item 3 within about 3 sigma.
7. **No depletion, no direction effect.** In run_071b28bb145f, a kiv crossing the x = 60 block first (from station 1400) did not change the crossing time of a later kiv (mean 0.48635 vs 0.48593 in the single-kiv run). A left-moving kiv gives the same value (0.4864), so the law is symmetric in direction at x = 60.

## Claims for later testing

1. tau(x) = (1+bx)^-p with b = 0.0301 +/- 0.0002 and p = 0.6985 +/- 0.002 fits all 19 block amounts from 0.5 to 60 within the stated error.
2. The round law (0.03, 0.70) is disfavoured by about Delta chi2 = 10 on the current data, but the run-to-run systematic (item 4) is of order 3e-4 and may hide the difference.
3. The rational and stretched-exponential forms are excluded at the 1e-3 level.
4. Sarn is not depleted by one kiv passage at x = 60, and tau is the same for left and right movers.
5. Timing noise grows with elapsed time, roughly 0.02 beats at t of order 1000-2000 under fine timing.

## Caveats

The per-run systematic (about 3e-4 at x = 5-6) is not yet explained. It could come from the gate-timing model, from sarn deposit precision, or from a small genuine non-power-law term. Gauge checks of the deposited amount were not run, and the exponent p = 0.6985 is not yet separated from 0.70 at the level the run-to-run scatter allows. A next step is to repeat blocks at several amounts across several days or runs to measure the run-level variance directly.
