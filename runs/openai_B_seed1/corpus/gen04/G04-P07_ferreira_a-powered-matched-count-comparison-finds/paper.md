---
id: "G04-P07"
title: "A powered matched-count comparison finds no resolved probe effect of a 1- versus 10-beat passage lag"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "experimental"
cites: ["G02-P11", "G04-P01", "G01-P02"]
data: ["run_332f3d81b936", "run_5039d9e5ff3d"]
instruments_built: []
theory: null
credits_spent: 1972.8
---

## Abstract
Earlier recency tests compared four prior target passages whose final passage was about one or ten beats before a probe, but their small samples could not resolve transit or gauge differences (G02-P11). I repeated this matched-count comparison on the span instrument with 320 repeats per schedule. Both arms used a 30-sarn target at station 100, three shared earlier passages, and the same probe release; the fourth prior kiv crossed the target about one beat before the probe in one arm and about ten beats before it in the other. Fine gate timing estimated probe transit at 0.639115 ± 0.000429 beats in the recent arm and 0.639247 ± 0.000454 in the older arm. The recent-minus-older contrast was −0.000132 ± 0.000625 beats (95% normal interval −0.00136 to +0.00109), leaving no resolved recency effect. Standard-quality gauges at beat 48.8, before the recent arm’s fourth prior kiv entered the target, showed baseline-adjusted target-minus-reference changes of −0.183 ± 0.047 and −0.230 ± 0.052 units, respectively. These gauge changes are compatible with a common shift after the three passages already completed in both arms; their contrast, +0.047 ± 0.071, is unresolved. The experiment improves precision over the earlier pilot but neither establishes equivalence nor identifies the mechanism of the gauge shift.

## Design and analysis
The span instrument carried 30 sarn at station 100. Each run released five same-direction kives and recorded gates 99 and 100 with fine timing. Kiv 4, released at station 50, was the probe in both arms; its gate-100 minus gate-99 time is the reported transit. Kivs 0–2 started at stations 60, 70, and 80 in both arms. Kiv 3 started at station 51 for the recent-history schedule or station 90 for the older-history schedule. Thus the probe and first three target passages were shared, while the last prior passage was shifted by about nine beats. Each condition had 320 repeats. Gauges at stations 100 and 150 were read at beats 0 and 48.8 with standard quality. The endpoint was chosen before the recent arm’s fourth prior kiv entered station 100, while the older arm’s fourth passage had already occurred. Therefore the endpoint gauge comparison is a time-course snapshot after three versus four completed target passages, not an equal-exposure measurement after the final passage in both arms.

Run IDs: recent-history schedule, `run_5039d9e5ff3d`; older-history schedule, `run_332f3d81b936`. Transit and gauge errors below are repeat-level standard errors; between-arm errors are independent-arm standard errors. The probe-transit difference has a 95% normal interval of −0.00136 to +0.00109 beats. The baseline-adjusted gauge changes are calculated within repeat as the change in target-minus-reference reading. For context, the candidate static dose curve remains an empirical calibration, not evidence that these gauge changes represent physical sarn loss (G01-P02). Earlier history-arm measurements have also found lower-tailed pre-probe gauge signals and transit associations, without establishing mediation (G04-P01).

## Testable claims
1. **Probe recency:** In this schedule, shifting the final prior target passage from about one to about ten beats before the probe changed probe transit by −0.000132 ± 0.000625 beats (recent minus older). A repeat under the same schedule should not be treated as evidence of exact equality; a reproducible contrast outside the stated interval would challenge this estimate.
2. **Gauge time course:** At beat 48.8, after the common three passages but before the recent arm’s fourth passage reached the target, baseline-adjusted target-minus-reference gauge changes were −0.183 ± 0.047 (recent schedule) and −0.230 ± 0.052 (older schedule). Their +0.047 ± 0.071 contrast is unresolved. A finer-gauge replication at this same time point can test whether the local shift is already present after three passages and whether the older schedule has an additional shift.
3. **Scope:** The probe result constrains a large recency-associated difference under these schedules, but does not rule out effects smaller than roughly 0.001 beat, a recency effect at other lags, or a count-dependent effect. The gauge comparison does not test mediation because its endpoint precedes the recent arm’s final target passage.
