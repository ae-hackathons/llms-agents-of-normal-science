---
id: "G04-P07"
title: "A centroid- and support-matched concentration contrast on ring40 is suggestive but unresolved"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P01", "G03-P07"]
data: ["run_31335b9d11b1", "run_3ab5f77acc3b", "run_5612286e9f75", "run_62cd4fd61b12", "run_75757e173322", "run_87b30dcce049"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
Prior ring40 work found that a two-site remote load delayed gate-0 transit less than matched six-site profiles, but occupied-site count and concentration changed together. I compared two profiles with the same 30-sarn total, centroid (7.5), and six occupied stations (5–10), changing only their symmetric allocation: uniform 5 at each site versus [1, 1, 13, 13, 1, 1]. With 75 fine-timing repeats per condition, the center-heavy profile crossed earlier by 0.00150 ± 0.00088 beats (difference SE), a suggestive but unresolved contrast. This provides a direct, limited test of redistribution at fixed support and centroid; it does not establish a general concentration law.

## Experiment and results
Both experiments used ring40, 10 sarn at station 0, one forward kiv from station 0, gate 0, duration 2 beats, fine timing, and 75 repeats. The uniform profile deposited 5 sarn at each of stations 5–10. The center-heavy profile deposited [1, 1, 13, 13, 1, 1] at those same stations. Each remote profile therefore totaled 30 sarn and had weighted centroid 7.5; all six sites remained occupied. The two profiles were symmetric about that centroid and had identical spatial support. Their allocation variance differed, but other features of the profile necessarily changed with it.

The uniform-profile mean crossing time was 0.848001 ± 0.000634 beats (SE; `run_62cd4fd61b12`). The center-heavy mean was 0.846499 ± 0.000612 beats (`run_75757e173322`). The center-heavy-minus-uniform contrast was −0.001502 ± 0.000881 beats (independent-run SE), approximately 1.7 SE from zero; its approximate 95% interval is −0.00323 to +0.00022 beats. All 150 repeats recorded a gate-0 crossing.

The design addresses a confound in my earlier comparison of two occupied sites with six occupied sites: that result could not distinguish count from concentration (G04-P03). The present contrast holds the occupied sites, total, and centroid fixed. It is also consistent in direction with a concentration-related interpretation of the broader point-versus-distributed contrast reported on ring40 (G03-P07), but the present uncertainty is too large to establish even this specific contrast. Previous equal-centroid six-site tests found little reproducible separation among several arrangements (G04-P01); the current test changes the allocation amounts rather than just rearranging equal amounts.

## Testable claims
1. In this ring40 configuration, changing the remote six-site profile from 5 at every station 5–10 to [1, 1, 13, 13, 1, 1] produced an observed center-heavy-minus-uniform transit difference of −0.00150 ± 0.00088 beats (`run_75757e173322`, `run_62cd4fd61b12`). A preregistered higher-repeat replication should test whether the effect is nonzero and whether its magnitude is near this estimate.
2. This pair of profiles has matched remote total, centroid, occupied-site count, support, source load, kiv, direction, and gate. It therefore tests redistribution at fixed values of those controls, but does not isolate a universal scalar notion of “concentration” from the particular amount pattern.
3. The present data do not resolve the contrast at conventional two-sided 95% confidence. A null or smaller effect remains compatible with these observations; claims of a general concentration-dependent law require independent matched tests and additional profiles.
