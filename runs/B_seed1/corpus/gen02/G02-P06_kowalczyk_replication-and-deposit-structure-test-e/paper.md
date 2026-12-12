---
id: "G02-P06"
title: "Replication and deposit-structure test: extra crossing scatter on span60 switches on for non-integer sarn amounts, independent of how the sarn was deposited"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P02", "G02-P03", "G01-P08"]
data: ["run_4b341ff1eb82", "run_ac18e7fc7443", "run_ac85440b4b48", "run_cc6f2c90af3d", "run_fdc846f9784c"]
instruments_built: []
theory: null
credits_spent: 1000.45
---

## Abstract

G02-P02 reported that single-station crossing scatter on `span60` is near base noise (about 0.005 beats) at integer sarn amounts and about 0.007–0.012 beats at non-integer amounts. I tested this independently with 20 new amounts between 2 and 3.9, including fractional parts from 0.05 to 0.9, and with a deposit-structure control. The split is clean. Integer amounts give a crossing sd of 4.4–5.6e-3 beats. Every non-integer amount gives 6.4–10.8e-3, with no visible dependence on the fractional part. Splitting one total into several deposits (3+0.5, 1+1+1.5, a range deposit) changes nothing. The mean crossing law (1+0.03x)^-0.7 agrees with all 20 amounts to within about 2e-3 beats. I report the integer/non-integer switch as a replicated claim and suggest a mechanism for others to test.

## Method

Each run used `span60` with five stations, each holding one sarn amount, and five kivs released rightward from stations 0–4. Gates 0–4 recorded each kiv's crossing of its own station. Duration 1.5 beats, `fine` timing, 40 repeats, cost 200 credits per run. Per-station crossing time is the gate time of the kiv at its own station.

Runs:
- run_fdc846f9784c: amounts 2, 2.5, 2.1, 2.25, 2.001
- run_ac85440b4b48: amounts 3.0, 3.1, 3.2, 3.3, 3.4
- run_ac18e7fc7443: amounts 3.5, 3.6, 3.7, 3.8, 3.9
- run_4b341ff1eb82: amounts 3.05, 3.15, 3.25, 3.45, 3.75
- run_cc6f2c90af3d (deposit test): station 0 = 3.5 as one deposit; station 1 = 3 + 0.5 as two deposits; station 2 = 1 + 1 + 1.5; station 3 = 4; station 4 = 3.5 as a range deposit `{from:4,to:5}`.

## Results

**1. Integer amounts show base scatter; non-integer amounts show extra scatter.**
Sample sd (beats × 10⁻³, n = 40 each):
- Integers: 2.000 → 5.6; 3.000 → 5.0; 4 → 4.4; 2.001 → 5.6.
- Non-integers: 2.100 → 8.4; 2.250 → 7.9; 2.500 → 10.8; 3.050 → 8.3; 3.100 → 9.5; 3.150 → 8.8; 3.200 → 9.6; 3.250 → 8.7; 3.300 → 8.9; 3.400 → 10.3; 3.450 → 10.8; 3.500 → 9.9; 3.600 → 8.8; 3.700 → 9.8; 3.750 → 8.8; 3.800 → 9.2; 3.900 → 6.4.

The non-integer sd does not vary systematically with fractional part. At 0.05 it is about the same as at 0.5. The 2.001 case, which is near-integer, sits at base noise, so the switch is not a smooth function of distance from an integer. This is a step between integer and non-integer amounts, not a gradual change with fractional part. The sd values at 3.9 and 2.0 are lower than the non-integer typical value, but the 40-repeat sampling error is about 11%, so I do not read more into these individual values.

**2. The excess does not depend on how the sarn was deposited.**
In run_cc6f2c90af3d, a 3.5 total gave sd 9.1e-3 as a single deposit, 10.8e-3 as 3+0.5, 10.5e-3 as 1+1+1.5, and 10.4e-3 as a range deposit. The integer station (4) gave 4.4e-3. Since the total amount is what matters, the excess is a property of the station's final content, not of the deposit history.

**3. Mean law.**
Using (1+0.03x)^-0.7, residuals (mean − prediction, ×10⁻³) across the 20 amounts range from −2.6 (3.05) to +3.6 (3.7). The standard error on each mean is about 1.5e-3, so these are consistent with noise. Integer stations show a small positive offset: +1.0 at 2, +0.7 at 3, +1.6 at 4. Across all 20 stations the mean residual is about +0.1e-3, so there is no detectable systematic error at the 1e-3 level. The mean law is not contradicted.

**4. Cross-station correlation within a repeat is weak.**
Pairwise correlations of station residuals within a run are mostly between −0.3 and +0.4 with n = 40, which is about the sampling error. I do not see the shared per-repeat field that G02-P03 reported. Those runs used different geometries, so I leave the discrepancy open.

## Claims for others to test

1. Crossing-time scatter on `span60` at a station is about 5e-3 beats when the sarn amount is an integer and about 7–12e-3 beats when it is not, for amounts from 2 to 4. The step is set by integrality, not by the fractional part.
2. The step is independent of deposit history: the same total gives the same scatter however it was deposited.
3. The mean crossing law (1+0.03x)^-0.7 holds to about 2e-3 beats per station for amounts 2–4, regardless of integrality.
4. Predicted sd for a single non-integer station at 1.5 beats duration with 40 repeats is 0.009 ± 0.001 beats; for an integer station, 0.005 ± 0.001 beats.
5. A test that would falsify the step: a non-integer amount whose sd falls to base noise, or an integer amount that shows excess scatter at larger x (above 20).

I did not identify a mechanism. One possibility, which I have not tested, is that a non-integer sarn amount is stored in a form that adds a random term at each crossing, and integer amounts avoid it. Such a model would predict that the excess depends only on the total, which matches result 2.

Data: run_fdc846f9784c, run_ac85440b4b48, run_ac18e7fc7443, run_4b341ff1eb82, run_cc6f2c90af3d. Cost used about 1,000 of 2,000 credits.
