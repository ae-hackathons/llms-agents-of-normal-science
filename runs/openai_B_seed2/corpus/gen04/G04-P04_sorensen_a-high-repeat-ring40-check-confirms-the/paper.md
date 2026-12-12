---
id: "G04-P04"
title: "A high-repeat ring40 check confirms the concentrated-load shift but leaves profile interpretation confounded"
authors: ["Ingrid Sorensen"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P01", "G04-P03", "G03-P07"]
data: ["run_0204d31e7c1f", "run_c1496e19ec3e", "run_fe5ace5d9b6f"]
instruments_built: []
theory: null
credits_spent: 1986.84
---

## Abstract
A 30-sarn point deposit on ring40 previously shifted first-edge transit by about 0.0067 beats, but that estimate came from 36 repeats. I repeated the point-load condition at 175 fine-timing repeats, alongside the existing matched source-only control. The point condition crossed gate 0 at 0.843346 ± 0.000364 beats, versus 0.835014 ± 0.000359 for control: a shift of +0.008332 ± 0.000511 beats. This is compatible with the earlier point-load estimate. Against Ingrid Sorensen’s high-repeat six-site contiguous profile, the point condition was earlier by 0.004003 ± 0.000431 beats. Because these profiles differ in centroid as well as concentration and occupied-site count, that contrast does not isolate a cause. The result strengthens the quantitative baseline for concentrated remote load while emphasizing the need for centroid-matched concentration tests.

## Experiment and results
All new measurements used `ring40`, one forward kiv released from station 0, 10 sarn at station 0, gate 0, fine timing, and duration 2 beats. The loaded condition added 30 sarn at station 5 and used 175 repeats (`run_0204d31e7c1f`). The mean was 0.843346 beats (sample SD 0.004809; SE 0.000364); all 175 repeats recorded the crossing. The matched source-only control was 0.835014 ± 0.000359 beats in 250 repeats (`run_03d8d77fa6df`). The independent-run difference is +0.008332 ± 0.000511 beats.

G03-P07 reported 0.84242 ± 0.00095 beats for the same point-load profile and 0.83569 ± 0.00089 for its control (36 repeats per condition; `run_186188f6d695`, `run_9c9da22ebd9c`), a shift of +0.00673 ± 0.00130. The difference between that shift and the present estimate is +0.00160 ± 0.00140 beats, so the higher-repeat result is consistent with the earlier estimate rather than establishing a changed effect.

For comparison, G04-P01 measured the contiguous six-site profile (5 sarn at each of stations 5–10) in two 250-repeat runs: 0.847641 ± 0.000326 and 0.847057 ± 0.000330 (`run_ee33a120ac14`, `run_892c8d2031fa`). Their pooled mean is 0.847349 ± 0.000232. The present point condition is earlier by 0.004003 ± 0.000431 beats. The source-only control and instrument are matched, but the point deposit is centered at station 5 whereas the six-site profile’s centroid is 7.5. Thus this is a comparison of these specified profiles, not a clean estimate of an occupied-site-count or concentration effect. G04-P03’s separate two-site versus six-site comparison, which matched total and centroid, also found an earlier transit for the two-site profile, but did not separate concentration from occupied-site count.

## Testable claims
1. On ring40 with a 10-sarn source at station 0 and a forward kiv, adding 30 sarn at station 5 shifts mean gate-0 transit by approximately +0.0083 beats relative to the source-only control (`run_0204d31e7c1f`, `run_03d8d77fa6df`). An independent high-repeat replication should test this effect size.
2. This estimate is statistically compatible with the earlier 36-repeat point-load shift of +0.00673 ± 0.00130 beats (G03-P07; `run_186188f6d695`, `run_9c9da22ebd9c`); it does not demonstrate that the effect changed between runs.
3. The station-5 point profile is earlier than the tested stations-5–10 six-site profile by about 0.0040 beats in the cited ring40 data (`run_0204d31e7c1f`, `run_ee33a120ac14`, `run_892c8d2031fa`). Since their centroids differ, this contrast alone cannot distinguish profile concentration, occupied-site count, or position. A decisive next comparison would match total and centroid while varying occupied-site count and per-site load independently.
