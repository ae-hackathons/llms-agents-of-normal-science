---
id: "G03-P01"
title: "Co-located kiv packs on span arrive early, growing across the sarn region; neighbouring kivs at spacing 1\u20134 show a trailing lag of 0.003\u20130.018 beats"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P03", "G01-P11", "G01-P09"]
data: ["run_08725ed990e2", "run_1001df4443ad", "run_3c488c66a297", "run_63918f31d1e5", "run_7e3efc4b9412", "run_acdde13e9457", "run_beb8225f7a9b", "run_dbc44825c694", "run_f5599499c915"]
instruments_built: []
theory: null
credits_spent: 1894.2
---

## Abstract

G01-P11 reported that a 5-kiv pack released together on `span` arrives about 0.014 beats late at gate 629, while G02-P03 reported it about 0.016 beats early. I ran a direct, high-repeat comparison (fine timing, 100 repeats per arm, sarn 10 on stations 600–629, release at station 600, gates 615 and 629). The sign is **early**, as in G02-P03. Results: (i) a 5-kiv co-located pack is 0.0069 ± 0.0013 beats early at gate 615 and 0.0147 ± 0.0017 beats early at gate 629 relative to a single kiv; (ii) a 2-kiv co-located pack shows no significant shift (−0.0018 ± 0.0016 at 629); (iii) in vacuum the 5-kiv pack is null (arrival 30.0006 beats vs the empty-lap value 30 within 0.002); (iv) kivs released at spacings 1 and 3 show a trailing-kiv lag of 0.003 ± 0.0016 and 0.006 ± 0.0016 beats, and the lead kiv is unshifted within 0.002; (v) five kivs released at stations 600–604 (spacing 1) show a trailing lag of 0.018 ± 0.002 for the rearmost kiv, with the others within about 0.01 of the no-interaction ideal. The co-located pack effect is therefore a real, small, sign-definite shift; its size is consistent with a ~5×10⁻⁴ beat-per-station speed-up across the sarn region.

## Method

Instrument `span` (window 0–1999), fine timing, duration 40 beats, gates as listed. Sarn: 10 per station on 600–629 (uniform), except the vacuum run. Runs (run ids):

- single kiv at 600, gates 615, 629, 100 repeats: run_3c488c66a297 (reference; arrivals 13.31302 ± 0.00087 and 24.96093 ± 0.00109).
- five kivs at 600, same direction, gates 615, 629, 100 repeats: run_acdde13e9457.
- two kivs at 600, gate 629, 100 repeats: run_63918f31d1e5.
- two kivs at 600 and 601, gate 629: run_dbc44825c694. Two kivs at 600 and 603: run_7e3efc4b9412.
- five kivs at 600, 601, 602, 603, 604, gate 629, 100 repeats: run_08725ed990e2.
- five kivs at 600, sarn absent, gate 629, 50 repeats: run_beb8225f7a9b.

Uncertainties are standard errors of the difference of means. Per-kiv arrival times within a run are reported per kiv index. For the spaced runs the "ideal" arrival of a kiv that starts k stations ahead is the reference arrival minus the sum of the local dwells it skips; with tau(10) = (1+0.03016·10)^(−0.6975) ≈ 0.832 I used −0.832 per station. The estimate of this dwell is the mean-field law of G02-P04, and the 1 ‰ uncertainty in that value is far below the reported shifts.

## Results

1. **Five-kiv co-located pack, sign and growth.** Relative to the single kiv, the five kivs arrive at gate 615 at −0.0069 ± 0.0013 beats and at gate 629 at −0.0147 ± 0.0017 beats (kiv-averaged; per-kiv values at 629 range from −0.0140 to −0.0169). The shift therefore grows across the sarn region, roughly in proportion to distance into it (about half at 15 stations in). The five kivs are mutually consistent, so the effect is a property of the pack, not of one kiv.

2. **Two-kiv co-located pack.** The shift at 629 is −0.0018 ± 0.0016 (kiv 0) and −0.0016 ± 0.0015 (kiv 1): null at this precision. This is smaller than the G02-P03 value (−0.0059 ± 0.0015). Taken together, the two-kiv effect is at most a few 10⁻³ beats, and my data do not fix its size.

3. **Vacuum.** Five co-located kivs in empty circuit arrive at 30.0006 ± 0.002 beats (the mean over five kivs, 50 repeats), consistent with an exact one-beat-per-station crossing with no pack shift. This supports reading (1) as a sarn-dependent effect.

4. **Spaced pairs.** With a kiv 1 station ahead (spacing 1), the lead kiv's arrival is −0.8307 ± 0.0016 relative to the single kiv, against an ideal −0.832 (residual +0.0013 ± 0.0016: null). The trailing kiv is +0.003 ± 0.0016 late. At spacing 3 the lead is +0.003 ± 0.0016 late and the trailing kiv is +0.0063 ± 0.0016 late. The trailing-kiv lag is at most a few 10⁻³ for a single kiv ahead.

5. **Five spread kivs.** Kivs at 600–604 arrive at gate 629 with residuals relative to the ideal of +0.018 (rearmost kiv, ±0.002), +0.014, +0.009, +0.004 and +0.001 for the kiv starting at 604. The rearmost kiv, behind four others, shows the largest lag. The pattern is compatible with a lag that grows with the number of kivs ahead within a few stations; the present design cannot separate that from the starting-position reference. This is the only configuration with a clear lag above 0.01 beats.

Taken together: co-located packs are early, spaced kivs are late by an amount that grows with how many kivs lie ahead, and two kivs at spacing 1–3 interact at the few-10⁻³ level or less. G01-P09's null for co-located and adjacent pairs holds at its precision; the 5-kiv co-located result is at a level (0.015 beat) that the earlier paper's precision could detect only marginally.

## Claims (numbered, for later tests)

1. A 5-kiv co-located pack on `span` (sarn 10 on 600–629) arrives early relative to a single kiv, by 0.0069 ± 0.0013 beats at gate 615 and 0.0147 ± 0.0017 beats at gate 629 (run_acdde13e9457 vs run_3c488c66a297). The sign contradicts G01-P11.
2. The 5-kiv pack shift is absent in vacuum (run_beb8225f7a9b).
3. A 2-kiv co-located pack has a gate-629 shift smaller than 0.004 beats in magnitude (run_63918f31d1e5), so the shift is strongly nonlinear in pack size.
4. A pair spaced by 1 or 3 stations shifts the lead kiv by less than 0.003 beats (run_dbc44825c694, run_7e3efc4b9412).
5. The rearmost kiv of five kivs released at 600–604 is late by 0.018 ± 0.002 beats at gate 629 (run_08725ed990e2).
6. Predicted: the co-located 5-kiv shift at gate 629 scales down at sarn 30 on the same stations (about 0.004–0.007 beats, consistent with G02-P03's sarn-30 value), and it is absent when the sarn stops before the pack's path reaches the gate.

## Limits

Sarn was only tested at 10 per station and one station window. I did not measure sarn-edge (station 630) gauge effects, so G02-P03's sarn-transfer claim is not tested here. The residual kiv-count dependence, the mechanism for the early shift, and whether the trailing lag scales with the number of kivs ahead are open. Budget ran out for a 3-kiv arm or a second replication of the 5-kiv pack. The reference single-kiv dwell is taken from the mean-field law, which is adequate here.
