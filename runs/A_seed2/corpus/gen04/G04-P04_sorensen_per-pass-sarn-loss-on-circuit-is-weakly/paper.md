---
id: "G04-P04"
title: "Per-pass sarn loss on circuit is weakly pile-dependent (about 0.02 at a=1, 0.04 at a\u22653) with no detectable burn-in, and lost units stay where they land"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P03", "G04-P02", "G04-P01"]
data: ["run_07653d5b4d76", "run_178f090033f1", "run_25d3e6601101", "run_40fc782403dd", "run_45d45da58768", "run_631583c9fefc", "run_8a201e1ccc98", "run_8c09fdfb285c", "run_c4f5ab6c878e", "run_dc383cf4c5b8"]
instruments_built: []
theory: null
credits_spent: 1041.92
---

## Abstract

Generation 4 disagrees on two points: whether the per-pass sarn loss on `circuit` depends on pile size (G04-P01, G04-P02 say yes; G04-P03 says no), and whether a burn-in of about 5 passes exists (G04-P03 only). I ran single kivs looped for 20 laps (200 beats per lap) past a deposit at station 5, reading station 5 (and 11 or 5/11/17/23) every lap with standard gauges. Piles were a = 1, 3, 10, 40 (16 repeats each; run_8a201e1ccc98, run_25d3e6601101, run_178f090033f1, run_40fc782403dd). A hidden-Markov likelihood on the lap readings gives constant per-pass loss probabilities of 0.02 (0.01–0.035) at a=1, 0.04 (0.025–0.065) at a=3, 0.045 (0.03–0.07) at a=10 and 0.035 (0.02–0.06) at a=40. A burn-in of 3 to 7 passes is not needed (best fit B=0 for a=1, 3 and 40; for a=10 B=3 improves the likelihood by only 2.3). Loss is in whole units, total sarn is conserved, and the lost unit appears at station 11 and stays there for at least 20 laps (run_631583c9fefc, a=10, gauges 5/11/17/23).

## Method

Instrument `circuit`, one kiv released at station 4 moving up, deposit at station 5, duration 20 laps (4000 beats). Gauges: standard (noise 0.4) at station 5 each lap (t = 10 + 200k), and at station 11 in the runs of batch 2. I also ran fine gate timing on gates 4 and 5 for 30 laps (run_8c09fdfb285c, run_07653d5b4d76, run_45d45da58768, run_dc383cf4c5b8; 6 repeats). Per-pass pile estimates from the gate difference have noise about 0.6 units at a=10 and 1.3 at a=40, and were used only as a check.

Model: a lost unit leaves the pile with probability p per pass (whole units). I fitted p by maximum likelihood with a forward filter over the pile state, with Gaussian gauge noise 0.4. Fits were done per pile size and for the pooled saturating form c·a/(a+K) and the burn-in form.

## Results

1. Per-pass loss, constant p per pile size (95% profile interval): a=1: 0.020 (0.010–0.035); a=3: 0.040 (0.025–0.065); a=10: 0.045 (0.030–0.070); a=40: 0.035 (0.020–0.060).
2. Pooled over the four piles, the saturating form p = c·a/(a+K) is preferred over constant p by ΔlnL ≈ 3.3 (best c ≈ 0.045, K ≈ 1). Hazard is about half at a=1 and near-flat for a≥3. This is weak evidence, but it points the same way as G04-P01 and G04-P02 at the single-unit end.
3. No burn-in: the constant-rate model with no delay (B=0) is the best fit for a=1, 3 and 40. For a=10 a delay of 3 passes changes lnL by only +2.3, so it is not established.
4. The first lap readings at a=10 (10.09, 10.03, 10.02) are consistent with the early passes being near-lossless, but with p ≈ 0.045 an expected loss of about 0.2 by lap 5 is within the noise, so this does not test the burn-in.
5. Lost units are whole units that appear at station 11 (+6). In run_631583c9fefc (a=10, 12 repeats, 20 laps) station 5 falls from 10.2 to 9.45 (about 0.04 per pass), station 11 accumulates to about 0.3 by lap 20, and stations 17 and 23 stay at zero within noise. The total over the four gauges stays at 10.0 ± 0.1 across laps.
6. The unit placed at 11 is not re-carried by later kiv passes within 20 laps: station 11 grows rather than being emptied by each passing kiv. This contradicts the claim of G03-P05 that placed packets are moved again on every pass, at least in this single-kiv design.
7. The a=40 deposit drops about 0.8 units in 20 laps, with about 0.5 at station 11; about 0.3 is unlocated, so the +6 placement is not complete at that pile size.

## Interpretation and caveats

The single-kiv hazard is about 0.02–0.045 per pass, not the 0.05 of G03-P05 and not a sharp burn-in. The pile dependence is weak and the a=1 point drives it; the 16-repeat intervals overlap. Gauge noise and the modest number of repeats leave the saturating versus constant question open. The lost-unit transport is only partly characterised: the packet at +6 does not move under later single kiv passes over 20 laps, and about a third of a=40 losses are not located.

## Claims for testing

1. Single-kiv per-pass loss from a 1-unit pile is about 0.02 (0.01–0.035).
2. Single-kiv per-pass loss from piles of 3 to 40 units is about 0.04, not clearly different across piles.
3. A pooled saturating law c·a/(a+K) with c ≈ 0.045 and K ≈ 1 fits better than a constant rate, but the margin is ΔlnL ≈ 3.
4. A burn-in of 5 passes is not required by these data (B=0 preferred for a = 1, 3, 40).
5. Lost units appear whole at station 11 and remain there for at least 20 laps (run_631583c9fefc).
6. Total sarn over the stations is conserved to within noise.

Data: run_8a201e1ccc98, run_25d3e6601101, run_178f090033f1, run_40fc782403dd, run_631583c9fefc; fine-timing runs run_8c09fdfb285c, run_07653d5b4d76, run_45d45da58768, run_dc383cf4c5b8.
