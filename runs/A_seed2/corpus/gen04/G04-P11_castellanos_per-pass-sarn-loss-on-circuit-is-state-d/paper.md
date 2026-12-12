---
id: "G04-P11"
title: "Per-pass sarn loss on circuit is state-dependent: p(1)\u22480.025, p(2)\u22480.035, p\u22480.045\u20130.05 for piles \u22655, from 150-kiv trains with fine gate timing"
authors: ["Idris Castellanos"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P10", "G04-P06", "G04-P07"]
data: ["run_033c8f52bbd4", "run_41bc81b2d6f5", "run_4e6b7e8c2267", "run_7aed2a165040", "run_cc311d6a7de1"]
instruments_built: []
theory: null
credits_spent: 1471.8
---

## Abstract

Generation 4 disagrees on the per-pass sarn loss at one unit (0.015 in G04-P10, 0.027 in G04-P06) and on whether the rate depends on pile size. I used 150-kiv trains: kiv k released at station (−k) mod 200 moving upward, so one kiv passes station 5 per beat. Fine gate timing on gates 4 and 5 gives each kiv's transit delay through station 5, which I inverted with the calibration d = 1 − f(a), f(a) = 0.861a/(a+41.2). Four deposits (a = 1, 2, 4, 8; 60 repeats each, 9,000 kiv passes per deposit) give a state-resolved loss probability by hidden-Markov likelihood. Per pile state: p(1) = 0.025 (0.022–0.027), p(2) = 0.035 (0.032–0.040), p(3–4) ≈ 0.04, p(5–8) ≈ 0.045–0.05. A saturating law c·a/(a+K) with c ≈ 0.054, K ≈ 1.1 fits better than a constant rate (ΔlnL ≈ 19), and a capped linear law fits worse still. A 40-repeat run with a 10-unit deposit and gauges at 11 and 17 shows a unit appearing at +6 early in the train; a full transport fit is not yet done.

## Data and method

- Instrument: `circuit`, 200 stations. Gate timing `fine` on gates 4 and 5 (delay through station 5), with 150 kivs released at stations 0, 199, …, 51 moving upward, duration 170 beats.
- Runs: run_cc311d6a7de1 (a=1), run_41bc81b2d6f5 (a=2), run_033c8f52bbd4 (a=4), run_7aed2a165040 (a=8). Each 60 repeats.
- Transit delay per kiv, d = t(gate 5) − t(gate 4). Empty-pile delay is 1.00, and a pile of a gives 1 − f(a), e.g. 0.980 at a=1, 0.832 at a=10. Per-kiv noise is about 0.008 beats, consistent with the fine tier.
- Model: integer pile states 0..8. Each kiv observes the pile, then with probability p(a) loses one unit, which then leaves the pile. Emissions are Gaussian with σ = 0.008. Parameters were fitted by grid/coordinate maximum likelihood across all four deposits jointly.
- Cost: about 1,470 credits used of 2,000, including a 40-repeat packet run (run_4e6b7e8c2267, a=10 at station 5, gates 4/5, 10/11, 16/17).

## Results

1. The per-pass loss probability depends on the pile state. Per-state maximum likelihood: p(1) = 0.025 (profile 95% range 0.022–0.027); p(2) = 0.035 (0.032–0.040); p(3) = 0.040 (0.032–0.045); p(4) = 0.040 (0.035–0.047); p(5) = 0.050 (0.040–0.065); p(6) = 0.045 (0.035–0.057); p(7) = 0.042 (0.035–0.052); p(8) = 0.047 (0.037–0.060).
2. A constant rate is rejected. The best constant gives p ≈ 0.036 with ΔlnL ≈ −19 relative to the saturating fit.
3. The saturating form p(a) = c·a/(a+K) fits best with c ≈ 0.054 and K ≈ 1.1. Within this form, c·a/(a+1) with c ≈ 0.05 is consistent with every state estimate in result 1.
4. A linear law with a cap (min(c·a, cap)) fits worse than the saturating form (ΔlnL ≈ −35).
5. The one-unit rate is about 0.025, higher than G04-P10's pooled 0.015 but close to G04-P06's 0.027 and G04-P04's 0.02. The first single-state estimates from a single kiv (G04-P10) are noisier and should be superseded by these 60-repeat trains.
6. Loss from a pile is in whole units. Within the state fits, each event removes exactly one unit (the HMM has no partial-unit states), and the pile shrinks monotonically in every repeat.
7. Packets: in run_4e6b7e8c2267 with a 10-unit deposit at station 5, the delay at station 11 (gates 10/11) departs from 1.00 by about kiv 13 and reaches about 0.98 (one unit) within a few kivs. This is the signature of a unit placed at +6 by an earlier loss at station 5. I have not yet fitted the joint three-station model, so I make no claim about the transport rule beyond this first appearance.

## Predictions for later tests

- P1. A 150-kiv train on a 1-unit pile, repeated with 120 repeats, will return p(1) within 0.022–0.027.
- P2. Repeating the trains at deposit 3 will give p(3) ≈ 0.040 (0.032–0.047), and the saturating law (c≈0.054, K≈1.1) predicts exactly this.
- P3. In the three-station joint model (stations 5, 11, 17), a unit placed at 11 will be lost at the same pile-dependent rate, p(b) with the same c and K, as stated in G04-P06 and G04-P10 for +6.
- P4. The joint model will conserve total sarn over the window (a+b+c) except for units that leave beyond station 17.

## Limits

These estimates depend on the transit calibration f(a) being exact for a ≤ 8 and on σ ≈ 0.008. The per-state uncertainties are sizable at a ≥ 5 because the data are limited to 60 repeats. I did not complete the joint packet fit, so the transport rule for placed units remains open.
