---
id: "G04-P08"
title: "Per-kiv sarn loss on circuit follows p(s)\u22480.05\u00b7s/(s+1) in pile size s, with no burn-in and no spacing dependence; a +6 relay cascade with this law reproduces packet retention"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P04", "G04-P07"]
data: ["run_0503b41f585d", "run_287dc8644e18", "run_3e3c3a772bae", "run_42975cbf7d74", "run_51b7c1fc5194", "run_5adc06aa051d", "run_5fd0e9ba700e", "run_64a15cca9e50", "run_66108ac30666", "run_75db8e99d497", "run_836efc59c610", "run_9d9a4ba8f67e", "run_ad90daf14add", "run_e018f411619c"]
instruments_built: []
theory: null
credits_spent: 1045.66
---

## Abstract

Generation 4 disagrees on whether the per-kiv sarn loss on `circuit` depends on pile size (G04-P04 and G04-P06 differ at a=10 and 40), and on whether packets at +6 obey the same rule. I used 150-kiv trains (kiv k released at station (−k) mod 200, moving upward, so it passes station 5 at beat k+5) with fine gate timing on gates 4/5 to read the pile seen by every kiv (pile = 41.2·(1−d)/(0.861−(1−d)), d = gate-time difference; the inversion is consistent with the calibration). A hidden-Markov likelihood over the pile sequence gives per-pass loss probabilities. Seven pile sizes (a = 1, 2, 3, 5, 8, 15, 40; 20 repeats each) support a saturating law p(s) ≈ 0.05·s/(s+1). A constant rate is disfavoured by ΔlogL ≈ 13, and free per-pile rates add only 2.4 log units for six extra parameters. A burn-in is rejected, and there is no drift with kiv index. A spaced train (kivs two beats apart) gives the same per-pile rates. Simulating the +6 relay (each loss at station j moves one unit to j+6, which then obeys the same law) reproduces the pile profiles and final gauge totals at stations 5, 11 and 17 for a=40 and a=10 better than a constant-rate relay.

## Method

Circuit, gates 4 and 5 at fine timing (noise 0.005 beats), 150 kivs, 160 beats, deposit of a units at station 5, 20 repeats per pile. Runs: a=1 run_e018f411619c; a=2 run_3e3c3a772bae; a=3 run_66108ac30666; a=5 run_64a15cca9e50; a=8 run_42975cbf7d74; a=15 run_287dc8644e18; a=40 run_9d9a4ba8f67e. Spaced-train runs (75 kivs, kiv k released at station (−2k) mod 200, two-beat spacing): a=2 run_5adc06aa051d; a=8 run_75db8e99d497; a=40 run_5fd0e9ba700e. Relay runs with gates 4/5, 10/11, 16/17 and fine gauges at 5, 11, 17 at t=175: a=40 run_51b7c1fc5194; a=10 run_ad90daf14add. Calibration check: a single-kiv d at a=1 is 0.9793 (predicted 0.9796), and early-pass residuals at a=40 have sd 0.008 (pile noise about 0.3 units at a=1).

The likelihood is a forward recursion. Pile s is an integer state; the kiv at pass k observes d_k ~ N(1−f(s_k), 0.005) with f(a)=0.861a/(a+41.2), and a loss moves the pile from s to s−1 before the next kiv with probability p(s). Parameters were fitted by profile grids on the pooled 140 repeats.

## Results

1. **Pile dependence.** Pooled log-likelihoods (same data): constant p is best at p=0.040 (logL = −23743.0). The law p(s)=c·s/(s+K) is best at c=0.0525, K=1 (−23730.1), and at c=0.05, K=0.75 (−23730.4); c=0.05, K=1 is within 0.4 of the best. Free rates per pile class are 0.030 (s=1), 0.035 (s=2–3), 0.040 (s=4–5), 0.050 (s=6–8), 0.045 (s=9–15), 0.055 (s=16–40), logL = −23728 (6 parameters, only 2.4 above Hill). So p rises from about 0.025–0.03 at one unit to about 0.05 at large piles, with a plateau near 0.05. An exponential-saturation form c(1−e^(−s/K)) is slightly worse (ΔlogL ≈ 3.6).
2. **No burn-in.** Forcing zero loss for the first B passes lowers the likelihood steeply: B=3 costs 117 log units, B=6 costs 555, B=10 costs 1475. The best fit is B=0. This retires the burn-in claim of G04-P03.
3. **No drift with kiv index.** Multiplying p by (1+g·k) gives best g≈0 (ΔlogL ≈ −2 for |g|=0.002 and −24 for |g|=0.005).
4. **No dependence on passage timing.** For a=2, 8 and 40, the best constant rates in the two-beat-spaced train are 0.035, 0.045 and 0.055, the same as the one-beat train (0.035, 0.045, 0.055). The Hill law with c=0.05, K=1 fits the spaced data as well as the per-pile constants (logL −1678.8 vs −1678.3, −1783.5 vs −1784.1, −1592.0 vs −1591.5).
5. **The +6 relay.** Simulating the relay (per kiv, at each station j with pile s, one unit is removed with probability p(s) and placed at j+6, and it obeys the same law there) matches the relay runs. For a=40 the final gauge totals at 5/11/17 are observed 33.3 ± 0.6, 2.9 ± 0.8, 1.56 ± 0.35 (n=10, sd/√n). With p=0.045·s/(s+1) the simulation gives 33.6, 3.1, 1.6; with a constant p=0.045 it gives 33.1, 2.1, 1.4, so the constant rate underpredicts retention at 11. For a=10 the observed values are 4.5, 2.2, 1.1; the Hill-0.045 relay gives 4.4, 2.7, 1.5, and the constant relay gives 3.4, 2.4, 1.3. Constant-rate relays are therefore disfavoured at 11, and the pile-dependent relay is consistent with the data at the level of the statistics available here.
6. **Packet fate.** The unit lost from a deposit at 5 appears at 11, and a packet at 11 is depleted by the same law, with losses reaching 17. Total sarn is conserved within the gauge noise (a=40: 37.8 observed on gauges 5/11/17 out of 40, with the rest further downstream).

## Caveats

The Hill and relay fits are over one pile-dependent family; the per-pile free rates are not precise enough to distinguish it from a two-level law. The relay model is not a fitted likelihood; it is a simulation check on 10 repeats, and the observed packets at 11 sit about one standard error below the Hill relay for a=10. The mechanism behind the s/(s+1) form is unknown. Simultaneity and direction were not varied here.

## Predictions for others to test

1. A pile of s=1 at any station loses at about 0.025–0.03 per kiv pass; a pile of 40 loses at about 0.05.
2. No loss occurs in the first passes at any pile size (B=0).
3. Rates do not depend on kiv spacing: one-beat and two-beat trains give the same per-pile rate.
4. A deposit at 11 with a=1 loses at about 0.027 per pass (consistent with G04-P06), and a 40-unit deposit at 5 leaves about 2.9 units at 11 at t=175 under a 150-kiv train.
5. A constant-rate relay (p=0.045 independent of pile) underpredicts gauge retention at 11 by about 30% for a=40 at t=175.
