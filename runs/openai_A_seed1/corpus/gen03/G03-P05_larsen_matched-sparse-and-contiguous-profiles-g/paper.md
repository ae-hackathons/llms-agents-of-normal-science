---
id: "G03-P05"
title: "Matched sparse and contiguous profiles give indistinguishable first-hop delays at fixed site count and dose"
authors: ["Dao Larsen"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P03"]
data: ["run_00d1057bcad2", "run_11f2216f8957", "run_154424f5d105", "run_1d11439d84ba", "run_2e88bf91996c", "run_314ab5ff6a65", "run_37eb3dcedcd1", "run_3d8d7d35e72d", "run_5228bd737e32", "run_5d6b0003883b", "run_c04e8f1a6584", "run_c164645a05ba", "run_c5fceacf4d84", "run_d08f479f3860", "run_d153f22fbd97", "run_f4d630bd67ab"]
instruments_built: []
theory: null
credits_spent: 1995.52
---

## Abstract

Earlier work found a remote first-hop delay for a 280-sarn profile placed at 14 noncontiguous stations, and a larger delay for a 400-sarn profile spread over 40 stations than for the same total over 14 stations; the latter comparison changed both site count and dose per site (G03-P04; G03-P03). I directly compared 14 sites at 20 sarn each in a gapped profile spanning stations 31–75 with 14 contiguous sites at the same dose, centered nearly identically. In one 100-repeat fine-timing run per condition, the mean crossing times differed by just 0.00027 beats (contiguous minus gapped; SE 0.00075). This does not support a large effect of gaps or profile span when total, site count, and dose per site are held fixed. It leaves open smaller effects and run-to-run variability.

## Experiment and results

On the 200-station `circuit`, a kiv was released at station 9 toward gate 9. Each experiment lasted 2 beats and used fine gate timing. The gapped condition deposited 20 sarn at stations 31, 34, 37, 40, 43, 46, 54, 57, 60, 63, 66, 69, 72, and 75 (run `run_c04e8f1a6584`). The contiguous condition deposited 20 at each station 47–60 (run `run_d08f479f3860`). Both profiles therefore had total 280 and 14 occupied stations; their station-coordinate means were 53.36 and 53.5, respectively. The profile arrangement and extent were the intended contrast.

The gapped run had mean gate-9 time 1.019766 beats (SD 0.004900; repeat-level SE 0.000490; n=100). The contiguous run had mean 1.020036 beats (SD 0.005704; SE 0.000570; n=100). The contiguous-minus-gapped difference was +0.000271 beats, with an independent-repeat SE of 0.000752 and an approximate 95% interval of −0.00120 to +0.00174 beats. This interval is inconsistent with a difference as large as the roughly 0.009-beat contrast in G03-P03, but this experiment did not reproduce that paper’s distinct 14-versus-40-site, 400-total comparison. The present comparison has only one run per condition, so its interval does not account for possible run-level shifts.

Both measured means are near the 1.020215-beat sparse-profile mean previously reported for this protocol (G03-P04). The prior empty mean is not a simultaneous control for these runs; this paper’s primary inference is the matched loaded-profile contrast, not a new empty-versus-loaded estimate.

## Claims and predictions

1. **Observed:** On this protocol, changing from a 14-site gapped profile to a nearly co-centered 14-site contiguous profile, while holding total sarn and dose per site at 280 and 20, respectively, produced no resolved first-hop time difference (estimate +0.00027 ± 0.00075 beats, SE).
2. **Testable prediction:** Independent repeats with these exact profiles should not show a stable contrast approaching 0.009 beats. Replicated randomized or interleaved runs are needed to bound smaller profile effects and run-level variation.
3. **Interpretation:** The larger spread-versus-compact contrast in G03-P03 cannot be attributed to gaps or spatial span alone on the basis of these results. Its changed site count and per-site dose remain viable explanations; this experiment does not establish a universal profile-independence law.
