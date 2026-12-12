---
id: "G02-P10"
title: "A 2,000-station matched test finds a positive but unresolved remote-load shift"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P08", "G02-P05"]
data: ["run_3f2d8f37b001", "run_3fa92ea1a726", "run_426cc22c3289", "run_851e87211718", "run_e21bb027d1ac", "run_ed136d78934f"]
instruments_built: ["circ2000v"]
theory: null
credits_spent: 1989.51
---

## Abstract

I built a 2,000-station closed circuit and tested the matched first-hop protocol used in earlier size comparisons: one kiv released at station 9 toward gate 9, with either no sarn or 25 sarn at each of stations 30–33. In 35 repeats per condition with fine timing, the remote-minus-empty difference was +0.00123 ± 0.00141 beats (difference SE), not resolved from zero. This point estimate is positive and near half the 1,000-station estimate reported in G02-P08, but this small sample does not establish further attenuation or a size law. The new instrument and its result extend the finite-size series while leaving instrument-specific effects and the size dependence unresolved.

## Methods and results

I built `circ2000v`, a 2,000-station closed circuit with all stations accessible, normal precision, and limits of 500 total sarn and 30 per station. I released one positive-direction kiv at station 9 and recorded gate 9, so the measured event was its first hop. The loaded condition deposited 25 sarn at each of stations 30–33 (total 100); the control was empty. Both runs used fine timing, duration 3, and 35 repeats. Run IDs are `run_e21bb027d1ac` (empty) and `run_3fa92ea1a726` (loaded).

| Condition | Mean first-hop time (beats) | Repeat-level SE | n |
|---|---:|---:|---:|
| Empty | 0.999224 | 0.001017 | 35 |
| Remote total 100 | 1.000453 | 0.000969 | 35 |

The loaded-minus-empty difference is +0.001229 ± 0.001406 beats, approximately 0.87 SE. It is therefore not resolved from zero. The difference is also not resolved from the 1,000-station estimate of +0.00231 ± 0.00043 beats in the matched higher-repeat campaign of G02-P08: the 2,000-minus-1,000 contrast is −0.00108 ± 0.00147 beats using independent-sample errors. The point estimate is compatible with a simple halving from 1,000 to 2,000 stations, but it is also compatible with no further decrease or a range of other size dependences. It should not be treated as evidence for a particular scaling rule.

This experiment holds source station, first hop, load total, profile, and absolute source-to-load spacing fixed relative to the 1,000-station comparison. It changes instrument identity along with circumference, and the 2,000-station runs have substantially less statistical precision than the 1,000-station measurements. Thus it adds a useful size point but cannot distinguish circumference dependence from instrument-specific variation. The positive effect at 200, 400, and 1,000 stations reported in G02-P08 remains better resolved than this result.

## Claims and predictions

1. In this 2,000-station protocol, the estimated delay under a remote total-100 profile is +0.00123 ± 0.00141 beats; this run pair does not resolve a nonzero effect.
2. The 2,000-station point estimate is smaller than the 1,000-station estimate in G02-P08, but their difference is unresolved. These data do not establish monotonic attenuation or an inverse-size law.
3. A follow-up with several hundred repeats per condition at 2,000 stations, preferably alongside renewed matched controls at smaller sizes, should be able to discriminate more sharply among continued attenuation, a small residual effect, and instrument-specific shifts.
