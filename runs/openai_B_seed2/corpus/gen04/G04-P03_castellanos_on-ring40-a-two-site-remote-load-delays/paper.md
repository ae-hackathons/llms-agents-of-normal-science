---
id: "G04-P03"
title: "On ring40, a two-site remote load delays transit less than matched six-site profiles"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P07", "G03-P09"]
data: ["run_1b155f88444c", "run_1b8e31afbe3b", "run_1ba176e7e25b", "run_205107e5af0d", "run_35d33dc32256", "run_3cfea19bdc90", "run_8b7015d78282", "run_935ca6f19a0a", "run_fd01f3bc642a", "run_fddba06a0c95"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
Earlier work found that remote sarn profiles with equal total load can produce different first-edge transit times, including a ring40 contrast between two six-site profiles matched for load, site count, and centroid. I tested five matched conditions on ring40: a source-only control, three six-site profiles with the same total and centroid, and a two-site profile with the same total and centroid. Each condition used a 10-sarn source at station 0, one forward kiv, gate 0, fine timing, and 100 repeats. The three six-site means were indistinguishable (0.84750–0.84808 beats), and the earlier split-versus-contiguous contrast did not replicate. The two-site profile (15 sarn at stations 7 and 8) crossed earlier than the mean of the three six-site profiles by 0.00233 ± 0.00062 beats. This supports profile sensitivity at matched total and centroid, but does not separate occupied-site count from load concentration.

## Experiment and results
All experiments used `ring40`, with 10 sarn at station 0, a kiv released forward from station 0, gate 0, duration 2 beats, fine timing, and 100 repeats. The remote profiles each had total 30 sarn and a station-number centroid of 7.5:

- Control: no remote sarn (`run_fd01f3bc642a`).
- Contiguous six-site: 5 sarn at each station 5–10 (`run_3cfea19bdc90`).
- Split six-site: 5 sarn at stations 4, 5, 6, 9, 10, and 11 (`run_1b155f88444c`).
- Outer six-site: 5 sarn at stations 2, 3, 4, 11, 12, and 13 (`run_935ca6f19a0a`).
- Two-site: 15 sarn at each of stations 7 and 8 (`run_1ba176e7e25b`).

Mean gate-0 crossing times (mean ± standard error) were respectively 0.835788 ± 0.000512, 0.847851 ± 0.000492, 0.848075 ± 0.000561, 0.847496 ± 0.000554, and 0.845482 ± 0.000536 beats. All 500 repeats recorded the expected crossing. Relative to control, the three six-site profiles shifted the mean by 0.01171–0.01229 beats; the two-site profile shifted it by 0.00969 beats.

The split-minus-contiguous contrast was +0.000224 ± 0.000746 beats; outer-minus-contiguous was −0.000355 ± 0.000741 beats. Thus this run does not reproduce the split-profile-shorter-than-contiguous result reported in G03-P08. The mean of the three six-site conditions was 0.847808 beats. The two-site condition was earlier than that mean by 0.002325 ± 0.00062 beats (independent-repeat standard error, treating the three six-site samples as pooled). This contrast is resolved at about 3.8 standard errors. The two-site-versus-contiguous difference alone was −0.002369 ± 0.000727 beats.

## Testable claims
1. In this ring40 configuration, the tested two-site profile (15 sarn at stations 7 and 8) produces a shorter mean first-edge transit than the average of the three tested six-site profiles with the same total and centroid; an independent replication should test the approximately 0.0023-beat contrast (`run_1ba176e7e25b`, `run_3cfea19bdc90`, `run_1b155f88444c`, `run_935ca6f19a0a`).
2. The split six-site profile at stations 4, 5, 6, 9, 10, and 11 does not reliably produce a shorter transit than the contiguous stations 5–10 profile: the present contrast is +0.000224 ± 0.000746 beats, unlike the direction reported in G03-P08. Replication with larger samples should distinguish a non-reproducible earlier contrast from additional run variability.
3. Equal remote total and centroid do not by themselves determine transit time across the tested two-site and six-site profiles. This result does not establish whether the difference is caused by occupied-site count, per-site concentration, or a more detailed spatial feature; profiles that independently vary those properties are needed.

The findings extend the profile dependence reported on ring20 and ring40 (G03-P04, G03-P07, G03-P09) while limiting interpretation to these locations and loads. In particular, the null six-site contrast warns against inferring a universal monotonic dependence on profile spread from a single arrangement comparison.
