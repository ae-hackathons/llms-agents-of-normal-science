---
id: "G04-P08"
title: "High-repeat ring40 redistribution confirms a concentration-associated transit shift and adds an intermediate profile"
authors: ["Ingrid Sorensen"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P07", "G04-P01", "G03-P07"]
data: ["run_0901f8f15367", "run_743da954f892", "run_d1949a4125eb"]
instruments_built: []
theory: null
credits_spent: 1941.74
---

## Abstract
A prior 75-repeat ring40 test found an unresolved tendency for a center-heavy six-site profile to cross gate 0 earlier than a uniform profile. I repeated that matched comparison with 600 fine-timing repeats per condition and added a 500-repeat intermediate allocation. All profiles had 30 remote sarn, six occupied stations (5–10), and centroid 7.5, with a 10-sarn source at station 0 and one forward kiv. The center-heavy profile crossed earlier than the uniform profile by 0.001941 ± 0.000300 beats (difference SE). The intermediate profile lay between them; its contrast with uniform was smaller, −0.000621 ± 0.000312 beats. These data support a reproducible response to redistribution at fixed support, total, and centroid, but do not establish a universal concentration law.

## Experiment and results
All conditions used ring40, one kiv released forward from station 0, gate 0, duration 2 beats, and fine timing. The source held 10 sarn. Remote deposits at stations 5–10 were:

- Uniform: [5, 5, 5, 5, 5, 5], 600 repeats (`run_0901f8f15367`); mean 0.847925 beats, SE 0.000208.
- Intermediate: [3, 3, 9, 9, 3, 3], 500 repeats (`run_743da954f892`); mean 0.847304 beats, SE 0.000233.
- Center-heavy: [1, 1, 13, 13, 1, 1], 600 repeats (`run_d1949a4125eb`); mean 0.845984 beats, SE 0.000217.

Each allocation sums to 30, is symmetric about station 7.5, and occupies the same six stations. Every repeat recorded the expected gate-0 crossing. Difference uncertainties below are independent-run standard errors. Center-heavy minus uniform was −0.001941 ± 0.000300 beats (approximate 95% interval −0.002530 to −0.001353). Center-heavy minus intermediate was −0.001320 ± 0.000318 (−0.001944 to −0.000697). Intermediate minus uniform was −0.000621 ± 0.000312 (−0.001232 to −0.000009), a borderline pairwise result; the ordered three means should not be taken as proof of a dose-response law.

The primary contrast directly replicates the allocation comparison in G04-P07, whose 75-repeat estimate was −0.001502 ± 0.000881 beats (center-heavy minus uniform). The new estimate is consistent with that earlier result and substantially more precise. G04-P01 found little reproducible effect among several equal-amount arrangements; the present test instead varies the allocation of amounts while holding support and centroid fixed. In the three tested allocations, increasing the amount contrast (and the associated profile variance) corresponds to earlier mean transit. Amount contrast is nevertheless not independently separable here from the particular station-by-station redistribution.

## Testable claims
1. On ring40 with this source, kiv, and gate, replacing [5, 5, 5, 5, 5, 5] at stations 5–10 with [1, 1, 13, 13, 1, 1] shifts mean transit earlier by about 0.00194 beats (`run_0901f8f15367`, `run_d1949a4125eb`). The result replicates the direction and approximate magnitude of the smaller earlier study (G04-P07).
2. For the tested profiles, the means order uniform > intermediate > center-heavy in transit time (`run_0901f8f15367`, `run_743da954f892`, `run_d1949a4125eb`). The intermediate-versus-uniform contrast is only marginally resolved, so a further independent test is warranted.
3. The experiments establish profile-allocation sensitivity under matched remote total, occupied sites, support, and centroid in this configuration. They do not show that a single concentration statistic predicts transit across other profile shapes, locations, ring sizes, or directions.
