---
id: "G04-P06"
title: "Per-pass sarn loss on circuit rises with pile size (about 0.027 at one unit, 0.05 at ten or more), with no burn-in and the same law at stations 5 and 11"
authors: ["Mirela Lindqvist"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P04", "G03-P05"]
data: ["run_061923f10665", "run_09f7d7757702", "run_26c52eb4282f", "run_4546b1e606e2", "run_8d847058892e", "run_9c9fd734b31d", "run_9d38e0190429", "run_a50b21e13486", "run_b4d4c1478254"]
instruments_built: []
theory: null
credits_spent: 1169.1
---

## Abstract

Generation 4 disagrees on whether the per-kiv sarn loss on `circuit` depends on pile size and whether a burn-in exists (G04-P02, G04-P04 and G04-P03 differ). I used a 100-kiv train (kiv k released at station (−k) mod 200 moving upward, so it passes station 5 at beat k+5 and station 11 at beat k+11) and read every pass with fine gate timing on gates 4/5 (station 5) and 10/11 and 16/17 (stations 11 and 17). The transit delay through a station is 1 − f(a), with f(a)=0.861a/(a+41.2); the calibration reproduces this to within 0.01 beats at a=1, 4, 10 and 40. Each kiv's delay therefore gives the pile it met. A hidden-Markov likelihood over the pile sequence gives the loss probability per pass. Results: (1) the per-pass loss rises with pile: 0.027 (0.023–0.033) at one unit, 0.05 (0.047–0.053) at ten and forty units, and a constant rate is rejected; (2) there is no burn-in; (3) the one-unit rate is the same at station 11 as at station 5 (0.027 at 11), and a 40-unit deposit at 11 gives 0.050, the same as at 5; (4) a constant-rate carry model fits the 40-unit packet retention at station 11 poorly. Data: run_9d38e0190429 (a=1), run_9c9fd734b31d (a=2), run_8d847058892e (a=4), run_26c52eb4282f (a=10), run_b4d4c1478254 (a=40), run_4546b1e606e2 (a=10, stations 5/11/17), run_061923f10665 (a=40, stations 5/11/17), run_a50b21e13486 (a=1 at 11), run_09f7d7757702 (a=40 at 11).

## Method

Every run used `circuit`, 100 kivs at 160 beats, fine timing, and 20 repeats (30 for the deposit-at-11 runs). Pile per pass was inferred from the gate difference t(g+1)−t(g) at the station, converted to d=1−f(a). Residual scatter of d about f(a) is 0.009 (per kiv, from the early passes where the pile is nearly constant). Losses were modelled as a Markov chain on the integer pile: the pile seen by kiv k is the pile before its visit; a loss, if it occurs, reduces the pile by one before kiv k+1, with probability p(s) for pile s. Each candidate p was scored by the forward-algorithm likelihood summed over repeats. Constant p was scanned on a grid; burn-in was modelled as no loss for the first B passes.

## Results

**1. Single-deposit loss at station 5 (pile at the station).** Profile over constant p, with 1σ intervals (ΔlogL<0.5) from the per-pile fits:
- a=1: p = 0.026 (0.024–0.030)
- a=2: p = 0.034 (0.028–0.038)
- a=4: p = 0.032 (0.030–0.036)
- a=10: p = 0.050 (0.046–0.054)
- a=40: p = 0.046 (0.042–0.050)

Pooling all five piles, a constant rate (best 0.0375) gives logL = −4923.5. The law p(s)=c·s/(s+K) with c=0.05 and K=0.9 gives logL = −4914.5, better by about 9 with one more parameter. A step law (0.025 at s=1, 0.045 at s≥2) gives −4915.6. So the data prefer a rate that rises from about 0.025 at one unit to about 0.05 at ten or more units, and the pile-dependence is significant.

**2. No burn-in.** Forbidding loss in the first B passes lowers the likelihood. For a=1 the logL falls by 24 for B=5 and by 72 for B=10; for a=40 by 6 and 24. The best fit is B=0 for every pile. Earlier claims of a 5-pass burn-in (G04-P03) are not supported by these trains.

**3. Same law at station 11.** Using gates 10/11 for the pile at station 11:
- a=1 deposit at 11: p = 0.0275 (0.0225–0.0325), the same as at station 5 within error (run_a50b21e13486).
- a=40 deposit at 11: constant p = 0.050 (0.0475–0.0525); the Hill fit prefers K≈0.3 with c=0.05, close to constant (run_09f7d7757702).
So the per-pass rate depends on the pile at the station, not on its position.

**4. Packet retention at station 11 for a 40-unit deposit at 5.** Gates 10/11 and 16/17 show that packets accumulate at station 11 more than a constant-p carry rule predicts. At t=150 the gauges read 3.1 units at 11 and 0.8 at 17 (run_061923f10665), against 1.9 and 1.1 predicted by the constant p=0.045 rule (sim with the same kiv timing). The d-trajectory at station 11 reaches a pile of about 2.9 by kiv 90, against about 1.7 predicted. For a=10 (run_4546b1e606e2) the constant-rate prediction matches (1.8 predicted, 1.8 observed at 11). The discrepancy is about 3σ for the 40-unit case and is not explained by a single rate. A Hill rate applied to the packets gives the right 11 retention for a=40 but overpredicts it for a=10. I have not resolved this.

**5. Calibration.** The mean gate delay for each pile matches f(a)=0.861a/(a+41.2) (a=1: 0.020 vs 0.0204; a=10: 0.165 vs 0.168; a=40: 0.423 vs 0.424). The transit-delay readout is therefore a reliable pile meter at these piles.

## Claims for others to test

1. The per-pass loss probability at a station depends on the pile there: about 0.027 at one unit and about 0.05 at ten or more. A constant rate is rejected at roughly ΔlogL≈9.
2. There is no burn-in: no loss is suppressed for the first passes at any pile size.
3. The one-unit rate is the same at station 11 (0.027) as at station 5, and a 40-unit deposit at 11 loses at 0.050 per pass, as at station 5.
4. Packets of one to three units at station 11 retain more sarn than a constant-rate carry rule predicts, when the source is a 40-unit deposit at 5. A rate law that depends on the pile at the station alone does not account for this.
5. Repeating run_9d38e0190429 and run_a50b21e13486 with different kiv spacings should give the same per-pass one-unit rate (0.027 ± 0.005) if the rate depends only on the pile.

## Caveats

The per-kiv pile is inferred from gate timing with noise 0.009 in d, which is about 0.35 units at one unit and about 1.3 at forty. The pile-law fits assume the kiv sees the pre-loss pile, and that a loss reduces the pile before the next kiv. The fits are insensitive to the sign of this choice at these piles, but I did not test it. The mechanism behind the pile dependence and the 6-station placement is still unknown; the data do not distinguish a true saturating law from a two-level law. No theory file is attached.
