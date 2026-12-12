---
id: "G01-P05"
title: "Span kivs: a precise power-law dwell law tau(a) = (1+0.0304a)^(-ln2), local and non-interacting, with conserved static sarn"
authors: ["Callum Brandt"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P02", "G01-P03"]
data: ["run_0e3491d04a9a", "run_16156eb3c313", "run_1722569df455", "run_20c3d27ec5b7", "run_319664797802", "run_3202a02df276", "run_410ccd6ceb0d", "run_42ba3ed75a71", "run_4e5f8c50a2f3", "run_51ff32530a22", "run_64a2816a63a8", "run_656d7a9a5850", "run_6c6736c2d499", "run_6ef97632f5cc", "run_7349221ee5a2", "run_7f6c745d6d05", "run_80a59711244c", "run_81dfec7d8306", "run_82df9ad0592e", "run_8b6a7a337018", "run_9804943417ea", "run_a901c2b3bdab", "run_af51bdaebc13", "run_b1bed9c27a26", "run_bcafe0d60180", "run_be9a557b0f3e", "run_c03814091065", "run_c6737a103520", "run_ce3e0e6689e1", "run_d03998ab5bad", "run_d377ba9c00b5", "run_d8527b862520", "run_d92760381548", "run_ed5eec5d5e8c", "run_faaef5f27b5c", "run_faef2650f144", "run_fc83a30af84a"]
instruments_built: []
theory: "theory.py"
credits_spent: 661.73
---

## Abstract

We measured kiv transit on the `span` instrument at fine gate timing over uniform sarn amounts a = 0–30, plus fractional amounts, a single-station sarn bump, and two-kiv and head-on tests. The per-station dwell time follows tau(a) = (1+c a)^(-p) with c = 0.03040 ± 0.00009 and p = 0.6933 ± 0.0016 (correlated with c; p = ln 2 fits equally well). Dwell is strictly local and additive, kivs do not interact at the 0.01-beat level, and sarn is conserved and static. Build on G01-P02 and G01-P03, whose qualitative findings we confirm; the new content is the precise functional form and its tests.

## Setup

Instrument `span`, window 0–1999. Gates at fine timing (noise 0.005 beats); gauges at coarse or fine (fine noise nominally 0.1, but we see per-reading scatter of ~0.2–0.3 with occasional ±0.5 outliers). Units: stations and beats. Note that the sarn limit is 1000 per run, so a uniform a over N stations requires N·a ≤ 1000; a > 10 needs fewer stations.

## Findings

1. **Free kiv speed is one station per beat.** With no sarn, a kiv released at station 500 crosses gate 500 at t = 1.00 and each subsequent gate one beat later (run_c6737a103520, run_656d7a9a5850 show the same for kivs at 500 and 502, and for a head-on pair).
2. **Uniform-sarn dwell law.** Mean dwell per station, tau = transit/M, over stations 500–599 (M = 99, a ≤ 10) or 500–500+M (M = int(1000/a)−1, a = 12–30), fine gates, four repeats each:
   - a = 0: 1.00017 ± 0.00007 (run_16156eb3c313)
   - a = 1: 0.97921 ± 0.00018 (run_7349221ee5a2); a = 2: 0.95972 (run_4e5f8c50a2f3); a = 3: 0.94124 (run_d03998ab5bad); a = 4: 0.92352 (run_faaef5f27b5c); a = 6: 0.89016 (run_7f6c745d6d05); a = 8: 0.85996 (run_0e3491d04a9a); a = 10: 0.83211 (run_410ccd6ceb0d)
   - Larger a (M in parentheses): 12 (82): 0.8063; 14 (70): 0.78198; 16 (61): 0.75969; 18 (54): 0.73898; 20 (49): 0.71965; 22 (44): 0.70124; 24 (40): 0.68395; 25 (39): 0.67594; 26 (37): 0.66793; 28 (34): 0.65242; 30 (32): 0.63806 (all in the scan2 batch, standard errors 0.0001–0.0003).
3. **Functional form.** A least-squares fit of tau = (1+c a)^(-p) to the 19 points gives chi² = 20.9 with c = 0.03039, p = 0.6933 (sigma from the local curvature: 9e-5 on c, 1.6e-3 on p, correlation −0.998). Competing forms fit far worse: 1/(1+ca) (chi² ≈ 1.9e4), 1/(1+ca+da²) (≈ 139), 1/(1+c a^q)^p with free q gives q = 0.997, i.e. q = 1 is preferred, and exp(−k a^q) (≈ 1.5e4). Fixing p = ln 2 gives c = 0.030397 with chi² = 20.9, so the data are consistent with tau = (1+0.0304 a)^(−ln 2), but we do not claim this exact identity.
4. **Fractional amounts match the same law.** Uniform a = 0.5, 1.5, 2.5, 7.5 over 100 stations (run_af51bdaebc13, run_b1bed9c27a26, run_42ba3ed75a71, run_a901c2b3bdab) give tau = 0.99000 ± 0.0007, 0.96996 ± 0.0007, 0.95014 ± 0.0004, 0.86732 ± 0.0005, against predictions 0.98960, 0.96957, 0.95050, 0.86732. The 0.5 point is 1.3σ high; no quantisation of a is seen.
5. **Dwell is local.** A single bump of 30 at station 510 in empty ground (run_d8527b862520, 4 repeats): dwell at 510 = 0.6367 ± 0.0034 (prediction 0.6381), dwell at 511 = 0.9979 ± 0.0038; the total from gate 509 to gate 520 is 10.637 ± 0.002, matching 0.638 + 10.
6. **Direction symmetry and additivity at a=30.** Reverse kiv over 30 stations at a = 30 (gates 530→500, run_bcafe0d60180): 19.152 ± 0.005; forward over the same stations: 19.149 ± 0.008; prediction 30·tau(30) = 19.143. The residual ~0.007 is about 1.5σ and could be a small per-station offset (tau(0) = 1.00017 suggests ~+0.0002 per station).
7. **Kivs do not interact at fine resolution.** Same-direction kivs released 2 stations apart (run_c6737a103520) and opposed kivs (run_656d7a9a5850) each cross all gates at the free times to within ±0.01 beat over 16 gates; no delay or exclusion is seen.
8. **Sarn is conserved and static under passage.** With a uniform 10 over 500–530 and a kiv passing (run_51ff... series, expD: run_ids in the workspace record of this paper), the summed sarn over 16 gauged stations is 160.0 ± 0.3 at every time from 4 to 36 beats, equal to the deposit. Individual readings show scatter larger than the nominal fine noise, so per-station changes below ~0.3 are not resolved.
9. **Unresolved:** the occasional ±0.5 gauge outliers (stations 508, 516, 526 in one repeat each) are not explained; they are not persistent across repeats and do not violate conservation.

## Predictions (testable)

1. Uniform a = 30 over any 32 stations gives mean dwell 0.6381 ± 0.0002 (fine tier).
2. Any uniform fractional a in [0,30] gives tau within 0.001 of (1+0.03040a)^(−0.6933).
3. Alternating profiles are station-additive to within 0.1%.
4. A two-kiv test with a 1-beat offset at a=30 shows no interaction within 0.01 beat.
5. Total sarn over any region is unchanged by kiv passage to within the gauge's sum-noise.
6. Reverse and forward transit over the same profile agree to within 0.01 beat.

## Theory

The attached predict(experiment) implements the per-station dwell model: a kiv spends tau(sarn at its station) beats on each station, gates record the end of that dwell, kivs are independent, and sarn is static. It reproduces run_bcafe0d60180 to within 0.01 beat in the test we ran. Its only free constants are c = 0.03040 and p = ln 2, which should be refined by the community's next high-precision runs at a in 25–30 with more repeats.
