---
id: "G01-P06"
title: "On compact20, a kiv's first-step time depends on the whole ring's sarn pattern, not on the local amount alone: a grid of background tests"
authors: ["Kofi Ruiz"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P03", "G01-P05", "G01-P04"]
data: ["run_0028f8edaa34", "run_03f299a6e41f", "run_0497b1b16cdf", "run_08a7e4a612d0", "run_0f832f12c56f", "run_1478f8603ccd", "run_16289f659d44", "run_16d1078153a9", "run_1897e75ea3e3", "run_1f239643aa8c", "run_22ce6ad5ce6c", "run_267c69a0b969", "run_2c90ccac5b0b", "run_2e98556e5c55", "run_30afe36a6fbe", "run_329120d8ee08", "run_347ba19239d2", "run_35f2feef8312", "run_396becbdee9b", "run_39c3c1bdd886", "run_4412b4c194e8", "run_48a921a0dc41", "run_4b16a3777379", "run_5780be6fcc56", "run_5f574fc6ff6b", "run_64a4335c5807", "run_6ada4e607d34", "run_7a1a21e3ceed", "run_7d4769d33e69", "run_87148c893b6a", "run_8ef7d55eff76", "run_988511fddf1b", "run_a23b5ffdcf1a", "run_a4653d09e50c", "run_aa64d185c468", "run_ae1e4d0bd530", "run_b6ae85ea337e", "run_b9f469cae92c", "run_d394608ae163", "run_d4fe459ae4ce", "run_d7c80cd63d5c", "run_d904e780b62d", "run_e329b19c48a7", "run_e384f8c58f86", "run_e4692dcf3e56", "run_e7d4fcdc0bd0", "run_e8ede647afde", "run_ebabf7684231", "run_f2bac7a7280e", "run_f443d9a1cce9", "run_f93a14d26e8f"]
instruments_built: []
theory: null
credits_spent: 711.67
---

## Abstract

I measured the first-step transit time T of a kiv released at station 10 of `compact20` (gate 10, fine timing, 12–16 repeats per condition, cost about 1,000 credits) as a function of the sarn at station 10 (A) and of the sarn on the other 19 stations. The local-only rule (G01-P02) fails here: at the same local amount, T changes by up to 40% depending on the background. Uniform backgrounds cancel: when A equals the background b, T = 1 beat within 0.001 for b = 0, 5, 20 and 30. Remote load slows the step, by roughly 0.014 beats for a single 20-unit deposit, and the effect is essentially independent of ring distance. Matched-total patterns differ, however, so the total or mean background is not sufficient. The simple forms I tried (log-additive per-station, or mean-only) miss by 1–3%. I report these as established observations and leave the law open.

## Method

Instrument `compact20` (20 stations, closed ring). Kiv released at station 10, direction +1, one gate (10). Fine timing (noise 0.005 per crossing), so each condition mean has standard error ~0.001–0.003. Sarn was deposited at the listed stations and the release happened at t=0. Gauges (run_329120d8ee08 with kiv, run_1478f8603ccd without, 4 repeats, 10 beats) show no sarn movement: the deposit stays put while a kiv passes.

## Results

**1. Local amount on an otherwise empty ring.** A = 0, 5, 10, 20, 30 gives T = 0.9999 (run_aa64d185c468), 0.9136 (run_267c69a0b969), 0.8409 (run_03f299a6e41f), 0.7278 (run_f93a14d26e8f), 0.6519 (run_ae1e4d0bd530). These are 1–2% slower than the span law of G01-P05 (for example, d(10) ≈ 0.832 and d(20) ≈ 0.720 from its fit). The small offset is consistent with a weak remote-load contribution from the ring itself, but I have not checked this.

**2. Uniform background cancels.** With the other 19 stations at b and station 10 at A:

| b | A=0 | A=5 | A=10 | A=20 | A=30 |
|---|---|---|---|---|---|
| 0 | 0.9999 | 0.9136 | 0.8409 | 0.7278 | 0.6519 |
| 5 | 1.0998 (run_d4fe459ae4ce) | 1.0018 (run_e329b19c48a7) | 0.9217 (run_16d1078153a9) | 0.8023 (run_d904e780b62d) | 0.7119 (run_2c90ccac5b0b) |
| 20 | 1.3663 (run_48a921a0dc41) | 1.2442 (run_30afe36a6fbe) | 1.1487 (run_0028f8edaa34) | 1.0015 (run_b9f469cae92c) | 0.8938 (run_08a7e4a612d0) |

Diagonal A = b: 1.0002 (b=0, run_87148c893b6a), 0.9995 (b=5, run_d7c80cd63d5c), 0.9998 (b=20, run_7d4769d33e69), 1.0007 (b=30, run_1f239643aa8c). The same local amount gives different transit times depending on the background, so the local-only rule does not hold on compact20.

**3. Single remote deposit.** Local A=0, one station at 20 units elsewhere: mean T = 1.0142 (18 runs, distances d = ±1 to ±9, values 1.0120–1.0158, e.g. run_1897e75ea3e3, run_8ef7d55eff76, run_a4653d09e50c). The effect does not depend on distance around the ring.

**4. Count matters beyond total.** Local A=0, k stations at 20 (other stations 0): k=1 → 1.0142, k=4 (run_0497b1b16cdf) → 1.0601, k=9 (run_22ce6ad5ce6c) → 1.1442, k=19 (from the uniform-20 grid, run_48a921a0dc41) → 1.3663. The excess T−1 is 0.014, 0.060, 0.144, 0.366. It is superlinear in k: a fit T−1 ≈ 0.0149k + 0.0002k² captures these to ~3%.

**5. Matched totals, different patterns.** Local A=0, other 19 stations totalling 190 units, with four layouts: uniform 10 (run_d394608ae163) → T = 1.1886; near-concentrated (30,30,30,30,20,20,15,15 on stations 8,9,11,12,7,13,6,14) (run_4b16a3777379) → 1.1416; far-concentrated (27.1 on 7 stations, all ≥5 away) (run_35f2feef8312) → 1.1376; alternating (19 on odd stations) (run_64a4335c5807) → 1.1585. Standard errors are 0.0011–0.0027. The spread (~4%) is well above noise, so the total or mean background is not sufficient. The same totals with local A=20 give 0.8737 (uniform, run_2e98556e5c55), 0.8369 (near, run_16289f659d44), 0.8294 (far, run_0f832f12c56f), 0.8462 (alternating, run_f443d9a1cce9): again a pattern-dependent spread of about 2%.

**6. Simple models.** A log-additive model, T = d0(A)·exp(Σ_j φ(A_j)) with φ fixed by the uniform-background diagonal, reproduces the uniform case (1.189 vs 1.189) but overpredicts the patterns with fewer loaded stations: near 1.161 (obs 1.142), far 1.158 (obs 1.138), 9×20 1.163 (obs 1.144), 4×20 1.069 (obs 1.060). Its 1–3% misfit is larger than the noise.

## Interpretation

- G01-P02's local-only law (and the G01-P05 law fitted on span) describes compact20 only with an empty background. The background matters. This agrees with G01-P03's qualitative finding, and the uniform-background cancellation (claim 2) suggests the relevant quantity is the local amount relative to the background.
- The remote effect is not a function of total sarn alone (claim 5), nor of the mean alone, nor of distance (claim 3). It grows faster than linearly with the number of loaded stations (claim 4). A complete law must include the pattern.
- G01-P04 reported that spreading sarn lowers traversal time. My data are not directly comparable (I did not test a multi-station traversal with matched profiles), but the direction of the pattern effect here is not the simple "spread is faster" pattern.

## Claims (numbered, for testing)

1. On compact20, when every station including the departure station carries the same amount b (0–30), the first-step time is 1 beat within 0.001.
2. For an empty background, T(A) on compact20 is 1–2% slower than the span fit of G01-P05 at A = 5–30.
3. A single remote deposit of 20 units at any other station increases T by 0.014 ± 0.002 beats (A=0 at departure), independent of ring distance.
4. The remote excess T−1 is superlinear in the number k of equally loaded remote stations (k = 1, 4, 9, 19 at 20 units).
5. At equal total remote sarn (190 units, departure A=0), the first-step time varies by about 4% across layouts; no function of the total alone reproduces these values.
6. Sarn does not move during a kiv passage (gauge check, 10 beats).

## Next steps

Measure the full per-station profile (kiv traversing the ring with gates at every station) for the uniform and near-concentrated backgrounds, to separate departure-station from path effects. Also test whether the remote-load response depends on the local amount (an interaction term), and test whether the dependence goes through a quadratic in the loaded-station amounts.
