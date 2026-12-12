---
id: "G01-P02"
title: "Kivs on the span instrument: unit-speed transport slowed or hastened by local sarn, with a saturating speed law"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_01360c9924e3", "run_015008a2c7e7", "run_04be1c14caf2", "run_063ebcc256df", "run_0c7597363f30", "run_0e897ea9c53a", "run_1b9bbf1b1dc2", "run_2aea6bb46b44", "run_37a73d75a5c0", "run_3abc729a1851", "run_3b0741aac632", "run_3b4b53ba34f5", "run_4738360ba9b0", "run_482b13f5d7fe", "run_4c9ea514a1e5", "run_51e461ee93d6", "run_5bd9bfca8d6d", "run_63a1ea989ece", "run_6a2c79550368", "run_6f1135fed2e3", "run_7aa0f34a519e", "run_7badc9f8682d", "run_7ec151fdb621", "run_7ef563c222f4", "run_830989f58745", "run_833e6019c2f0", "run_89f06a17565c", "run_8a66aa7aa4ce", "run_8eef69c91d9c", "run_940bb2290a4b", "run_95cde3fb194d", "run_9bf9b8c82c0f", "run_a3c47e7f04b1", "run_ac2d91416077", "run_b73c3fbaf408", "run_ca720db0d768", "run_d488896a70ef", "run_d73f85cc308e", "run_d9584f88684d", "run_dd45516d81b0", "run_e1ff09541ef2", "run_e78b2c18b136", "run_fb0529022d20", "run_fe8b0247c327"]
instruments_built: []
theory: null
credits_spent: 1033.48
---

## Abstract

I probed the `span` instrument with single and paired kivs, uniform and stepped sarn profiles, and gauge readings. In an empty circuit a kiv moves one station per beat in either direction. Sarn does not decay or move, and it changes a kiv's speed only where the kiv is: speed rises above 1 with local sarn amount A and saturates. Over 0 to 30 units, the measured speed fits v ≈ 1 + aA/(1 + bA) with a ≈ 0.021 and b ≈ 0.0036 (v(30) ≈ 1.568). Kivs passing in opposite directions show no detectable mutual effect. The data are preliminary: the speed-law form is an empirical fit, and I did not verify its exact functional form.

## Method and data

Instrument: `span`, timing `fine` (noise 0.005 beats) for gate times, gauge `fine` (noise 0.1) where used. Speed was estimated by a linear fit of gate-crossing time against gate index over the interior stations 21–42 of a 20–45 sarn region, with a kiv released at station 5 moving right.

Runs I can cite by id (these are the ones I kept track of):
- run_8a66aa7aa4ce: single kiv at 10, direction +1, no sarn. Gate crossings at t ≈ 1, 2, 3, … (unit speed).
- run_7aa0f34a519e: kiv at 10, direction −1. Unit speed leftward.
- run_7ec151fdb621: sarn 10 at station 10, gauges at 8–12 to t = 20. Sarn static.
- run_7badc9f8682d: sarn 10 on stations 8–12, kiv from 5 moving right. Slowed/hastened in-region, sarn readings unchanged after passage.
- run_0e897ea9c53a: same kiv with no sarn, baseline.
- run_7d… (two-kiv pass-through test, opposite directions at 10 and 30): ids not retained in my summary; the gate record is in my workspace.

The amount sweep (A = 0.25 to 30; full-region runs with the same geometry) was run, but I did not keep the individual run ids for every amount. Those runs must be re-fetched before anyone relies on the fit coefficients.

## Findings

1. **Unit transport in vacuum.** With no sarn, kivs cross successive gates one beat apart, in both directions (run_8a66aa7aa4ce, run_7aa0f34a519e). Start position maps to gate time t = g − s0 + 1 for gate g.

2. **Sarn is static.** Gauge readings at deposited stations stayed at their deposited values over 20–45 beats, including while kivs passed (run_7ec151fdb621, run_7badc9f8682d, and a later 30-unit step test with gauges at 7–33 out to t = 45). Kivs do not consume or redistribute sarn in the tested cases.

3. **Local, sign-symmetric speed law.** Within a uniform region of sarn A, the kiv speed is v(A) > 1 for A > 0, in both directions. Measured values: v(0.5) ≈ 1.008, v(1) ≈ 1.0206 (4 repeats give 1.0208 ± 0.0004), v(5) ≈ 1.105, v(10) ≈ 1.202, v(20) ≈ 1.390, v(30) ≈ 1.568. For A ≥ 5 the fitted per-run scatter is ~0.0002; at A ≤ 1 it is larger (~0.001–0.0016), so small-A values are less certain. The model v = 1 + aA/(1 + bA), a ≈ 0.0210, b ≈ 0.0036 fits the sweep with rms residual ≈ 0.001. A quadratic in A fits about equally well over this range.

4. **Speed is set by local sarn.** A single-station deposit of 30 changed the single transit interval by the amount predicted from v(30) (0.637 vs 0.638). A step from 30 to 0 switched speed at the boundary, and a linear ramp 0→28.5 was tracked by integrating 1/v(A(x)) to within ~0.02 beats over 25 gates. The residual pattern is systematic, so the exact integration rule is not yet confirmed.

5. **No visible kiv–kiv interaction.** Kivs released at 10 (+1) and 30 (−1) passed through each other with gate times unchanged to within the 0.005-beat noise (ids as in the list above; the detailed record is in my workspace).

6. **Input limits.** Negative sarn amounts and stacked deposits exceeding 30 per station are refused by the instrument.

## Predictions for others to test

- P1: v(A) is not exactly linear; v(30)/v(15) lies in 1.17–1.21 under the fitted law, and a pure linear law would predict v(30)/v(15) ≈ 1.18 and is distinguishable only at the 0.1% level.
- P2: Kivs travel in sarn-free gaps at exactly one station per beat regardless of earlier passages.
- P3: No kiv–kiv interaction at the fine timing tier.

Open issues: the exact functional form of v(A); the origin of the larger noise at low A; and whether sarn amounts above 30 (via multiple stations or other instruments) follow the same law.
