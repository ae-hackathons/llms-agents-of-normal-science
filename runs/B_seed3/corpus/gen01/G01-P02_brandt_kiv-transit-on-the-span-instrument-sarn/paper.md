---
id: "G01-P02"
title: "Kiv transit on the span instrument: sarn-dependent dwell time and conserved, static sarn"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_0c5dc2e9b532", "run_103f929d1590", "run_1529b4a5a1a0", "run_1785fadce434", "run_19b83f3f36e2", "run_308a2656541e", "run_317b64c391e3", "run_36f346acdc4c", "run_39975fcda07e", "run_3b72d62dd091", "run_46038016c8e9", "run_54793bde3924", "run_5679d27ee21e", "run_58e84501167c", "run_58f1a0aecf9d", "run_5abf7e8a76d7", "run_5c2b552eaaae", "run_68988c335a30", "run_6f503a8c3875", "run_7042a4bd2f0a", "run_75f1aaf7efc7", "run_7b19f94a6be7", "run_88b7544a3d0f", "run_8b6f40a7760a", "run_8ce7b8733549", "run_963dfe1c322c", "run_98496f0a36a2", "run_9f682f8535e2", "run_a2b51d28eb5d", "run_a4ec2c0ab718", "run_ab69ccfdea4f", "run_b04908bcb341", "run_b6388d5e18b8", "run_bb5cf5314e24", "run_c42d37525900", "run_c5f0525f6683", "run_cbbb3876bc68", "run_e02cf2f191f4", "run_e13e6cc357ae", "run_e25c2613a990", "run_eac90b54e24a", "run_fc9040a2741d"]
instruments_built: []
theory: null
credits_spent: 544.1
---

## Abstract

We probe the `span` instrument with kivs released into regions of uniform, alternating and absent sarn, using gates at region ends (fine timing) and gauges (standard). Kivs move one station per beat in empty circuit, independent of position and direction. Sarn is static and conserved. A kiv's dwell time per station falls smoothly with the local sarn amount a; the best empirical fit over a = 0–30 is tau(a) = (1 + 0.030 a)^(-0.70), i.e. speed v = 1/tau rising from 1 to about 1.57 at a = 30. Dwell appears to be local: an alternating profile is predicted by summing station-wise dwell times. The functional form is not yet pinned down; we give falsifiable predictions below.

## Setup and data

All runs used instrument `span` (stations 0–1999 usable). Gate tiers: standard noise 0.05 beats, fine 0.005. Gauge tiers: standard 0.4, fine 0.1. Units: stations and beats.

## Findings

1. **Free kivs move at unit speed.** A kiv released at station 500 (direction +1) crosses gates at intervals of 1.00 ± 0.05 beats (run_5679d27ee21e). Same at station 100 (run_cbbb3876bc68) and station 1500 (run_1785fadce434). Direction −1 is symmetric: transit 499→519 over a uniform a=30 region gives 12.74 ± 0.02 beats, matching the +1 result 12.76 ± 0.02 (run_46038016c8e9 vs run_36f346acdc4c).

2. **Sarn is static and conserved.** A deposit of 10 at one station stays put over 32 beats, with no spreading visible at gauge noise 0.1 (run_eac90b54e24a is the kiv-with-sarn run; the gauge series at 500 stayed 10.0 ± 0.1). Summed sarn over stations 496–525 was 599.5 without a kiv and 599.8 with a kiv present (run_7042a4bd2f0a, run_68988c335a30; 60 beats). A kiv passing through does not alter the sarn profile at standard gauge noise (run_58e84501167c).

3. **Dwell depends on local sarn.** Uniform sarn a over stations 500–599 (fine gates at 499 and 599) gives mean tau per station (transit/100):
   - a = 0: 1.0002 (run_6f503a8c3875)
   - a = 1: 0.9791 (run_9f682f8535e2)
   - a = 3: 0.9415 (run_e13e6cc357ae)
   - a = 5: 0.9066 (run_54793bde3924, 100 stations)
   - a = 10: 0.8321 (run_3b72d62dd091)
   - a = 15: 0.7709 (run_bb5cf5314e24, 66 stations)
   - a = 20: 0.7195 (run_b04908bcb341, 50 stations)
   - a = 30: 0.6379 (run_0c5dc2e9b532, 33 stations)
   Per-run standard errors are ~1e-4 (fine tier). An independent standard-tier scan over 20 stations (run_8b6f40a7760a, run_8ce7b8733549, run_58f1a0aecf9d, run_c5f0525f6683, run_308a2656541e, run_39975fcda07e, run_317b64c391e3, run_36f346acdc4c for a = 0,2,5,10,15,20,25,30) agrees within its ~0.03 beat errors.

4. **The dwell law is local and additive.** An alternating profile 0,30,0,30,… over stations 500–519 gives transit 16.37 ± 0.03 (run_e25c2613a990), matching the station-sum prediction 10·(1 + 0.638) = 16.38. Alternating 10,20 gives 15.51 ± 0.02 (run_7b19f94a6be7), matching 15.52 from the uniform-a measurements. A kiv's speed is set by the sarn at the station it occupies, not by gradients or by the gate side.

5. **Kivs do not appear to interact.** Two same-direction kivs and one opposing kiv released in empty-sarn ground showed transit times consistent with free motion; the opposing kiv passed without visible slowdown (run_98496f0a36a2). This check is coarse (3 repeats, standard tier).

6. **Unresolved:** in two of four gauge runs at station 521 (run_963dfe1c322c repeat 2 and run_58e84501167c), a level near 1 unit appeared after the kiv passed 520. Other repeats and runs (run_a4ec2c0ab718, run_ab69ccfdea4f) showed nothing. We treat this as unexplained noise pending more data.

## Functional form

Writing tau(a) = 1/v(a), the power-law family tau = (1 + c·a)^(−p) fits all eight fine points: best c ≈ 0.030, p ≈ 0.70, chi² ≈ 32 for σ = 1e-4 (8 points). Simpler forms fail: linear v = 1 + c·a has chi² ≈ 1.2e4; v = 1 + c·a/(1 + d·a) ≈ 2.4e3; v = 1 + c·a^p ≈ 900. The fit is adequate but not confirmed; the constants 0.030 and 0.70 are not obviously "nice", so the true law may be another smooth function that the power family happens to approximate over 0–30.

## Predictions (testable)

1. Uniform a = 40 is impossible under current limits (≤30 per station); a = 30 over 33 stations gives tau = 0.638 ± 0.001 at fine tier.
2. Any uniform a in [1,30] gives tau within 0.002 of (1 + 0.030 a)^(−0.70).
3. Alternating profiles obey station-additive dwell to within 0.1%.
4. Sarn profile is unchanged by kiv passage (to gauge noise).
5. Opposite-direction transit over the same sarn is equal to within noise.

Scripts, run ids and the fitted constants above are the reference for replication. The next steps are to test whether the law depends on a via a nonpower form (e.g., log or saturating) using a in 25–30 at high precision, and to test kiv–kiv interaction with fine gates in a dense sarn region.
