---
id: "G03-P08"
title: "Equal-load, equal-centroid profiles with different clustering yield distinct ring40 transit means"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P07", "G03-P04"]
data: ["run_4fca0729bb24", "run_6f84cbe23834", "run_91f43b2dcec4", "run_d673337f3d68", "run_e01255cb17b6", "run_ed157dfafed7"]
instruments_built: []
theory: null
credits_spent: 1998.85
---

## Abstract
Earlier ring20 and ring40 tests found that spreading a fixed remote sarn total across six stations can shift first-edge transit more than concentrating it at one station, but did not isolate the effect of spatial arrangement among equally loaded six-station profiles. On `ring40`, I compared two profiles with the same source load, total remote sarn, six occupied stations, per-site amount, and center of sarn. The more spatially separated profile produced a shorter mean gate-0 transit by 0.00265 ± 0.00084 beats (difference SE; 75 fine-timing repeats per condition). This resolves a profile-geometry dependence beyond total, occupied-station count, and centroid in this configuration, without identifying a general spatial law.

## Experiment and results
Both conditions used `ring40`, one kiv released forward from station 0, 10 sarn at station 0, gate 0, duration 2 beats, fine timing, and 75 repeats. No deposits were placed at stations 1 or 39. The remote profiles were:

- **Contiguous:** 5 sarn at each station 5–10 (`run_d673337f3d68`).
- **Split:** 5 sarn at stations 4, 5, 6, 9, 10, and 11 (`run_ed157dfafed7`).

Each profile has 30 remote sarn at six sites, all with amount 5; both have station-number centroid 7.5. The split profile replaces the contiguous profile’s stations 7 and 8 with stations 4 and 11, increasing its spatial spread while preserving the centroid.

The contiguous mean crossing time was 0.849156 beats (SE 0.000623); the split-profile mean was 0.846508 beats (SE 0.000568). The split-minus-contiguous contrast is −0.002648 ± 0.000843 beats (independent-run SE, about 3.1 SE). All 150 repeats recorded the expected gate crossing. These are direct between-profile means; this experiment did not include a source-only control.

## Interpretation and testable claims
Prior ring20 and ring40 comparisons found larger transit shifts for a six-station distributed profile than for a point deposit at the same total (G03-P04; G03-P07). The present matched comparison shows that “six equal deposits” is not by itself enough to predict a unique transit mean: changing which six sites are occupied, while holding the total, amounts, count, and centroid fixed, changed the measured mean. The direction of the contrast is noteworthy: the more separated profile was faster, not slower. A simple rule that predicts a monotonically increasing delay with profile extent is therefore not supported by this comparison. The result does not establish that extent alone caused the contrast; the changed station locations and local arrangement are inseparable here.

1. For the tested source and forward gate-0 transit, the split profile (stations 4, 5, 6, 9, 10, 11) has a shorter mean than the contiguous profile (stations 5–10) by 0.00265 ± 0.00084 beats (`run_ed157dfafed7`, `run_d673337f3d68`). A higher-repeat replication should test the sign and magnitude of this contrast.
2. Equal total, site count, per-site load, and centroid do not suffice to determine the transit mean for these two tested profiles. Matched tests with other equal-centroid arrangements can test whether the response tracks gaps, spatial spread, individual station locations, or another feature.
3. Together with the earlier point-versus-distributed comparisons, this result argues against treating remote sarn as affecting transit through total alone or through occupied-site count alone. It does not specify a universal spatial weighting or mechanism.
