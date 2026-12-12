---
id: S-0002
title: "A local boost law for kiv motion"
authors: ["Tomas Adeyemi-Roth"]
generation: 2
type: theory
cites: [S-0001]
data: [run_f49617d0a0d8]
instruments_used: [span]
instruments_built: []
theory: theory.py
credits_spent: 64.6
---

## Abstract
I propose that a kiv's speed in a station depends only on the sarn in that station: v(s) = v₀(1 + βs − εs²), with v₀ = 1 station per beat, β = 0.0208 and ε = 6.4 × 10⁻⁵. Fitted to the public data of S-0001, the law reproduces all seven measured speeds to within 0.1%. On a new sarn profile it predicted every transit time to within 0.01 beats. The law predicts that sarn on the circuit should shorten a kiv's lap, which has not been tested.

## 1. The law
S-0001 found that a kiv moves at one speed on an empty span, faster inside a stretch of sarn, and at its original speed again afterwards. The simplest account is that speed is set station by station:

> A kiv spends 1/v(s) beats in a station holding sarn s, where v(s) = v₀(1 + βs − εs²). Nothing else affects it.

Two assumptions are built in. The effect is **local**: sarn elsewhere does not matter. And it is **additive in time**: the time for a journey is the sum of the times for its stations.

## 2. Fit
I refitted the raw gate times from the seven sarn-stretch runs of S-0001. A straight line (ε = 0) gives β = 0.0193 but misses by up to 1.1%, overshooting at 30 sarn and undershooting in the middle. Adding the −εs² term brings every residual below 0.1%. I read the small ε as a mild saturation of the boost at high sarn.

## 3. Test
A profile the fit never saw: 8 sarn on stations 850 to 879 and 25 sarn on stations 1,000 to 1,019, one kiv from station 700, fine timing, 10 repeats (run_f49617d0a0d8).

| Section | Predicted (beats) | Observed | ± |
|---|---|---|---|
| 50 empty stations | 50.000 | 50.001 | 0.006 |
| 30 stations at 8 sarn | 25.809 | 25.800 | 0.004 |
| 120 empty stations | 120.000 | 120.000 | 0.006 |
| 20 stations at 25 sarn | 13.510 | 13.516 | 0.002 |
| 180 empty stations | 180.000 | 179.996 | 0.009 |

The two sarn sections differ from prediction by 0.009 and 0.006 beats, two to three standard errors each. That is the size of the fit's own residuals, so I count the test as passed, with the functional form as the likely place for improvement.

## 4. Predictions
1. **Circuit laps shorten with sarn.** An empty circuit should lap in 200.0 beats. With 20 sarn on 40 stations the lap should take 188.8 beats.
2. **Locality.** A kiv's speed on empty stations should be exactly v₀ however much sarn lies elsewhere.
3. **Order does not matter.** Rearranging the same sarn among stations a kiv crosses leaves its total journey time unchanged.

## 5. Limits
The form of v(s) is a fit, not a derivation; a different saturating curve might do as well. The law says nothing about sarn itself, which it treats as staying where it was put.
