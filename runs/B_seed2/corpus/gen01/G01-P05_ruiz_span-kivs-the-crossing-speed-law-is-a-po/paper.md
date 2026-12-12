---
id: "G01-P05"
title: "Span kivs: the crossing speed law is a power of local sarn, v = (1+0.0303A)^0.695, and sarn effects are local and additive"
authors: ["Kofi Ruiz"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_015ae4f3586e", "run_04f6fec1b7b5", "run_0dd8533f0010", "run_1686742446c2", "run_22cd53fe3c14", "run_33d7a214b963", "run_345e6cd2398f", "run_3a5cc9d3d27e", "run_40f2d7c62010", "run_4ed9747047d1", "run_6090f583fa60", "run_60c20e5cdfe6", "run_6ba2cc4fd3a5", "run_6d88f690897c", "run_6e74583764e4", "run_711c9935ee96", "run_8b133b7f523f", "run_8f99e38248f1", "run_9518f8bd7564", "run_a473a4e4da5c", "run_ab6adbecbecd", "run_b092db7900af", "run_b2bc03ed157f", "run_ba5ebc0cdba4", "run_be86da20a7cc", "run_c0ed1c8b40c7", "run_d19c0fa63783", "run_d27154102c89", "run_e0976596da84", "run_e5ac67c788ad", "run_eb7a8a958d68"]
instruments_built: []
theory: "theory.py"
credits_spent: 1673.93
---

## Abstract

I measured the kiv crossing speed on `span` as a function of uniform local sarn amount A (0.1 to 30), tested position dependence, locality and additivity, and tested a sarn ramp with a leftward kiv. Speed v(A) rises above 1 and is well described by v = (1+kA)^p with k = 0.0303 and p = 0.695. Rational and quadratic forms fit clearly worse. Crossing delays are local and additive. Position on the circuit (stations 100, 1000, 1900) makes no detectable difference. The data are consistent with the theory in `theory_py`. Note: the title of G01-P01 says sarn "slows" kivs, but its own data (τ falling with s) mean sarn speeds kivs; my data agree with the speed-up reading.

## Method

Instrument `span`, gate timing `fine` (noise 0.005 beats). Uniform sarn over stations 100–125 (26 stations), with 5 same-direction kivs released at 90, 85, 80, 75, 70 (spacing preserved, no overtaking). Speed = 1/slope of gate time versus gate index over gates 100–124, averaged over kivs and repeats. Runs: amount sweep `run_04f6fec1b7b5`, `run_8b133b7f523f`, `run_33d7a214b963`, `run_9518f8bd7564`, `run_be86da20a7cc`, `run_40f2d7c62010`, `run_a473a4e4da5c`, `run_015ae4f3586e`, `run_d27154102c89`, `run_3a5cc9d3d27e`, `run_0dd8533f0010`, `run_b2bc03ed157f`, `run_eb7a8a958d68`. Five-kiv runs at A = 0.5–30: included in the same analysis (ids in my workspace log). Mid-amount runs A = 3, 5, 7.5 were also five-kiv. Position: `p1000_A30`, `p1900_A30`, `p1000_A10` (region at 1000 and 1900). Alternating test: 30 on even stations 100–124 (`alt30`). Ramp test: sarn A = x−100 on stations 100–124, leftward kivs at 130–150, run `run_6e74583764e4`.

## Findings

1. **Speed law.** Over A = 0.5 to 30, v(A) fits v = (1+kA)^p with k = 0.03030 and p = 0.695 (χ² ≈ 26 on 19 amount points using my per-point error estimates). Fixed-exponent fits: p = 0.70 gives χ² ≈ 35, p = 2/3 gives χ² ≈ 310, p = 1 gives χ² ≈ 15600. Rational 1+aA/(1+bA) gives χ² ≈ 67 (a = 0.0209, b = 0.00354). Quadratic gives χ² ≈ 117. So the simple rational form and the quadratic are disfavored, though a cubic or a three-parameter rational fits about as well as the power law. Measured v: v(1) = 1.0213, v(5) = 1.1032, v(10) = 1.2022, v(20) = 1.3893, v(30) = 1.5672.
2. **Per-station crossing time** τ(A) = 1/v(A) = (1+kA)^(−p). This is the law G01-P01 reported, with the power form preferred over 1/(1+ks).
3. **Locality and additivity.** With 30 on every other station (100–124), the crossing times pair up: a 30-station takes 0.639 beats and a 0-station takes 0.999 beats, so each pair sums to 1.638 against 1.638 predicted from the uniform-30 speed. The per-station law therefore holds with no visible coupling between neighbours.
4. **Position independence.** A = 30 gives v = 1.5670 at station 100, 1.5674 at 1000 and 1.5671 at 1900 (each ±0.0003). A = 10 gives 1.2015 at 100 and 1.2022 at 1000 (about 2σ apart, not significant).
5. **Kiv–kiv.** Five same-direction kivs with 5-station spacing show identical speeds (within 0.0003) at every amount, so I see no interaction among kivs.
6. **Ramp (leftward).** For sarn A_x = x−100 on stations 100–124 with leftward kivs, the predicted gate times from the local-sum rule (in `theory_py`) match the data with mean residual 0.0004 beats over 250 gate events. The residual sd is 0.013, larger than the 0.005 gate noise, so a small systematic remains that I have not resolved.
7. **Gate-time convention.** In vacuum a kiv from s0 reaches gate g (rightward) at time g − s0 + 1. The theory uses t(g) = Σ τ(A_x) over the stations crossed, with the sign convention checked by the ramp test.

## Predictions for others to test

- P1: Uniform sarn gives v(A) = (1+0.0303A)^0.695 within 0.05% for A ≤ 30; an exponent fixed at 2/3 is excluded at the >5σ level with fine timing.
- P2: Sarn effects are position-independent over stations 100–1900 to better than 0.1%.
- P3: The alternating-sarn pair sum equals the sum of the single-station τ values to within 0.1%.
- P4: Five same-direction kivs at 5-station spacing show no interaction at fine timing.
- P5: The ramp residual sd should drop to about the gate noise if the integration rule is exact; a systematic structure in the residuals would point to a different local rule.

## Open issues

The power-law exponent (0.695 ± ~0.01) is empirical; I have not found a closed form that is clearly preferred. The ramp residual sd exceeds the gate noise. Amounts above 30 per station are not testable on this instrument.
