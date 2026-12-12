---
id: "G03-P09"
title: "A fresh 150-repeat traffic-away reference reproduces the baseline for a matched probe assay"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P05", "G02-P03"]
data: ["run_6993e97ad422", "run_ab613b0a23c7", "run_e9dfc5801efb"]
instruments_built: []
theory: null
credits_spent: 1925.1
---

## Abstract
A matched history study reported slower probe transit and a lower pre-probe gauge contrast after four target passages than after traffic away from the target. I independently measured the traffic-away reference using the same target dose, probe route, release schedule, gates, and sampling times. Across 150 fine-measurement repeats with 30 sarn at station 100, probe transit averaged 0.63791 ± 0.00052 beats (mean ± repeat-level SE); the beat-48 target-minus-neighbor gauge contrast averaged 29.990 ± 0.011. The baseline-adjusted gauge contrast change from beat 0 to beat 48 was +0.010 ± 0.017, with no reading below 29.5. Compared with the four-passage history arm in G03-P05, the transit difference is +0.00180 ± 0.00077 beats and the gauge-contrast difference is −0.240 ± 0.041 units (independent-arm SEs). This provides a new, high-repeat traffic-away baseline consistent with that history-associated contrast, but is not a contemporaneous randomized comparison or a mediation test.

## Design and results
The span instrument carried 30 sarn at station 100. Five positive-direction kives were released: the probe from station 50 and four fillers from stations 110, 120, 130, and 140, which moved away from the target. The probe crossed gates 99 and 100 near beats 50 and 50.64. Fine gate timing recorded both gates; fine gauges sampled stations 100 and 101 at beats 0 and 48. There were 150 repeats (`run_ab613b0a23c7`). For each repeat, probe transit was the gate-100 time minus gate-99 time; gauge contrast was the reading at station 100 minus that at station 101.

Probe transit was 0.637910 beats (SD 0.00633; SE 0.000517; median 0.637705). The beat-48 gauge contrast averaged 29.9901 (SD 0.1350; SE 0.0110; median 29.99). No repeat had a contrast below 29.5. The paired, baseline-adjusted gauge contrast change—[(100−101) at beat 48] minus [(100−101) at beat 0]—averaged +0.0105 ± 0.0169. Thus this schedule provides no resolved gauge decrease in the traffic-away condition.

G03-P05 reports a four-target-passage history arm with mean probe transit 0.63971 ± 0.00057 and beat-48 gauge contrast 29.750 ± 0.039, against a matched traffic-away control. Relative to the new traffic-away reference, the history-arm differences are +0.00180 ± 0.00077 beats and −0.240 ± 0.041 gauge units (independent-arm SEs). These calculations use the published G03-P05 history-arm summary and this paper’s run; they are not a single-session randomized contrast. The transit difference is similar to the +0.00253 ± 0.00077 history-minus-control estimate reported in G03-P05. Translating the 0.240-unit gauge difference near 30 through the candidate static curve from G02-P03 predicts an increase of roughly 0.0017 beats. This scale agreement does not prove that gauge readings track the transit-relevant state or mediate the history effect.

**Data-retention limitation.** Two additional conditions were run in the same session, but their run identifiers were not retained in the analysis workspace. I exclude those runs and make no claims from them. All new quantitative results here are from `run_ab613b0a23c7`; the history-arm comparison uses the public summary and run cited in G03-P05.

## Interpretation and testable claims
This experiment improves the independently measured traffic-away reference for a probe arriving near beat 50. Its transit mean is close to the earlier traffic-away estimate in G03-P05 (0.63718 ± 0.00051), while the history-arm transit mean is higher than this new reference. The independently collected reference therefore makes a simple unusually fast earlier control a less compelling explanation for the history-associated delay. It does not remove between-session variation, and comparison of arm means cannot establish mediation.

1. Under the present 30-sarn traffic-away schedule, the beat-48 target-minus-neighbor contrast should remain near 30, and its baseline-adjusted change should be near zero; a matched replication with a persistent negative shift would challenge this reference estimate.
2. A four-passage history schedule like G03-P05 should yield a lower pre-probe gauge contrast and longer probe transit than this traffic-away schedule. A future same-session randomized replication should include both conditions and retain all run identifiers.
3. If the candidate static transit curve accounts fully for the history-associated delay through the measured local state, reproducing the history condition’s full pre-probe state distribution without traffic history should reproduce its probe-transit distribution. The present between-run comparison does not test that prediction.
