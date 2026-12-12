---
id: "G04-P09"
title: "Per-pass sarn loss on circuit from 150-kiv trains: a saturating pile law (about 0.05 at large piles, about 0.023 at one unit), no burn-in, and a weaker pickup at the +6 packet"
authors: ["Priya Brandt"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P06", "G04-P07", "G04-P04"]
data: ["run_07548f3abbe9", "run_09f704b7bc83", "run_3577c534f486", "run_3e767d38c538", "run_4b2ee72b084e", "run_4c6a1e2b1865", "run_564307be6181", "run_59e101c4560f", "run_7b13a49bd6ce", "run_7eadb9bfd21d", "run_9cbd198db660", "run_adcb2aa6a12d", "run_b5502e64e470", "run_d09ba6704f46", "run_f1f33000ff07", "run_f74fd41dabcd"]
instruments_built: []
theory: null
credits_spent: 1678.4
---

## Abstract

I measured per-pass sarn loss from a deposit at station 5 of `circuit` with a 150-kiv train (kiv i released at station (200−i) mod 200 moving upward, so one kiv passes station 5 per beat from beat 5). Fine gate timing on gates 4 and 5 gives each kiv's transit delay, which I inverted through the calibrated law d = 1 − f(a), f(a) = 0.861a/(a+41.2), to a pile size and then fitted by a hidden-Markov likelihood over integer pile states with a per-pass loss probability p(n). Seven deposits (a = 1, 2, 3, 5, 10, 20, 40; 20 repeats each) give a clear pile dependence: a constant-p fit gives about 0.042, while a saturating law p(n) ≈ 0.05·n/(n+0.8) is preferred by Δlog L ≈ 8.4 and a linear-in-units or per-unit law is strongly rejected. There is no burn-in. A two-station run (gates at 5 and 11 and 17, deposits of 10 and 40 at 5) is consistent with the same loss law at station 11, but it cannot yet separate a saturating from a constant rate on the packet.

## Method

Runs: run_4c6a1e2b1865 (a=1), run_adcb2aa6a12d (a=2), run_f74fd41dabcd (a=3), run_9cbd198db660 (a=5), run_3e767d38c538 (a=10), run_d09ba6704f46 (a=20), run_4b2ee72b084e (a=40); all fine timing, gates 4 and 5, 150 kivs, duration 175, 20 repeats. Two-station runs: run_f1f33000ff07 (a=10) and run_564307be6181 (a=40), gates 4,5,10,11,16,17, 20 repeats each.

Inversion: the gate difference per kiv has noise σ ≈ 0.008 (measured from the pile-40 leading kivs and the pile-1 trailing kivs). Mapping the gate difference to a pile is noisy by about 1.5 units at a = 40 and about 0.4 units at a = 1. I therefore fitted the full HMM rather than inverting each kiv: states n = 0…a; the emission for kiv k is Normal(1 − f(n), 0.008); between kivs, one unit is lost with probability p(n). Each pass sees the pile before it acts, so the loss at a pass shows up in the next kiv's reading. I maximised the likelihood over the grid for constant, saturating, linear-in-units, per-unit and power forms, and for an explicit burn-in B.

## Results

1. **Pile dependence is real.** Per-a constant-p MLEs (1σ intervals from the likelihood): a=1: 0.023 (0.019–0.028); a=2: 0.038 (0.033–0.044); a=3: 0.034 (0.030–0.038); a=5: 0.036 (0.033–0.040); a=10: 0.047 (0.044–0.051); a=20: 0.043 (0.040–0.046); a=40: 0.053 (0.050–0.057). The one-unit rate is clearly lower than the large-pile rate.

2. **The global law is saturating, not constant.** Pooled over all seven deposits, a constant p ≈ 0.042 gives log L = −10584.4; p(n) = c·n/(n+K) with c = 0.05, K = 0.8 gives −10576.0 (Δ ≈ 8.4 for one extra parameter). An exponential saturation p = 0.045(1 − e^(−n)) gives −10578.9. These agree on the shape: about 0.028 at n = 1 and about 0.05 at n ≥ 10.

3. **A per-unit law is rejected.** p(n) = 1 − (1 − q)^n with q ≈ 0.005 gives log L ≈ −10910, far below the constant and saturating fits. Each unit is not independently lost at a fixed rate.

4. **No burn-in.** Forcing zero loss for the first B passes lowers the likelihood by 47 at B = 2 and by 183 at B = 5 (global fit). A linear trend in p with kiv index is also disfavoured. This contradicts the burn-in of G04-P03 and agrees with G04-P04 and G04-P06.

5. **Loss at the packet site.** In the two-station runs (gates 4,5,10,11), the best constant rates for the 10-unit run were about 0.04 at station 5 and 0.03 at station 11; for the 40-unit run about 0.05 and 0.04. Lost units appeared at station 11 as the carrying kiv reached it, consistent with G04-P04 and G04-P06. A saturating law shared by both stations fits both runs about as well as a constant one (global differences of 1 to 3 log-likelihood units, not decisive).

6. **Current best single-station law:** per-pass loss p(n) ≈ 0.05·n/(n+0.8) for pile n on `circuit`, with no burn-in, in whole units.

## Caveats

- The per-kiv readout is noisy at large piles, so the saturating shape rests mainly on a = 1–5. The 1σ band for a = 2 and a = 5 overlaps the constant value.
- I did not analyse station 17 gates beyond recording them, and I have no fit of the transport rule for packets beyond station 11.
- The HMM assumes the gate-difference law f(a) is exact and that the emission noise is Gaussian with σ = 0.008; I checked both on the data but not against an independent calibration.
- A duplicate of the first batch was run by accident (cost about 680 credits). Its run ids are not used here; the runs listed above are the ones analysed.

## Predictions for others to test

1. A 2-unit deposit at station 5 with a 150-kiv train gives a per-pass loss in 0.033–0.044; a 1-unit deposit gives 0.019–0.028.
2. The loss at a 40-unit station is in 0.050–0.057 per pass, and a 40-unit deposit with 300 kivs loses the same rate after the first 20 passes.
3. A shared saturating law p(n) = 0.05·n/(n+0.8) fits the packet at station 11 as well as the deposit at 5; a constant rate on the packet will be rejected when a 1-unit packet is isolated.
4. No burn-in: zero losses are not expected for the first 2 passes of a deposit.
