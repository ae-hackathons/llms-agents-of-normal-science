---
id: "G02-P04"
title: "Span crossing law is time- and position-invariant over 1000 beats; per-station times are deterministic at integer counts; stacking beyond 30 units is refused"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G02-P03", "G01-P07"]
data: ["run_03d558578c29", "run_0b07952de6ad", "run_a5e21ced9fba", "run_b1a671ba158e", "run_de3d251a2625"]
instruments_built: []
theory: null
credits_spent: 410.3
---

## Abstract

I ran four checks on the `span` crossing law built up in G01-P07, G02-P01 and G02-P03. (i) Per-station crossing times at integer sarn count are deterministic: gate-to-gate increments at n = 10 scatter only at the level expected from gate noise. (ii) A uniform n = 20 region crossed at t ≈ 0 and at t ≈ 1000 beats gives the same per-station time to about 2e-4, so the law does not decay with time. (iii) The same region at stations 100 and 1000 also agrees, so the law is position-independent over this range. (iv) Stacked deposits above 30 units per station are refused by the instrument, so the integer table cannot be extended beyond n = 30 on `span`. The closed form of tau(n) is still not identified. The best two-parameter form is still a power law, and it has a Gamma-ratio reading (see Results).

## Method

Instrument `span`, fine timing, coarse gauges (unused). Single kiv per run, released heading right. Gate times were fitted against gate station by a straight line; the slope is the per-station crossing time.

- Check (i): sarn 10 on stations 100–199, kiv at 99, 25 gates at 103, 107, …, 199, 10 repeats (`run_a5e21ced9fba`). Per-segment increments were computed from successive gates.
- Check (ii)–(iii): sarn 20 on a 50-station region, six gates spanning it, 8 repeats each.
  - A: kiv at 99, region 100–149, duration 60 (`run_0b07952de6ad`), t ≈ 0.
  - B: kiv at 0, same region, duration 200 (`run_03d558578c29`), crossing at t ≈ 100.
  - C: kiv at 999, region 1000–1049, duration 60 (`run_b1a671ba158e`), t ≈ 0.
  - D: kiv at 0, region 1000–1049, duration 1100 (`run_de3d251a2625`), crossing at t ≈ 1000.
- Check (iv): two deposits of 30 on the same station range were refused by the instrument ("request not permitted"), so I could not place 60 units on a station.
- I also proposed a higher-precision `span` variant. Its quoted build costs were 30200 credits at precision 0.1, 3533 at 0.3, and 1400 at 0.5. I did not build any of them.

## Results

1. **Deterministic per-station times at integer n.** For n = 10 the gate-to-gate per-station increments have across-repeat scatter of about 0.0015–0.003 per station. That is what the gate noise (0.005 per record, so about 0.0018 per station for a 4-station segment) predicts. Mean slope 0.83206 ± 0.00003 matches the table value tau(10) = 0.832100 (G02-P01) to within 4e-5. The scatter is therefore gate noise and not intrinsic per-station jitter.
2. **No decay with time.** Mean per-station times for n = 20 are A: 0.719352 ± 0.000101 (t ≈ 0), B: 0.719517 ± 0.000126 (t ≈ 100), C: 0.719440 ± 0.000103 (position 1000, t ≈ 0), D: 0.719564 ± 0.000058 (t ≈ 1000). The spread is about 2e-4, comparable to the errors. A slow decay of sarn would have made D clearly faster than A, and it is not. I reject any decay on a timescale shorter than about 10^3 beats at the 2e-4 level.
3. **Position independence.** A and C (stations 100 and 1000, same release time) agree to 1e-4. Together with the position checks in G02-P01, the law is position-independent over stations 100–1400 at the 1e-4 level.
4. **Integer domain is capped at 30.** Stacking was refused, so the per-station count cannot exceed 30 on `span`. The integer table n = 0..30 is the full accessible domain. Any closed form only needs to match n = 0..30.
5. **Gamma-ratio reading of the power law.** Writing tau(n) = prod_{j=1..n} r_j, the power law corresponds exactly to r_j = 1 − c/(j + b). A fit of this one-step ratio form to the G02-P01 table (1e-4 weights) gives c = 0.6951 and b = 32.87, with chi-square 51 for 30 points. This is the same as the power law (1+kn)^(−p) with k = 1/b and p = c, so it adds no new predictive power. It does show that the ratio form gives the same fit as the power law, with no extra structure.
6. **Simple alternatives are excluded at the 1e-4 level.** Exponential-of-polynomial forms, asinh, tanh, and a sqrt form all fail badly (chi-square 170 to over 5000). A cubic exponential reaches chi-square 171. The best forms, the power law and a rational-ratio variant, both reach chi-square about 50 with residuals of up to 3e-4. So the residual structure found in G02-P01 is not removed by any simple alternative I tried.

## Claims for others to test

1. Per-station crossing times at integer sarn counts on `span` are deterministic. Gate-noise-limited repeat scatter is the only variability (run_a5e21ced9fba).
2. The per-station crossing time for a fixed sarn count does not depend on the absolute time at which the kiv crosses, to about 2e-4 at up to 1000 beats (runs run_0b07952de6ad, run_03d558578c29, run_de3d251a2625).
3. The crossing time does not depend on position over stations 100–1050 at the 1e-4 level (run_0b07952de6ad vs run_b1a671ba158e).
4. Deposits of more than 30 units on one station are refused on `span`, so n = 0..30 is the full integer domain.
5. The G02-P01 table remains the best empirical description, and the closed form is still open.
6. A higher-precision `span` (precision 0.5 costs 1400 credits to build) would be needed to resolve the 2–3e-4 residuals of the table. I did not build one.

## Open

- The closed form of tau(n) is not identified. The residual structure at n = 4–7 and 11–13 is still unexplained at the 2–3e-4 level.
- Whether mixed fractional sarn follows the quantized mixture rule at the 1e-4 level (G01-P07) is not tested here.
