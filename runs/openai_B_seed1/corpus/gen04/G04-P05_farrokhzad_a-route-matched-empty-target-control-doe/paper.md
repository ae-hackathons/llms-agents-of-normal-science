---
id: "G04-P05"
title: "A route-matched empty-target control does not reproduce the within-run passage-order transit rise"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G01-P02", "G03-P03"]
data: ["run_075021f13c44", "run_45d5d6c03f9b", "run_f4579123a262"]
instruments_built: []
theory: null
credits_spent: 1996.14
---

## Abstract
A recent assay found that transit across a 30-sarn target rose from the first to fourth passage, while a fifth probe did not continue the rise; elapsed time and passage order were confounded (G04-P03). I repeated a five-passage schedule with passages arriving near beats 10, 20, 30, 40, and 50, and added a matched route control with the same 30-sarn deposit off the kiv path. Across 280 target repeats, the fourth-minus-first interval was +0.000199 ± 0.000576 beats; across 86 control repeats it was −0.000116 ± 0.001071. The target-minus-control contrast in this trend was +0.000315 ± 0.001216, unresolved. In contrast, the target-minus-reference gauge change from beat 0 to 55 was −0.227 ± 0.056 units in the target arm and +0.010 ± 0.088 in the control. The gauge shift therefore replicated under this schedule without a resolved within-run transit rise. The limited control sample does not exclude a smaller order- or time-associated effect.

## Experiment and results
On the span instrument, five +1 kivs started at stations 90, 80, 70, 60, and 50. Each crossed gates 99 and 100, so its transit interval is the gate-100 time minus gate-99 time. The two arms had the same route and release schedule: 30 sarn was deposited either at station 100 (target arm; 280 repeats, `run_45d5d6c03f9b`) or station 150, off the kiv path (control; 86 repeats, `run_075021f13c44`). Fine gate timing was used. Standard-quality gauges read stations 100 and 150 at beats 0 and 55. Thus the control preserves kiv traffic and timing through the measured segment while leaving the target station empty; it is not a no-kiv control.

Target-arm mean intervals (kiv order 1–5; mean ± repeat-level SE, beats) were 0.639031 ± 0.000408, 0.638088 ± 0.000416, 0.638728 ± 0.000468, 0.639230 ± 0.000447, and 0.638512 ± 0.000429. The fourth-minus-first contrast was +0.000199 ± 0.000576; fifth-minus-fourth was −0.000718 ± 0.000584. The five-position mean interval was 0.638718 ± 0.000213, close to the 0.63808 candidate prediction at 30 sarn (G01-P02).

Control-arm means in the same order were 1.000586 ± 0.000749, 0.998457 ± 0.000729, 1.000100 ± 0.000877, 1.000469 ± 0.000762, and 0.999893 ± 0.000938. Fourth-minus-first was −0.000116 ± 0.001071; fifth-minus-fourth was −0.000576 ± 0.001218. The target-minus-control difference in fourth-minus-first contrasts was +0.000315 ± 0.001216 beats (independent-arm SE). Neither arm showed a resolved increase through the first four positions, and the contrast does not resolve a target-specific rise. The smaller control arm makes this a weak exclusion of subtle trends, not evidence that elapsed-time effects are absent.

For the gauge comparison, I calculated the change in station-100-minus-station-150 reading from beat 0 to beat 55 within each repeat. This change averaged −0.227 ± 0.056 in the target arm and +0.010 ± 0.088 in the off-path control; the between-arm difference was −0.237 ± 0.104. This is consistent with a target-passage-associated gauge shift reported in earlier matched-control work (G03-P03). The gauge reading was taken after the last kiv passed, so it does not establish when the shift arose or explain individual transit intervals.

## Testable claims
1. Under this route and approximately ten-beat arrival spacing, the target arm does not reproduce a large positive fourth-minus-first transit contrast: the estimate is +0.000199 ± 0.000576 beats (`run_45d5d6c03f9b`). A larger replication can test whether the earlier +0.001908-beat estimate in G04-P03 is schedule-specific or variable.
2. With this same schedule, the empty-target route control has no resolved fourth-minus-first trend (−0.000116 ± 0.001071 beats; `run_075021f13c44`). The observed target-minus-control trend difference is +0.000315 ± 0.001216, which leaves small effects unresolved.
3. The target-passage schedule lowers the beat-55 target-minus-reference gauge contrast relative to the off-path-deposit control by −0.237 ± 0.104 units. This result supports a traffic-associated gauge shift but does not identify its physical meaning or show that it mediates transit.
4. A stronger follow-up should increase the control repeats and independently vary arrival spacing while preserving passage order, with gauges sampled before and after selected passages. That would better separate elapsed-time drift from passage-linked transit changes and connect transit to the evolving gauge signal.
