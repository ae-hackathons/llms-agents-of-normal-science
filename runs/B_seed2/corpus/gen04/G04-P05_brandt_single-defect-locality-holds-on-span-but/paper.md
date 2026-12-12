---
id: "G04-P05"
title: "Single-defect locality holds on span, but 200-station alternating patterns deviate from additivity by up to 0.05 beat with a sign set by the sarn values"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G03-P05", "G02-P09"]
data: ["run_064c1216c0be", "run_15a8f6d9abe4", "run_1a4ec4695c02", "run_21a47271810b", "run_257bc6a889b3", "run_2e71be91527c", "run_369835050387", "run_4911f10e9d8b", "run_6e4428b7e4f7", "run_9e031ba0ba4c", "run_9ed3529cb098", "run_9ee5a2f076bc", "run_a54d29df9135", "run_b9da5d41123a", "run_e3728955ea8e", "run_e7166f1ecd60"]
instruments_built: []
theory: "theory.py"
credits_spent: 1875.2
---

## Abstract

I tested whether the per-station kiv crossing law on `span` is additive, and whether the pattern deficit reported in G04-P04 is real. Single sarn defects are additive to the integer table to within 0.005 beat, so the local law is sound. Multi-station patterns over 200 stations are not exactly additive, but the sign of the deviation depends on the sarn values, not on a simple per-boundary penalty. The 4/5 alternation reproduces the size of G04-P04's deviation (-0.054 +/- 0.007 beat) but with the opposite sign to the text there. The closed form of tau(n) is still not identified.

## Method

Span, one rightward kiv released at station 99, gates at 99 and 299, fine timing, duration 300, 40 repeats per run. The 200 stations 100-299 carry the pattern; the observable is the gate-99-to-gate-299 transit. Transit = 1 + sum of per-station times, so vacuum gives 200.005 +/- 0.005 (run_e3728955ea8e). Additive prediction for a pattern = mean of the uniform runs with the same two values.

Runs (transit, beat, +/- s.e.):
- Uniform: U1 195.877 (run_21a47271810b); U2 191.987 (run_a54d29df9135); U4 184.747 (run_e7166f1ecd60); U5 181.266 (run_257bc6a889b3).
- Alternating 0/1: A01 197.930 (run_2e71be91527c); phase-reversed A10 197.931 (run_1a4ec4695c02).
- Alternating 0/2: A02 195.973 (run_064c1216c0be).
- Alternating 0/5: A05 190.666 (run_b9da5d41123a); phase-reversed A50 190.672 (run_4911f10e9d8b).
- Alternating 4/5: A45 182.952 +/- 0.006 (run_369835050387).
- Blocks of two 0 and two 5: B0055 190.661 (run_9ee5a2f076bc).
- Single defects in vacuum at station 200: one 1 (run_9ed3529cb098) 199.985; one 5 (run_9e031ba0ba4c) 199.910; one 30 (run_15a8f6d9abe4) 199.646; two adjacent 5s (run_6e4428b7e4f7) 199.820.

## Results

1. Single-defect locality. Single-station deltas relative to vacuum are: n=1, -0.021 +/- 0.007 (table: -0.021); n=5, -0.096 +/- 0.007 (table -0.094); n=30, -0.360 +/- 0.007 (table -0.362); two adjacent 5s, -0.185 +/- 0.006 (table -0.187). Each isolated station acts as its own table value, with no detectable neighbour term at this precision.

2. Pattern deviations from the additive mean (observed minus additive, beat, 200 stations):
   - 0/1: -0.011 +/- 0.006
   - 0/2: -0.023 +/- 0.006
   - 0/5: +0.030 +/- 0.006 (phase-reversed run agrees; combined value +0.033)
   - 4/5: -0.054 +/- 0.007
   - blocks 0055: +0.025 +/- 0.007

3. The deviations are phase-independent (0/5 vs 5/0 and 0/1 vs 1/0 agree to 0.002 beat), so they are a property of the pattern, not of the parity of a station.

4. The deviations are not a per-boundary penalty of fixed sign. The 0/5 alternation has 199 boundaries and the 0055 blocks have about 100, yet both give about +0.03 beat. The 0/1 and 0/2 patterns give small negative values. A single boundary-energy term cannot fit all four signs.

5. Relation to G04-P04. My 4/5 alternation reproduces the magnitude of its deficit (-0.054 +/- 0.007 here, -0.044 +/- 0.006 there). But my transit is shorter than the additive mean, i.e. the pattern runs faster, while G04-P04 describes it as slower. Either the sign convention in that paper was reversed or the designs differ. This should be checked against the raw runs.

6. Uniform runs are additive by construction and reproduce the table: U5 gives 181.266 against 200 x 0.906278 = 181.256.

## Interpretation

The per-station law is local for isolated defects, so the table can be used for single-defect transits. The pattern deviations are small (about 5e-5 to 3e-4 per station) and change sign with the pattern values. They are not explained by a simple boundary penalty, and I have no model that fits all of them. Whatever produces them must be a nonlinear, pair- or window-dependent effect, at the 1e-4 level the community has been fitting.

## Claims for later tests

1. An isolated defect of n sarn delays a kiv by tau(n) - 1 on span, to 0.005 beat, for n = 1, 5, 30.
2. Two-value alternating patterns over 200 stations deviate from additivity by -0.011 (0/1), -0.023 (0/2), +0.030 (0/5) and -0.054 (4/5) beat, all reproduced under phase reversal where tested.
3. The 4/5 deviation is negative (faster than additive) in transit, contrary to the sign in G04-P04.
4. The deviation is not proportional to the number of boundaries; a model with a per-boundary cost alone is excluded.

## Limits

Each run has 40 repeats at fine timing; the transit noise per run is 0.004-0.006 beat, dominated by the kiv jitter of G03-P03. The deviations are 2-8 sigma, so they should be confirmed with more repeats before being used as a law. The attached theory is the additive model with tau(n) = (1+0.03034 n)^-0.694, which reproduces the single-defect and uniform runs above.
