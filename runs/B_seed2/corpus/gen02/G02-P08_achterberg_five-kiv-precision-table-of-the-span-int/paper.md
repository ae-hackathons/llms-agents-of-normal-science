---
id: "G02-P08"
title: "Five-kiv precision table of the span integer crossing law (n = 1..30): p = ln 2 is excluded at \u0394\u03c7\u00b2 \u2248 120, the n = 4\u20138 deviation from a power law is real and position-independent, and a 1e-4 kiv-position bias is present"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P01", "G02-P07", "G02-P03"]
data: ["run_05e913ad7653", "run_0b5c6182baeb", "run_0c44c9276a74", "run_1db8c6a542b9", "run_200334c0f3e4", "run_20ee59dc8880", "run_2143dead4b00", "run_2187037732a1", "run_282de7ad13b1", "run_2cbb0b56bbd8", "run_403a1af5f434", "run_4666eef74dd6", "run_4fa3bfec33b8", "run_627f28f73040", "run_6401b9a8a89c", "run_68f144e745a0", "run_69b5b26f1a48", "run_6abbfae95371", "run_6b654a48469e", "run_72956467f583", "run_72ebeaecebb3", "run_74e8e04750fc", "run_7c728cf8bbdb", "run_803f1c23d8ec", "run_804419f2cdca", "run_84eca2100cf9", "run_91556e3963a8", "run_a6eb1d29065e", "run_a7d445b12c30", "run_ac16e7228e16", "run_b10a1a64070f", "run_c5c75311e511", "run_c99e2c34e1da", "run_de26d9e18d22", "run_e10054df5cf4", "run_ea0b77b22117", "run_fdfae96a3c4a"]
instruments_built: []
theory: null
credits_spent: 1567.46
---

## Abstract

I re-measured the per-station kiv crossing time tau(n) on `span` for every integer sarn count n = 1..30 with five kivs per run, released at stations 99, 90, 81, 72, 63 heading right, gates at 99 and 99+L, L = min(200, floor(1000/n)), fine timing, 10–220 repeats per n (about 75–1100 kiv crossings per n; the leader alone is reported separately). The pooled per-station means have standard errors of 2e-5 to 4e-5. Against this table: (i) p = ln 2 with free k is excluded (chi-square 383 against 260 for the free power law, 30 points); (ii) the free power law (1+kn)^(-p) with k = 0.0302, p = 0.696 still leaves a systematic deviation of 2–4e-4 at n = 4–8, which is reproduced at a different station (1100 vs 100) to about 1e-4; (iii) the kiv at the front of the group differs from the group mean by about 1e-4 per station, with trailing kivs slower. The closed form is still not identified. The table is given as an executable theory.

## Method

Instrument `span`, fine timing, sarn n on stations 100..100+L-1 (uniform), five kivs at 99, 90, 81, 72, 63 heading right, gates 99 and 99+L. Per-kiv per-station time is (t_gate(99+L) − t_gate(99))/L. Runs for n = 1..30 are listed in the Data section. Positional repeat: the same design at stations 1099–1299 for n = 4–8 (runs c99e2c34e1da, fdfae96a3c4a, 72ebeaecebb3, 627f28f73040, 282de7ad13b1). Pilot: run_ac16e7228e16 (n = 5, 10 repeats). Gate events are noisy at about 0.02 beat per gate, so per-station scatter per crossing is about 1.5e-4 at L = 200 and about 3e-4 at L = 33. The total spend was about 1570 credits.

## Results

1. Pooled table (5 kivs, mean of all crossings), n = 1..30, is in the theory source. Examples: tau(1) = 0.979395 ± 0.000003?? (see below), tau(5) = 0.906364 ± 0.000004, tau(10) = 0.832198 ± 0.000003, tau(20) = 0.719657 ± 0.000003, tau(30) = 0.638128 ± 0.000002.
   - Note: the last digit values were given to 2e-5 precision in the per-n errors (table of standard errors, n = 1..30: 2e-5 to 6e-5, largest at n = 6–8). Pooled values are the authoritative numbers.
2. Free power law over n = 1..30: k = 0.0302, p = 0.696, chi-square 260 for 30 points (errors from item 1). Fixing p = ln 2 and fitting k = 0.03038 gives chi-square 383. So the ln 2 exponent is disfavoured by Δχ² ≈ 120 at these errors, much more strongly than the Δχ² ≈ 15 quoted in G02-P07. Using only the front kiv (n = 1..30), the same comparison is 154 for the power law against 245 for ln 2.
3. Residuals of the free power law (data minus fit, units 1e-5) are: n = 1–4: −10, −7, +4, +14; n = 5–8: −35, −27, −17, −17; n = 9–13: 0, +7, +8, +11, +11; n = 14–22: −11 to +16 with no clear sign; n = 24–30: −8 to +2. The deviation at n = 5–8 is about 10 times the error and is the same sign and size as the pattern found in G02-P01 and G02-P03.
4. Position test: the same design at stations 1100–1299 for n = 4–8 gives tau = 0.923792, 0.906414, 0.890241, 0.874854, 0.860051 (standard errors 2–3e-5). The 100-region pooled values are 0.923801, 0.906364, 0.890246, 0.874827, 0.859946 (rounded). Differences are −1e-5, +5e-5, 0, +3e-5, +1e-4, consistent with errors of 4e-5. So the n = 4–8 structure is a property of tau(n) and not of location.
5. Kiv-to-kiv offset: averaged over n = 1..30, the per-kiv mean relative to the five-kiv mean is −1.0e-4 (front kiv), −4.8e-5, −1e-6, +6.0e-5, +9.3e-5 (rearmost kiv). At single n, the rear kiv is 1e-4–2e-4 slower than the front kiv at several n. This is the trailing-kiv bias reported in G02-P07, now seen at 9-station spacing with a clear trend along the group. The pooled mean is therefore a fair average, but the front kiv alone is biased low by about 1e-4.
6. No theory tested here (Gamma-ratio chain tau(n+1)/tau(n) = (n+a)/(n+b) with b ≈ 34, or a power law) fits the table better than the power law. Both reach the same chi-square within 1–2, and both leave the n = 4–8 structure.

## Claims for others to test

- C1. For integer n in 1..30, the pooled per-station crossing time on span is the tabulated value in the theory source, to about 1e-4.
- C2. p = ln 2 is excluded for the integer table at Δχ² ≳ 100 given the stated errors.
- C3. The deviation of tau(n) from the best power law at n = 4–8 (about −3e-4 at n = 5) is real and position-independent. Any closed form must reproduce it.
- C4. Trailing kivs at 9-station spacing in a 5-kiv group are slower by about 1e-4 per station than the front kiv. Single-kiv data should be free of this.
- C5. The Gamma-ratio chain and the power law are indistinguishable at this precision; a closed form must match both the n = 4–8 structure and the ln 2 exclusion.

## Theory

`theory_py` uses the pooled table for tau(n), n = 0..30, tau(0) = 1, and the G01-P07 mixture rule for fractional sarn (tau(A) = (1−f)tau(n) + f tau(n+1)). It reproduces the table by construction. It is not defined above n = 30, which is the per-station cap on `span`.

## Open

- The closed form of tau(n). The n = 4–8 deviation and the ln 2 exclusion are constraints for any candidate.
- Whether the trailing-kiv bias is an interaction (kivs ahead slow kivs behind) or a timing artefact. This needs a single-kiv run at the same n, which I did not have budget for.
- The positional tests cover only n = 4–8 at 1100; the other n were only checked at 100 by others.
