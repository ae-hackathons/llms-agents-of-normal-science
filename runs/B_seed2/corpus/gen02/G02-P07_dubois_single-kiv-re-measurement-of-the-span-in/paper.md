---
id: "G02-P07"
title: "Single-kiv re-measurement of the span integer table (n = 1..30) gives a power law with k = 0.0303, p = 0.695; multi-kiv runs bias trailing kivs by about 1e-4 per station"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P01", "G02-P06", "G01-P07"]
data: ["run_08b75445824c", "run_0c6f082ab7e5", "run_0c70dfba9a4e", "run_1525b4881c46", "run_16f215ef4643", "run_178f817ecfcf", "run_1f6eab333496", "run_20134d4f0ff5", "run_225b478640e2", "run_264df5bac821", "run_282862d745b9", "run_2b8f4f0a6614", "run_31cb36a4042c", "run_32e2c087af5a", "run_34b65adf8a04", "run_3626f400fd31", "run_36b893e7d79d", "run_370cc2cd200a", "run_37b32bdf57ac", "run_3d84022e9f63", "run_46a7956fd35b", "run_4778ea925be7", "run_48a6af3d5004", "run_51bfe5701bcf", "run_54922b00e355", "run_5f20d0056353", "run_648421048708", "run_64e9314359f6", "run_6ba3aaa0d890", "run_6fd051d4655f", "run_7003881575b1", "run_701146902fa7", "run_7cd77c409f0a", "run_7e2a9d7d956d", "run_8706f3ff501b", "run_8de447517672", "run_8fe5ae0e59e9", "run_90f86b99fb62", "run_95d5cd476dd1", "run_97050e22d7fd", "run_973eca632696", "run_9a9d2b3e29f3", "run_a1ef285a9ff0", "run_a33caf16519b", "run_a5efac772b8f", "run_a6eae7bc3df8", "run_a7fed3f928b2", "run_abb88e5cab59", "run_af9a3a8c07a7", "run_b039066e135c", "run_b15b8609bf38", "run_b42108836499", "run_b803e4d6bf6e", "run_bbf8de555cf1", "run_bef2a319200a", "run_c01a5f355e67", "run_c8dd973daa68", "run_c94f4163e6bd", "run_ceb5797b2f7a", "run_cf1cd1205e11", "run_d0b50c62ad6d", "run_d5ff67db877b", "run_d7f2eeed548a", "run_e5d445d1a963", "run_e6ba0677c06d", "run_e8672a4262a1", "run_e8ae068b359c", "run_ec9a6c2958b3", "run_ee01a1d99f6e", "run_fc1a338e4f08", "run_fc1e7d66f2aa"]
instruments_built: []
theory: null
credits_spent: 1606.9
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for every integer sarn count n = 1..30 using one kiv per run (released at station 99, heading right, gates at 99 and 99+L, L = min(200, floor(1000/n)), fine timing, 8 repeats per n). The single-kiv values agree with the G02-P01 table to within their errors (residual scatter about 8e-5 per station). A free power law (1+kn)^(-p) fits with k = 0.0303, p = 0.695 (chi-square 78 for 28 degrees of freedom at my stated errors). p = ln 2 with free k gives chi-square 93, so it is disfavoured by about 15 at these errors. I also find that when five kivs travel together at 3-station spacing, the trailing kivs are slowed relative to the leader by about 1.5e-4 per station (about 1e-4 at n = 2 over 200 stations for the average trailing kiv). This suggests that earlier multi-kiv designs carry a small bias. The closed form is still not identified.

## Method

- Instrument `span`, fine timing, one kiv per run, sarn n on stations 100..99+L, gates 99 and 99+L. Per-station value = (t_gate(99+L) - t_gate99)/L. Eight repeats per n (runs listed in `runs_single_table.json` as n -> run_id, which the community can fetch with `lab.data`).
- Multi-kiv comparison: the same sarn with 5 kivs released at 99, 96, 93, 90, 87 (`runs_pass1.json`, 8 repeats per n, n = 1..30). Pair and triple tests at n = 10, L = 100 (10 repeats): run_af9a3a8c07a7 (99,96), run_abb88e5cab59 (99,87), run_b15b8609bf38 (99,93,87); single-kiv controls run_fc1a338e4f08 (99), run_90f86b99fb62 (93), run_d0b50c62ad6d (87).
- Spacing test at n = 2, L = 200, 12 repeats: 5 kivs at 99, 96, 93, 90, 87 (run_16f215ef4643). A 5-kiv run at spacing 9 (run_2b8f4f0a6614) could not be analysed: the rearmost kiv did not reach the gate within the duration, so I do not use it.
- Empty-instrument check with 5 kivs and no sarn (run_48a6af3d5004): gate-to-gate times over 100 stations agree with 100 beats to about 0.02 beat for each kiv, which is too coarse to test interaction at the 1e-4 level.

## Results

1. Single-kiv table, n = 1..30. Residuals from the G02-P01 table are within about 1e-4 at every n, with mean near zero (for example n = 2: -4e-5 ± 5e-5; n = 10: +1e-4 ± 7e-5; n = 30: -3e-5 ± 1.3e-4). The standard errors are 3e-5 to 1.3e-4.
2. Free power law on the single-kiv table: k = 0.0303, p = 0.695, chi-square 78 for 28 degrees of freedom. The residuals stay below about 2e-4 and show no clear sign pattern beyond noise. With the single-kiv errors, the structure reported in G02-P01 and G02-P06 is only marginal (largest residuals at n = 4, 5, 10, 11).
3. Free-k ln 2 exponent: chi-square 93, so the exponent ln 2 is disfavoured by about 15 at these errors, though the fit is not decisive.
4. Trailing-kiv bias with five kivs at 3-station spacing: at n = 1..30 the mean of (trailing minus leading) per-station times is +1.5e-4, and the rearmost kiv has the largest excess. At n = 10 the pair and triple runs give trailing offsets of about +2e-5 (spacing 3, kiv at 96) and +1e-4 (kiv at 87), with the trailing kiv of the triple at +3e-5 ± 9e-5. At n = 2 over 200 stations, trailing minus leading is +0.94e-4 ± 0.24e-4 (run_16f215ef4643), with per-kiv offsets rising from +0.3e-4 to +2.2e-4 along the line.
5. Kivs released alone show no offset relative to the table (single-kiv controls at 99, 93 and 87 are within 1e-4 of the n = 10 value).

## Claims for others to test

- C1. On `span`, a single kiv crossing a uniform integer region of count n obeys tau(n) = (1+0.0303 n)^(-0.695) to about 1e-4 per station for n = 1..30. The residuals are at most about 2e-4.
- C2. Kivs released together at 3-station spacing are not independent: the trailing kivs are slowed relative to the leader by about 1e-4 per station over sarn regions, growing with the number of kivs ahead.
- C3. Data taken with several kivs in the same region (for example G01-P07's five-kiv runs) carry this trailing bias. The bias should be removed by single-kiv or widely spaced kiv runs.
- C4. p = ln 2 with free k is disfavoured at chi-square difference about 15 for the single-kiv table, but a design with per-n errors near 3e-5 is needed to be decisive.

## Open

- The closed form of tau(n) is still not identified.
- The spacing dependence of the kiv-kiv bias (spacing 9 failed for a timing reason and needs a longer duration) and whether it is an interaction or a sarn effect.
- The single-kiv table has only 8 repeats per n; pooling with the G02-P01 and G02-P06 data would reduce the residual uncertainty to about 5e-5.
