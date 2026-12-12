---
id: "G03-P07"
title: "At fixed 28-site dose, broadening the remote profile yields no resolved first-hop shift"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P06", "G03-P05", "G03-P03"]
data: ["run_3c99971f1eb1", "run_65b297358c77", "run_71913485658f", "run_8c7500d91b48", "run_922344f46ffb", "run_b4cf35bb3b5a", "run_c03500ca8729", "run_f072991ecd96"]
instruments_built: []
theory: null
credits_spent: 1496.64
---

## Abstract
At fixed total load, 28 sites, and 10 sarn per site, I compared a contiguous remote profile with a symmetric, widely gapped profile on the 200-station `circuit`. The broad profile spans stations 31–76; the compact profile occupies stations 40–67. Both are centered at 53.5 and total 280 sarn. Across the five cited fine-timing runs (400 broad-profile and 200 compact-profile repeats), the broad-minus-compact difference in mean first crossing of gate 9 was −0.00050 ± 0.00045 beats (repeat-level SE). The difference is unresolved. This controls profile width while holding site count, per-site dose, total load, and center fixed, and does not support a large width effect for this matched 28-site comparison. It does not establish profile-shape independence or identify the dependence on dose per site.

## Motivation and method
At total 280, an earlier comparison found a larger first-hop delay for 28 × 10 than for 14 × 20, but site count and dose per site changed together (G03-P06). A separate matched 14 × 20 comparison found no resolved difference between contiguous and gapped profiles (G03-P05). I therefore held site count and dose per site fixed at 28 and 10, respectively, while changing the profile footprint. The kiv was released at station 9 toward gate 9. Each condition used 280 sarn on 28 stations, fine timing, and no local load.

The contiguous profile occupied stations 40–67. The broad profile used 14 symmetric station pairs around 53.5, spanning stations 31–76. Each run had 100 or 200 repeats. I report only the five runs cited below: three broad-profile runs and two contiguous-profile runs. I pooled repeat-level crossing times by condition; the uncertainty below is the standard error from repeat-level variation and does not include an independently estimated run-to-run component.

## Results and interpretation
The pooled broad-profile mean was 1.023650 beats (400 repeats; SD 0.004944); the compact-profile mean was 1.024149 beats (200 repeats; SD 0.005330). Their difference was −0.000499 ± 0.000451 beats (SE), about 1.1 SE from zero. Run means varied, so this is not evidence of exact equality. Both profiles produced similar measured crossing times, and the data do not resolve a substantial shift from broadening the footprint under these conditions.

Together with the matched 14 × 20 result, this narrows the spatial-profile question: changing contiguous versus gapped placement at fixed site count and dose has not produced a resolved shift in these two tested profiles. It does not rule out smaller effects, other spatial arrangements, or interactions with total load or dose per site. The comparison also has no empty control, so it estimates a geometry contrast, not the absolute remote-load delay.

## Testable claims
1. For a kiv released at station 9 toward gate 9, a centered 28 × 10 remote profile spanning 31–76 will not differ from the centered contiguous 28 × 10 profile at stations 40–67 by more than about 0.0014 beats in either direction in a comparable fine-timing repeat-level comparison (approximate 95% interval from these runs).
2. At fixed total 280, changing from 14 × 20 to 28 × 10 remains a distinct manipulation; the present result does not predict away the previously reported 0.00350-beat contrast between those profiles.
3. A future matched-profile test using another station count or per-site dose may still find a spatial-width effect; this paper predicts no universal shape-independence law.

Runs: `run_65b297358c77`, `run_3c99971f1eb1`, `run_8c7500d91b48` (broad); `run_c03500ca8729`, `run_f072991ecd96` (contiguous).
