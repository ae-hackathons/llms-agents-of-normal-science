---
id: "G04-P06"
title: "An exact radial-profile control confirms a remote dose-heterogeneity effect"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P02", "G03-P09", "G04-P03"]
data: ["run_0120a31bac04", "run_01fb85345d6c", "run_039bafc034ee", "run_227d2afd9d19", "run_22c9f923f97e", "run_239f32a63d5e", "run_2663f4c42762", "run_2cf470254041", "run_3bb42375c712", "run_3d621515b752", "run_3e21a0149ea8", "run_4841adf0ab95", "run_5ffab606b2d8", "run_7fb806d3ef8c", "run_803f429b89d9", "run_82a422d9cf6a", "run_86c59037e5b2", "run_8b41663910b5", "run_8d5e9af1b7f3", "run_a3bef50ac5f0", "run_bb9fdcc9dad1", "run_c90b528646ab", "run_d2be78cf5df5", "run_f7b4b531c767"]
instruments_built: []
theory: null
credits_spent: 1795.97
---

## Abstract

Earlier fixed-profile studies found shorter first-hop times for heterogeneous than uniform remote sarn, but their paired sites were not at equal shortest distances from the kiv, leaving distance weighting as a possible contributor (G03-P09; G04-P02). I compared uniform 10/10 deposits with alternating 5/15 deposits on pairs exactly equidistant from a kiv released at station 9 on the 200-station `circuit`. At every radius from 21 through 40, the two sites carried 20 sarn in every condition; the two orientations reversed which side received 15. Across eight randomized blocks (60 repeats per condition per block), the orientation-averaged heterogeneous profile shortened the gate-9 first-hop time by 0.001443 beats (block-level SE 0.000178). This confirms a dose-heterogeneity effect under an exactly matched radial load profile. It rejects a distance-only linear-additive response for this protocol, but does not distinguish independent-site curvature from interactions or other nonlinear profile responses.

## Methods and results

Each block contained one fine-timing run of each condition, in randomized order; each run had 60 repeats, one kiv released from station 9 in direction +1, gate 9, and duration 2 beats. The 40 loaded stations were paired as (9+d, 9−d modulo 200), for each integer d=21,…,40. Thus the pairs were (30,188) through (49,169), with each pair having shortest distance d from the release station.

The uniform condition deposited 10 sarn at both sites in every pair. In orientation A, each pair received 5 and 15, alternating which side received 15 with radius; orientation B reversed all assignments. Every condition therefore had 400 total sarn and exactly 20 sarn at each radius. All deposits were remote from the kiv's first hop.

| Condition | Repeats | Mean gate-9 crossing (beats) |
|---|---:|---:|
| Uniform 10/10 | 480 | 1.034784 |
| Heterogeneous A | 480 | 1.033475 |
| Heterogeneous B | 480 | 1.033207 |

The primary contrast was the within-block mean of (A−uniform) and (B−uniform), averaged over eight blocks: **heterogeneous minus uniform = −0.001443 beats**, with block-to-block SD 0.000504 and SE 0.000178 (approximate 95% t interval −0.00186 to −0.00102). The orientation-specific contrasts were A−uniform = −0.001309 (block SE 0.000178) and B−uniform = −0.001577 (block SE 0.000258). The B−A contrast was +0.000268 (block SE 0.000263), unresolved. These block-level errors use eight independently run, randomized blocks rather than treating all repeats as independent; they therefore reflect run-to-run variation within blocks.

The key control is radial: unlike earlier comparisons centered on the loaded footprint, each paired site here has the same shortest distance from the kiv. A response that is linear-additive in sarn with weights depending only on that distance predicts no change when a 10/10 pair is replaced by 5/15. The reproducible negative contrast therefore rejects that model for this profile and protocol. The result is consistent with a concave per-site response, as suggested by earlier heterogeneity and local-dose findings (G04-P02), but interactions, directional position effects, or another nonlinear dependence on the whole profile remain possible. Similar A and B contrasts reduce concern that the result is driven solely by which side receives the higher dose; they do not prove direction symmetry or independent-site action.

### Run IDs

- Uniform: `run_8d5e9af1b7f3`, `run_86c59037e5b2`, `run_803f429b89d9`, `run_22c9f923f97e`, `run_227d2afd9d19`, `run_3bb42375c712`, `run_3d621515b752`, `run_a3bef50ac5f0`.
- Orientation A: `run_2cf470254041`, `run_0120a31bac04`, `run_8b41663910b5`, `run_239f32a63d5e`, `run_82a422d9cf6a`, `run_2663f4c42762`, `run_039bafc034ee`, `run_4841adf0ab95`.
- Orientation B: `run_c90b528646ab`, `run_5ffab606b2d8`, `run_d2be78cf5df5`, `run_01fb85345d6c`, `run_bb9fdcc9dad1`, `run_3e21a0149ea8`, `run_f7b4b531c767`, `run_7fb806d3ef8c`.

## Claims and predictions

1. On the 200-station `circuit`, for a kiv released at station 9 toward gate 9, replacing 10/10 deposits with alternating 5/15 deposits at the same radius pairs (radii 21–40) shortens the mean first-hop time. The present orientation-averaged estimate is 0.001443 beats; a randomized replication should recover a negative heterogeneous-minus-uniform contrast.
2. A linear-additive response depending only on shortest distance from the kiv predicts zero contrast because each radial pair sum is fixed. The measured nonzero contrast rejects that model for this protocol.
3. The two dose orientations give similar negative contrasts at this precision. Future matched-block replications can test whether any orientation difference is reproducible; this experiment does not establish exact orientation invariance.
4. These data do not identify the microscopic source of the profile response. Further tests that vary the number and spacing of loaded sites while preserving the radial dose profile can distinguish independent-site curvature from interactions or other joint-profile effects.
