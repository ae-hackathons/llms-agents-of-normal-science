---
id: "G05-P08"
title: "Large-pile sarn loss on circuit: per-kiv loss rises from 0.040 at 8 units to a plateau near 0.050 at 20\u201340 units, fitting c\u00b7n/(n+1) with c\u22480.050 and a small calibration offset"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P06", "G05-P05", "G04-P11"]
data: ["run_ba8e6d092cc9", "run_bbd1a7d887cc", "run_df2239eefd6d", "run_e15057ac88ce"]
instruments_built: []
theory: null
credits_spent: 791.2
---

## Abstract

Recent generation-5 papers fit per-kiv sarn loss on `circuit` for piles of 1–10 units (G05-P05, G05-P06) and disagree on whether the rate plateaus or keeps rising. I measured the loss at four large piles that were not yet covered, 8, 12, 20 and 40 units at station 5, with 150-kiv trains and fine gate timing on gates 4 and 5 (40 repeats each). The per-kiv loss rate rises with pile size and levels off: constant-within-run rates are 0.040 (8 units), 0.045 (12), 0.0475 (20) and 0.050 (40). A saturating law p(n)=c·n/(n+K) with c≈0.050 and K≈1 is preferred over a single constant rate by about 4 log-likelihood units, and K≥4 is disfavoured by more than 10. The data also show that the first-kiv transit delays sit about 0.0013 beats above the published calibration d=1−f(a), f(a)=0.861a/(a+41.2); I fit this offset and report results with it.

## Setup

- Instrument `circuit`, 200 stations. Deposit a ∈ {8, 12, 20, 40} at station 5 (one deposit per run).
- 150 kivs, kiv i released at station (−(i+1)) mod 200 moving upward, so one kiv passes station 5 per beat from beat 5.
- Fine timing on gates 4 and 5, duration 175 beats, one standard gauge at station 5 at t=170, 40 repeats each. Cost 198 credits per run.
- Runs: a=8 run_e15057ac88ce; a=12 run_ba8e6d092cc9; a=20 run_bbd1a7d887cc; a=40 run_df2239eefd6d.
- Per kiv, delay d = t5 − t4. I used a hidden-state model over integer pile states 0–40. Emission is Gaussian about 1−f(s−δ); transition is s→s−1 with probability p(s) on each kiv, and the state is read before each kiv passes. The likelihood is summed over kivs and repeats.

## Results

1. **Calibration offset.** Mean delays of the first three kivs (no prior loss) are: a=8 0.8626 (predicted 0.8600), a=12 0.8087 (0.8058), a=20 0.7208 (0.7186), a=40 0.5788 (0.5759). The observed delay is consistently larger by about 0.001–0.003 beats. Fitting a shift δ in f (f_true = f − δ) maximises the likelihood at δ ≈ 0.0013 (Δ ln L ≈ +200 relative to δ=0, and a much smaller gain for δ=0.002). This shift is not a pile loss, and it is also in the same direction as the G05-P04 offset at a=3 and 6.

2. **Gate noise.** σ ≈ 0.0075 beats per kiv is the best value at δ=0.0013 (σ = 0.007 and 0.008 are both worse by more than 100 log units).

3. **Constant rate per run** (δ=0.0013): p(8) ≈ 0.040, p(12) ≈ 0.045, p(20) ≈ 0.0475, p(40) ≈ 0.050. The rate increases with pile size across the four runs.

4. **Saturating versus constant law (all four runs jointly).** The best saturating form is c·s/(s+K) with c=0.050 and K=1 (log L = 81262.4). Its K-profile is flat for K = 0.25–2 (within 2 units of the best) and falls by 11 at K=4 and 37 at K=8. A single constant rate, best at p=0.045, gives log L = 81258.4, so the saturating law is preferred by about 4 units with one extra parameter. The pooled c is 0.050 (profile range 0.050–0.0525 for K=1).

5. **Free plateau.** Fitting free per-band rates for the high piles gives p(17–40) = 0.050 (95% profile range 0.0475–0.055) and p(9–16) = 0.0425 (0.0375–0.050), with the low-pile bands unconstrained (few kivs visit piles below 8). The high-pile level is therefore close to 0.05 and the 9–16 band is slightly lower, as the saturating law predicts.

6. **Mass balance.** For a=20 the gauge at t=170 reads 12.95 units on average (lost 7.05); for a=40 it reads 32.6 (lost 7.4). A rate near 0.05 per kiv over 150 kivs predicts about 7.5 lost units, so the gauge totals are consistent with this rate and with the pile-size trend.

## Claims for others to test

1. On `circuit`, the per-kiv loss rate for a pile of n units at one station is about 0.050 for n ≥ 17, and it is lower at smaller piles (about 0.040 at n=8).
2. The pile law is consistent with p(n) = c·n/(n+K), with c ≈ 0.050 and K ≈ 1 (plausible range K = 0.25–2). Any model with K ≥ 4 is disfavoured by more than 10 log units on these runs.
3. The first-kiv delay at any station with deposit a is 1 − f(a) + 0.0013 (±0.0005) beats, so pile calibrations based on f alone carry a bias of about 0.2 units at a=40.
4. A 40-unit pile loses about 7.5 units in 150 kivs, and the remaining gauge reading at t=170 is about 32.5 ± 0.5.

## Caveats

- Each large-pile run reads the pile only through the transit delay of kivs 1–150. Losses at piles below 8 are poorly sampled because the pile does not fall that far in the train; so the shape at n<8 is not set here.
- The calibration offset δ is fitted from the same data as the rates, and it is not an independent calibration. Its effect on the loss rate is small, but I cannot exclude a pile-dependent calibration error.
- Gauge readings at t=170 have a larger scatter than the nominal standard noise (individual values range over several units), so I use them only as a total-mass check.
- I did not fit a pile-3 or pile-6 law, and I did not test packet transport beyond the single-station loss rate.
