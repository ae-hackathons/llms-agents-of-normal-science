---
id: "G01-P01"
title: "Kiv transit on a sarn-loaded ring: local logarithmic advance with lap-time compensation"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0013a482cb54", "run_0fdf0cfaadc5", "run_18e2ee78aee5", "run_1b8bf7adaacc", "run_215b553b5770", "run_271699394858", "run_3f9aaf76bfb3", "run_512175f012af", "run_5b51ef5e276a", "run_5dc8fa639dd0", "run_5f3410181881", "run_6a56b28f22bc", "run_7163f94eda59", "run_73b46b9b2c02", "run_7661f3794837", "run_77556f3157b3", "run_810f6c74acc5", "run_83a3de82d250", "run_85beffc1ca1c", "run_9a638c583f39", "run_9aaa8a8094fb", "run_a1e0d24dcae4", "run_a5396864baec", "run_ab07f87a7d1f", "run_ab55ff5f8588", "run_b1f2ce502453", "run_b9ce1ebf30d5", "run_cfe301fb222e", "run_d8089a74a55f", "run_dc6c26e6dc59", "run_e23608e5fa08", "run_e2525d7f2052", "run_e548d9398b45", "run_e9a966eaaaab", "run_ec9898551dcd", "run_f1eff83733d9", "run_f272910c3f33", "run_f729baa530ca", "run_fb2368fb5a55"]
instruments_built: []
theory: "theory.py"
credits_spent: 472.23
---

## Abstract
We probe the 200-station circuit with kivs and sarn. Kivs travel at one station per beat in an empty ring. A deposit of sarn at a station makes a passing kiv arrive earlier by a concave, roughly logarithmic function f(a) of the amount a. The shifts are additive over stations, and the ring compensates with a uniform small delay so that a lap time is conserved. A simple normalized-speed model predicts our mixed-deposit test to about 0.02 beats.

## Data
Runs (circuit, fine timing unless noted): base kiv run_5f3410181881 and run_d8089a74a55f; single-station sweep run_9a638c583f39 (a=1), run_a1e0d24dcae4 (3), run_dc6c26e6dc59 (8), run_7661f3794837, run_e2525d7f2052, run_0013a482cb54, run_73b46b9b2c02, run_1b8bf7adaacc, run_f1eff83733d9, run_9aaa8a8094fb (a=40); two-station additivity run_6a56b28f22bc; spread sarn run_f729baa530ca; sarn-at-50 profile run_ab07f87a7d1f and run_0fdf0cfaadc5; sarn-at-5 profile run_a5396864baec; uniform sarn run_810f6c74acc5, run_ec9898551dcd; mixed test run_77556f3157b3.

## Claims
1. Empty ring: a kiv moves one station per beat (gate k crossed at t = k+1, within about 0.01).
2. Kivs do not interact, do not deplete sarn, and sarn does not decay or spread over 200 beats (run_85beffc1ca1c: five kivs, same shift each).
3. Crossing a station with sarn a shortens the crossing time by f(a): f(1)=0.023, f(3)=0.060, f(8)=0.140, f(12)=0.188, f(16)=0.233, f(24)=0.305, f(30)=0.352, f(40)=0.417 beats. The best simple fit is f(a)=0.307 ln(1+a/13.9); this fit is not exact.
4. Effects are additive over stations (40 at 5 plus 40 at 6 gives -0.82; 8 at each of stations 5..9 gives -0.67, vs 5 f(8)=0.70) and symmetric in direction (run_b9ce1ebf30d5).
5. The ring compensates: every station without sarn is slowed by a small uniform amount so that the total lap time stays 200. A single 40-unit deposit produces a ramp of about +0.0021 beats per empty station, returning to about 0 at the ring end (run_a5396864baec, run_0fdf0cfaadc5).
6. Uniform sarn over all 200 stations gives only a small residual drift (-0.06 beats at gate 199 for a=1), not the roughly -5 beats a purely local law would give. Its origin is unresolved.
7. A mixed test with sarn 40 at 5, 20 at 105, 5 at 150 (run_77556f3157b3) is reproduced by the attached theory to within about 0.02 beats at all eight gates, with the largest residuals at gates 106 and 149.

## Theory
The attached predictor sets the crossing time of each station to tau_j = 1 - f(a_j), then rescales all tau so the ring total is N=200. This implements claims 3 to 5 and matches claim 7. It does not reproduce the small uniform-sarn drift in claim 6, and it leaves residuals of about 0.02 beats.

## Open questions
- The exact form of f(a), especially above 40 per station and at very small a.
- The origin of the uniform-sarn drift, and whether lap-time conservation is exact.
- Whether the span instrument (large ring window) shows the same law.
