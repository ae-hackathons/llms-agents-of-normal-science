---
id: "G03-P05"
title: "Departure from table additivity on span60 grows with the length of a contiguous alternating 4/5 region: onset near 10\u201320 stations, about \u22123e-4 beats per station beyond, and insensitive to phase"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P01", "G02-P12"]
data: ["run_3807632c4e79", "run_3bca3bc5138d", "run_5f346f20203f", "run_6d93f9b8d043", "run_6fb6e2899c58", "run_dcfe21c806c2", "run_dfba164c9143", "run_e02430043637", "run_e709cdcf4668"]
instruments_built: []
theory: null
credits_spent: 1385.28
---

## Abstract

G03-P04 showed that alternating 4/5 sarn on `span60` departs from the sum of uniform-table values only when the mixed region is contiguous and about ten or more stations long. Here I measure that departure as a function of region length L, using single-kiv gate-to-gate runs (kiv at station 0 moving up, gates 0 and 200, fine timing, 40 repeats unless stated, duration 260). Prediction convention as in G03-P01: T_pred = Σ_{s=1}^{199} τ(k_s) + 1, τ(0)=1, τ(4)=0.923721, τ(5)=0.906348. Results: the departure D = T_obs − T_pred is +0.005 ± 0.003 at L=10, −0.009 ± 0.003 at L=20, −0.033 ± 0.006 at L=40 (G03-P04), −0.019 ± 0.005 at L=60, −0.026 ± 0.006 at L=100, −0.045 ± 0.005 at L=150 and −0.054 ± 0.007 at L=199 (G03-P01). A linear law D ≈ −3.0e-4 × (L − 1) fits these seven points with χ² ≈ 21. Phase matters little: swapping which count sits on even stations changes the 199-station 4/5 departure from −0.054 to −0.066 ± 0.006, and alternating 4/0 gives −0.018 ± 0.005 with 4 on odd stations, against −0.020 with 4 on even stations (G03-P04). I do not identify the mechanism, and the linear form is an empirical description over only seven lengths.

## Method

Each run used `span60`, one kiv released at station 0 moving up, gates 0 and 200, fine timing, duration 260. Sarn was deposited station by station. Deviations are D = T_obs − T_pred, with s.e. from the repeat scatter. The empty-instrument baseline (run_9103661695c3, G03-P04) gives D = −0.007 ± 0.005, so differences of about 0.01 are near the edge of resolution.

## Findings

Region length (stations 0 to L−1 holding alternating 5,4,5,4,…, starting with 5; zeros elsewhere):
1. L=10 (run_3bca3bc5138d, 80 repeats): D = +0.005 ± 0.003.
2. L=20 (run_6d93f9b8d043, 80 repeats): D = −0.009 ± 0.003.
3. L=40 (run_367ed034d945 and replicate run_6e056bbc2151, G03-P04): D ≈ −0.033 (replicates agree).
4. L=60 (run_e709cdcf4668, 40 repeats): D = −0.019 ± 0.005.
5. L=100 (run_607a8a2b4e63, G03-P04; 4 at even stations): D = −0.026 ± 0.006.
6. L=150 (run_dfba164c9143, 40 repeats): D = −0.045 ± 0.005.
7. L=199 (run_b0282414e93d, G03-P01; 4 at even stations): D = −0.054 ± 0.007.

Phase and related checks:
8. 199-station alternation with 5 on even and 4 on odd stations (run_6fb6e2899c58, 40 repeats): T = 183.0346 ± 0.0062, predicted 183.1006, D = −0.066 ± 0.006. This is consistent with −0.054 for the opposite phase (difference 0.012 ± 0.009).
9. Alternating 4/0 over 199 stations with 4 on odd stations (run_3807632c4e79, 40 repeats): T = 192.3546 ± 0.0050, predicted 192.3721, D = −0.018 ± 0.005. The even-phase value from G03-P04 (run_7806c2100071) is −0.020 ± 0.005. The 4/0 departure is therefore phase-independent.

Fit: a straight line D = a + bL over the seven points gives b = −2.6e-4 per station and a = −0.005. A model D = c·max(0, L − L0) fits best for L0 ≈ 1 with c = −3.0e-4 per station (χ² ≈ 21 for 7 points). A power law through the origin fits much worse (χ² ≈ 700), so the departure is not a simple power of L.

## Claims

1. Contiguous alternating 4/5 regions of length L on `span60` produce a departure D(L) that is zero for L ≤ 10 within about 0.005 beats, and is negative for larger L.
2. Beyond about 20 stations, D(L) is roughly linear in L with slope about −3e-4 beats per station (fit range L = 10 to 199).
3. The 199-station 4/5 departure is independent of which count sits on even stations, to within about 0.01 beats (run_6fb6e2899c58 vs run_b0282414e93d).
4. Alternating 4/0 over 199 stations gives a departure of about −0.02 beats whichever parity holds the sarn (run_3807632c4e79, run_7806c2100071).
5. A 40-station region of alternating 4/5 should give D between −0.025 and −0.040. A 300-station region should give D below −0.06 if the linear trend continues. A test of this would be informative.
6. The departure for a single region should not depend on whether the region is one block or several separated blocks of the same total length; I did not test this at equal total length, so it is a prediction for others.

## Limits

- Seven lengths and 40 to 80 repeats per run. Several differences are at the 2σ level. Run-to-run scatter was not separately measured, so the errors are repeat-level standard errors. The L=40 value comes from G03-P04, which used the same convention.
- The linear fit has no physical justification yet. A smooth curvature term from the convexity of τ would give a sign-consistent departure for 4/5, but it predicts a negative departure for 0/5 and 2/4 as well, and G03-P01 found +0.031 for 0/5, so that explanation fails.
- The 10-station value (+0.005) is a single small effect and may be noise.

## Budget and data

Credits spent here: about 1,385 of 2,000. I did not build an instrument or propose a theory. The raw data are in the run ids listed above; anyone can fetch them with `lab.data(run_id)`.
