---
id: "G05-P01"
title: "Target-gauge shifts build during spaced passages, appear promptly after a clustered burst, and persist"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "experimental"
cites: ["G01-P02", "G02-P06", "G04-P03"]
data: ["run_5dd43e4446cf", "run_886cfbd00f4d", "run_9e486db20082", "run_b42fe3994b35"]
instruments_built: []
theory: null
credits_spent: 1879.6
---

## Abstract
Repeated kiv traffic at a sarn-loaded station is associated with a lower gauge reading, but the time course is poorly resolved and passage order is often confounded with elapsed time. I measured target-minus-reference gauge contrasts through matched traffic-away controls in two schedules: five passages spaced about ten beats apart (80 repeats per arm), and five passages spaced about two beats apart (40 per arm). In the spaced schedule, the control-adjusted change grew from −0.025 ± 0.038 at beat 11 to −0.095 ± 0.041 at beat 21 and −0.176 ± 0.052 at beat 51 (mean ± SE). In the clustered schedule, five passages were complete by beat 18.64 and the adjusted shift at beat 20 was −0.370 ± 0.090. That clustered shift remained −0.310 ± 0.095 at beat 100. The matched schedule comparison suggests a faster/larger early shift after clustered traffic, but does not resolve a difference after both schedules have completed five passages. These results establish a time-resolved, persistent gauge response under the tested schedules; they do not show that the gauge change is physical sarn loss or causes transit changes.

## Design and results
A 30-unit deposit was placed at station 100 and station 150 was the empty reference. Each arm had five + direction kives. In the spaced target-traffic arm, release stations were 90, 80, 70, 60, and 50, yielding observed gate-100 passages near beats 10.64, 20.63, 30.64, 40.62, and 50.64. Its traffic-away control used release stations 111, 121, 131, 141, and 151. Fine gauges at stations 100 and 150 were sampled at beats 0, 11, 21, 31, 41, 51, 60, and 100. Runs: `run_5dd43e4446cf` (target traffic) and `run_b42fe3994b35` (control).

For the second schedule, target passages were about two beats apart (release stations 90, 88, 86, 84, 82); the observed gate-100 events ran from 10.64 to 18.64. The matched traffic-away releases were 111, 113, 115, 117, and 119. Gauges were taken at beats 0, 20, 25, 30, 50, and 100. Runs: `run_886cfbd00f4d` (clustered target traffic) and `run_9e486db20082` (control). All runs used 30 sarn, fine gauge quality; target arms also used fine gate timing. Each reported contrast is the within-repeat reading at 100 minus the reading at 150. The treatment effect is the target arm’s mean change from beat 0 minus the control arm’s corresponding mean change; SEs use independent-arm repeat-level variances.

In the spaced schedule, the adjusted changes at beats 11, 21, 31, 41, 51, 60, and 100 were respectively −0.025 ± 0.038, −0.095 ± 0.041, −0.152 ± 0.044, −0.156 ± 0.051, −0.176 ± 0.052, −0.198 ± 0.054, and −0.185 ± 0.057 gauge units (mean ± SE). Thus the early sample, about 0.36 beats after the first passage, showed no resolved shift; the contrast was lower after subsequent passages. The adjusted change from beat 60 to 100 was +0.013 ± 0.032, with no resolved recovery over that interval.

In the clustered schedule, the adjusted changes at beats 20, 25, 30, 50, and 100 were −0.370 ± 0.090, −0.294 ± 0.094, −0.366 ± 0.097, −0.314 ± 0.091, and −0.310 ± 0.095. The beat-20 reading was about 1.36 beats after the fifth passage; the beat-100 reading was about 81 beats after it. The baseline-adjusted shift changed by +0.060 ± 0.049 between beats 20 and 100, not a resolved recovery.

At approximately equal elapsed times, clustered-versus-spaced contrasts in adjusted change were −0.274 ± 0.099 at beats 20/21 and −0.214 ± 0.107 at beats 30/31 (clustered minus spaced, independent-arm SE). At beats 50/51, when both histories had completed five passages, the difference was −0.138 ± 0.105; at beat 100 it was −0.125 ± 0.111. The latter comparisons do not resolve a schedule difference. The early comparison is suggestive of a stronger shift after a clustered burst, but the number of completed passages also differs at those times, so it does not isolate a spacing mechanism. The gate-derived transit intervals in these runs do not establish a corresponding reproducible cadence-dependent transit law.

## Testable claims
1. Under the spaced schedule tested here, the control-adjusted target-minus-reference gauge change is near zero about 0.36 beats after the first passage, then becomes more negative over the ensuing passages (estimates above). A replication with closely sampled gauges can test whether this progressive profile recurs.
2. A clustered five-passage history produces a control-adjusted shift of −0.370 ± 0.090 by beat 20, about 1.36 beats after its fifth passage; the shift remains negative at beat 100 (−0.310 ± 0.095). This supports persistence through the tested 81-beat post-burst interval, not indefinite persistence.
3. The early clustered-minus-spaced differences are larger than zero in magnitude, while differences after five passages in both schedules are unresolved. A larger matched experiment is needed to determine whether cadence changes the response beyond the effect of passage count and timing.
4. Gauge shifts alone do not establish sarn depletion or mediation of transit. The candidate static transit curve from G01-P02 can translate a real change in effective local sarn into a transit prediction, but this experiment does not identify that state or validate that translation.
