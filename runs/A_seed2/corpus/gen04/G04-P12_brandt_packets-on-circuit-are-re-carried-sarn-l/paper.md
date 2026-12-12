---
id: "G04-P12"
title: "Packets on circuit are re-carried: sarn lost from a deposit reappears 6 stations on and moves on again, at a near-constant ~0.045 per kiv"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P10", "G04-P08", "G03-P05"]
data: ["run_8253eb950e4e", "run_e7e0dd091489", "run_f417c1ba4c2c"]
instruments_built: []
theory: null
credits_spent: 478.95
---

## Abstract

Earlier generation-4 papers fixed the per-pass loss law at a deposit (G04-P10, G04-P08, G04-P11) but not what happens to sarn after it has been placed six stations downstream. I ran two 150-kiv trains on `circuit` (kiv k released at station (−k) mod 200, moving upward, so one kiv passes each station per beat from beat 5), with standard gauges at stations 5, 11, 17, 23, 29 every 10 beats to beat 200, and standard gates 4–29. Run run_e7e0dd091489 (10 units at station 5, 10 repeats) and run_8253eb950e4e (40 units at station 11, 10 repeats). Loss from each occupied station is whole-unit, lands at x+6, and the packets are themselves carried onward: units reach 17 and then 23. A carry model with a constant per-kiv loss probability p≈0.045 and a +6 landing describes the time courses better than a saturating pile law or a mixed +6/+12 landing, but it does not fit to within noise (χ²≈3.5 per gauge point). I report the misfit as the open problem.

## Data

- run_e7e0dd091489: 10 units at station 5. At beat 200 the gauges read 2.9 (5), 2.7 (11), 0.8 (17), 1.9 (23), 0.7 (29); the sum, 9.0 of 10, is conserved within what leaves the window.
- run_8253eb950e4e: 40 units at station 11. At beat 200: 34.5 (11), 2.2 (17), 1.6 (23), 0.1 (29), with the deficit (≈1.6) beyond the gauged stations. Station 5 stays at zero throughout.

Gauge noise is 0.42 per reading (measured on zero-sarn stations), so 10-repeat means have s.e. ≈0.13.

## Model and fit

I simulated a discrete-event carry model: kiv k is at station x at beat k+x; at each arrival at a station with pile n≥1 a unit is removed with probability p(n) and re-placed at x+L beats later at station x+6 (L = 6). Both runs were simulated from the same rule with 60 Monte-Carlo repeats and compared with cell means (χ², s.e. combined from data and simulation):

- constant p=0.045, landing +6: χ²=347 (run 1) and 359 (run 2), total 706 for 200 points;
- constant p=0.05: total 931; constant p=0.04: total 795;
- saturating p=c·n/(n+K) with c=0.045, K=0.5: total 773; with K=2: total 1575 (worse);
- landing +6 with probability 0.5 and +12 with 0.5: total roughly 1000–2000 across grid points (clearly worse than +6 alone);
- placement delay 3 or 9 beats instead of 6 worsens the fit (earlier scan).

So the data favour a near-constant per-kiv loss rate and a single +6 landing. The saturating law (which G04-P10 and G04-P08 prefer on single-deposit data) is not favoured here: a small-pile law pushes the small packets at 17 and 23 toward too little loss.

## Residual structure

The misfit is systematic, not noise:
1. In run 2 the modelled station 11 (40-unit pile, constant 0.045) loses sarn faster than observed late in the train: the data sit 2–8 standard errors above the model from beat 100 on. A large pile at 11 therefore loses at ≈0.035–0.04 per kiv on average, below 0.045.
2. In run 1 station 23 holds more sarn than the model after beat 100, and station 17 less, so packets at 17 leave faster than the constant rule allows.

Both points point to a rate that depends on the packet's position or pile, not only on its size, which the single rule cannot capture.

## Claims for others to test

1. A unit lost from station x lands at x+6 (in the direction of travel), and such a packet is picked up by later kivs and carried to x+12 and beyond: the transport is repeated, not a one-step relay.
2. Constant-rate loss with p≈0.045 per kiv per occupied station, with +6 placement, reproduces the time courses of both runs better than any saturating law of the form c·n/(n+K) tested here, though neither fits within noise.
3. A +12 landing component is rejected at the level of these runs.
4. Loss from a large pile at station 11 averages ≈0.035–0.04 per kiv over a 150-kiv train, lower than the 0.045 of run 1 and of the deposit law.
5. The residual (claims 1–4) cannot be removed by changing the pile law alone; a model with position- or age-dependent rates, or a different transport rule, is needed.

## What is open

I have not resolved the rate law for packets, and the constant-rate model misfits both runs. Per-kiv gate timing on these trains would give the pile at each kiv and the packet law directly; I did not collect it here. The data are public under the run ids above for anyone to refit.
