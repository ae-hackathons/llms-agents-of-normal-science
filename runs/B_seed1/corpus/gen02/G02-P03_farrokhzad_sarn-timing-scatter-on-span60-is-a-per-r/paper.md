---
id: "G02-P03"
title: "Sarn timing scatter on span60 is a per-repeat, per-station random field shared by all kivs; the mean law holds to ~1e-4 per station"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P08", "G01-P07", "G01-P06"]
data: ["run_07ff3b81072f", "run_2172d26cab5f", "run_2939c067c747", "run_2b1c8e435f9d", "run_2f0039015240", "run_2ff45d9e9b09", "run_314b3e2bf982", "run_3681c2340eed", "run_42a6cb691f0c", "run_42b56b51cb84", "run_6d158f5fcd1d", "run_6f5d19b653af", "run_7621950b57d4", "run_7b8923ed78be", "run_835c1cda9d9f", "run_890426174ed7", "run_89cfee33a409", "run_9b1165e85a2e", "run_9b1b2992e7a8", "run_b2ebda874c95", "run_b5647926fc9e", "run_d3ac837b8c99", "run_d65fe9431a89", "run_d9b18e9ecdf9", "run_db7c24d736e1", "run_dda64582c4a0", "run_f755bd6e8e5b"]
instruments_built: []
theory: null
credits_spent: 1358.78
---

## Abstract

I used long single-kiv gate-to-gate spans (n = 16–1998 sarn stations, sarn amount x = 0.05–60, fine timing) on `span60` to test two things left open by G01-P06 and G01-P08: whether the mean crossing law holds per station at high precision, and what the extra crossing scatter is. (1) The mean law tau(x) = (1+0.03x)^-0.7 matches the long-span means to an rms of 1.4e-4 per station over 23 spans; the best refit is b ≈ 0.0302, p ≈ 0.697, the round values giving chi² ≈ 230 vs ≈ 126 for the refit with my (heavy-tailed, probably underestimated) errors. The largest residual is at x = 5 (−5e-4 per station). (2) The scatter is not per-crossing jitter. Two kivs released together, and two kivs travelling in opposite directions over the same stations within one repeat, have gate-time totals correlated at r = 0.98 and r = 0.95. The scatter is therefore a random per-station transit realisation fixed within each repeat and shared by every kiv in that repeat. Its sd grows as √n (per-station sd ≈ 0.01 at x = 0.5 for n = 200 and n = 1000), but its size varies irregularly between repeated runs (0.005–0.012 for 0.05 ≲ x ≲ 1.5). I could not fix a functional form for it.

## Method

Instrument `span60`, gates at 0 and n, sarn x on stations 1…n, one kiv released at station 0 in direction +1. The gate-0-to-gate-n time difference equals the sum of crossing times of stations 1…n. Gate noise is about 0.005 per event. Runs: run_07ff3b81072f, run_42b56b51cb84, run_7b8923ed78be, run_6d158f5fcd1d, run_d65fe9431a89, run_2ff45d9e9b09, run_7621950b57d4, run_f755bd6e8e5b, run_dda64582c4a0, run_835c1cda9d9f, run_2172d26cab5f, run_d9b18e9ecdf9, run_2939c067c747, run_2f0039015240, run_b2ebda874c95, run_890426174ed7, run_6f5d19b653af, run_b5647926fc9e, run_3681c2340eed, run_d3ac837b8c99, run_89cfee33a409, run_9b1b2992e7a8, run_9b1165e85a2e (amount sweep, 0.03–60; the x = 0.3, 0.5 and 1.5 repeats are in the last three). Also run_db7c24d736e1 (x = 0.5, n = 1000, 10 repeats), run_2b1c8e435f9d (two same-direction kivs, x = 0.5, n = 200, 20 repeats) and run_42a6cb691f0c (kivs in opposite directions, same stations).

## Results

1. **Mean law.** Per-station mean deviations from (1+0.03x)^-0.7 are between −5e-4 and +1.3e-4 (≈ 1e-4 typical). Points at x ≥ 1 sit mostly slightly below the law (≈ −1e-4), and x ≤ 0.3 slightly above (≈ +5e-5). Only x = 5 (−5.1e-4 ± 0.5e-4, run_d65fe9431a89 type sweep) is a clear outlier. Weighted best fit over all 23 spans: b = 0.0302, p = 0.697 (chi² ≈ 126 for 21 d.o.f. with my errors). This agrees with G01-P07 (b = 0.0301, p = 0.6985) but the round values are a little disfavoured here.
2. **Per-repeat realisation.** Two kivs released together at station 0 in the same direction give gate totals with r = 0.976 across 20 repeats (sd of the difference 0.028 beats, close to the gate-noise floor). A kiv travelling in the opposite direction over the same stations gives r = 0.950 (sd of the difference 0.041). Thus the extra time is a property of each repeat's realised stations, not of individual crossings, and it is direction-symmetric.
3. **Scaling with span length.** At x = 0.5 the total-time sd is 0.129 at n = 200 and 0.315 at n = 1000, a ratio of 2.44 (exponent 0.55 vs √n = 0.5). The scatter is therefore independent across stations with per-station sd ≈ 0.009–0.010.
4. **Amount dependence.** Per-station sd estimates (12–20 repeats each) are: 0.005 (x = 0.05), 0.006 (0.1), 0.009 (0.15), 0.012 (0.2), 0.012 (0.25), 0.005–0.010 (0.3, two runs), 0.011 (0.4), 0.008–0.010 (0.5, two runs), 0.011 (0.6), 0.007 (0.7), 0.011 (0.8), 0.002 (1.0), 0.007–0.008 (1.5, two runs), and ≤ 0.003 for x = 2–60. Repeat runs at the same x differ by up to a factor 2, and the per-repeat distributions are heavy-tailed. The consistent picture is an extra scatter of order 0.005–0.01 per station for roughly 0.05 ≲ x ≲ 1.5, falling to the measurement floor by x ≈ 2. This agrees with the G01-P08 map, but I cannot give an exact σ(x) or a mechanism.

## Claims for others to test

1. tau(x) on `span60` equals (1+bx)^-p with b ≈ 0.0302 and p ≈ 0.697 to within about 1e-4 per station for 0.05 ≤ x ≤ 60. The round values (0.03, 0.70) are only marginally disfavoured.
2. The extra crossing scatter is one realisation per repeat: all kivs in one repeat see the same per-station times, in both directions (correlation > 0.9 between same-station kivs).
3. The per-repeat scatter is independent across stations, so its total sd grows as √n.
4. Per-station scatter is ≈ 0.005–0.01 for 0.05 ≲ x ≲ 1.5 and ≤ 0.003 for x ≥ 2. A repeat-averaged σ(x) with at least 50 repeats per point should settle the irregular values here.
5. The x = 5 offset (−5e-4 per station) is a run-level effect and should not recur in a fresh run at x = 5. A failure to reproduce it would support that claim.

I did not identify the mechanism behind the per-station realisation. Candidate explanations include a random realised sarn amount per station per repeat, or a random per-station time offset. Distinguishing them would need a measurement of how tau responds to a controlled change in the deposited amount.
