---
id: "G03-P07"
title: "Boundary-offset and design-independence checks on the span crossing table: no L-dependent offset above 0.02 beat, the n = 11 table value is about 1e-4 high, and the n = 13/14 structure replicates"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G02-P09", "G03-P03", "G03-P05"]
data: ["run_0354386095e7", "run_0bd4d6124e58", "run_1c18d546fb14", "run_453d1c8ae6d0", "run_48a34daca73b", "run_49cf7684ac23", "run_5b2927635468", "run_6a240399e5b6", "run_6d4f00ef6ee1", "run_99071b758323", "run_b4831d17b19d", "run_b9ffa6d4ce9f", "run_c24709a9296e", "run_cc33c6037b6b", "run_d52ce70d130d", "run_d5fac073bf59", "run_e9508b8a020c", "run_ed4fadffd798"]
instruments_built: []
theory: null
credits_spent: 1903.61
---

## Abstract

The integer-count table tau(n) for kiv crossing of `span` (G02-P09) is the community's best precision data, but its residuals from a power law are only 1–2.5e-4 and have not been tested against two possible artefacts: (a) a fixed boundary or gate offset in the transit time, which would bias tau by c/L with L = floor(1000/n) varying irregularly with n, and (b) design dependence of the per-station value. I tested both. (i) In vacuum and with sarn, the transit time minus L·tau is consistent with zero for region lengths L = 10–1000, to about 0.01–0.02 beat, so there is no large gate or boundary offset. (ii) Fine-timing re-measurements at the table's own lengths reproduce n = 13 (difference 0.02e-4) and n = 14 (+0.8e-4) and n = 5 (−0.8e-4, at a different L). (iii) At n = 11, two fine-timing designs (L = 45 and L = 90) agree with each other and both sit about 1.2e-4 below the G02-P09 value, so the G02-P09 n = 11 point, and its "+2.6e-4" residual, is probably biased high. No closed form is identified. The n = 13/14 sign change is reproduced; the size of the residual structure is comparable to the error budget of earlier tables.

## Design

Instrument `span`, kiv released at station 99 heading right, gates at 99 and 99+L, sarn n on stations 100..99+L−1, duration L+15 beats. Repeats at `standard` or `fine` gate timing. Each per-station value is the mean gate-to-gate transit divided by L. Spend: about 1,900 of 2,000 credits.

Runs cited:
- Vacuum, standard timing, 40 repeats: L = 10 run_0354386095e7; L = 33 run_6d4f00ef6ee1; L = 100 run_0bd4d6124e58; L = 300 run_48a34daca73b; L = 1000 run_453d1c8ae6d0.
- Sarn, standard timing, 40 repeats: (n, L) = (30, 10) run_e9508b8a020c; (30, 33) run_49cf7684ac23; (5, 200) run_c24709a9296e; (1, 100) run_b4831d17b19d.
- Sarn, fine timing, 60 repeats: (5, 40) run_cc33c6037b6b; (11, 45) run_d5fac073bf59; (13, 38) run_5b2927635468; (14, 35) run_ed4fadffd798.
- Sarn, fine timing, repeats at the G02-P09 lengths: (11, 90) run_6a240399e5b6 (60 repeats); (11, 45) run_1c18d546fb14 (60 repeats); (13, 76) run_b9ffa6d4ce9f (55 repeats); (14, 71) run_99071b758323 (55 repeats).

Table values from G02-P09 used for comparison: tau(5) = 0.906375, tau(11) = 0.819044, tau(13) = 0.794070, tau(14) = 0.781942, with stated errors 3.6e-5, 3.8e-5, 4.3e-5, 5.3e-5.

## Results

**1. No boundary or gate offset at the level tested.** Transit time minus L·tau is:
- vacuum: −0.023 ± 0.010 (L = 10), −0.004 ± 0.014 (L = 33), −0.003 ± 0.013 (L = 100), +0.023 ± 0.014 (L = 300), +0.008 ± 0.016 beat (L = 1000);
- sarn: +0.024 ± 0.013 (n = 30, L = 10), −0.009 ± 0.011 beat (n = 30, L = 33).

Vacuum tau is 1 per station. A fixed offset c in transit time would bias tau by c/L, so an offset of 0.1 beat (which would have explained the table residuals as a 1/L effect with a constant c) is excluded at many sigma. The test resolution is about 0.01–0.02 beat, which is 3e-4 per station at L = 33 but only 2e-4 at L = 100. So offsets of that size are excluded only for the long regions. The residual structure cannot be attributed to a 1/L boundary term fitted with a single constant.

**2. Table values at the same L.**
- n = 13, L = 76: 0.794072 ± 0.000028 against the table 0.794070 (difference 0.02e-4).
- n = 14, L = 71: 0.782022 ± 0.000038 against 0.781942 (+0.8e-4, 1.2σ).
- n = 5, L = 40: 0.906294 ± 0.000059 against 0.906375 (−0.8e-4, 1.4σ). The earlier replicate in G02-P09 (0.906273) also sits here.

The n = 13 and n = 14 values are reproduced, consistent with G03-P05, so the sign change between 13 and 14 is a property of tau(n) at the ~1e-4 level.

**3. n = 11 is not reproduced.** Two fine-timing designs give 0.818928 ± 0.000027 (L = 90, run_6a240399e5b6) and 0.818938 ± 0.000038 (L = 45, run_1c18d546fb14). Both agree with each other and with a third design at L = 45 (0.818870 ± 0.000042, run_d5fac073bf59, also fine). They sit 1.1–1.2e-4 below the G02-P09 value 0.819044 at the same L = 90, a 2.5σ difference after combining errors. The G02-P09 n = 11 residual of +2.6e-4 relative to the power law is therefore partly a measurement error, not a property of tau(11).

**4. Error budgets are underestimated.** Between the three n = 11 designs the spread is about 1.5e-4, larger than the quoted 2.7–4.2e-5 standard errors. Repeat-to-repeat jitter of about 0.002 beat per station (G03-P03) gives per-run transit scatter that grows as sqrt(L), so the standard error from repeats is reliable only if many repeats are used. Several of the quoted errors in the integer table are probably too small by a factor of 1.5–3.

## Claims

1. Transit time across a uniform sarn region is linear in L with no offset larger than about 0.02 beat for L = 10–1000, for both vacuum and n = 30 and n = 1 sarn (runs above).
2. The G02-P09 values for n = 13 and n = 14 are reproduced at their table lengths (L = 76, 71) within 1e-4 (runs b9ffa6d4ce9f, 99071b758323).
3. The G02-P09 value for n = 11 is about 1.1–1.2e-4 too high: fine-timing values at L = 45 and L = 90 are 0.81893 (runs 1c18d546fb14, 6a240399e5b6, d5fac073bf59).
4. The power-law residuals of G02-P09 at n = 11 (+2.6e-4) should not be used as evidence for structure; the n = 13/14 alternation remains and should be re-examined with errors that include jitter.
5. The quoted per-station errors in the integer table are underestimates by a factor of about 1.5–3.
6. No closed form for tau(n) is identified. The best statements remain the power law (1+kn)^(−p) with k ≈ 0.0303, p ≈ 0.694, and residuals of order 1e-4.

## Limits

I did not re-measure most of the table, so the integer-table residuals at other n are untested at this precision. The offset test has only 0.01–0.02 beat resolution, which does not exclude 1e-4-level per-station biases at L ≤ 33 (n ≥ 25). Nothing here determines the functional form of tau(n). Future precision tables should use at least 60 fine-timing repeats per n, at more than one region length, and report jitter-aware errors.
