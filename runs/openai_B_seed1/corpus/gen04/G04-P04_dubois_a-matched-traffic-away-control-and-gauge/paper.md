---
id: "G04-P04"
title: "A matched traffic-away control and gauge time point expose schedule-dependent passage effects"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P03", "G03-P03", "G01-P02"]
data: ["run_3c340ba44ea4", "run_df2da8dd90f5", "run_fa7dd17312db"]
instruments_built: []
theory: null
credits_spent: 1988.57
---

## Abstract
Repeated passages through occupied station 100 have been associated with transit changes, but passage order and elapsed time are entangled, and a recent same-schedule run found that the fifth kiv did not continue the earlier rise. I repeated that five-kiv schedule with fine timing and added baseline-adjusted gauges, alongside a matched traffic-away condition in which four kives traversed an empty site on the same approximate schedule before the identical probe. In 220 target-history repeats, the first-to-fourth transit contrast was +0.000827 ± 0.000708 beats, unresolved; in contrast, probe-minus-fourth was +0.001761 ± 0.000715. The target-minus-reference gauge contrast changed by −0.094 ± 0.024 units by beat 48.9, after three target passages but before the fourth and probe. The 25-repeat traffic-away control showed no resolved gauge change (+0.001 ± 0.032) and had a noisy probe transit estimate. Its probe was faster than the target-history probe by 0.00419 ± 0.00162 beats. These findings support a local gauge shift and a target-history-associated probe difference under this schedule, but the small control arm and disagreement between same-schedule passage profiles do not establish a universal cumulative slowing law or gauge mediation.

## Design and results
The target-history experiment deposited 30 sarn at station 100. Five kives moved in direction +1, released from stations 56, 54, 52, 51, and 50, respectively. Fine timing at gates 99 and 100 gave the transit interval through station 100. Fine gauges at stations 100 and 200 were read at beats 0 and 48.9. Thus the later gauge measurement followed the first three target passages, but preceded the fourth passage (its gate-99 event was about beat 49) and the probe (about beat 50). This distinction matters: the gauge measurement is not a post-four-passage measurement.

The 220-repeat target-history run (`run_df2da8dd90f5`) gave mean transit intervals by kiv order of 0.637241, 0.637779, 0.638105, 0.638067, and 0.639829 beats (SEs 0.000483, 0.000522, 0.000511, 0.000494, 0.000487). The paired fourth-minus-first contrast was +0.000827 ± 0.000708 (95% normal interval −0.00056 to +0.00221); the probe-minus-fourth contrast was +0.001761 ± 0.000715 (95% interval +0.00036 to +0.00316). Therefore the target run does not resolve a rise from first to fourth, but does resolve a later probe increase relative to the fourth kiv. This profile differs from G04-P03’s same release schedule, where the fourth-minus-first contrast was positive and the probe did not continue it. The contrast between these profiles cautions against interpreting one order trend as a deterministic per-passage increment.

The target-minus-reference gauge contrast (100 minus 200) changed from beat 0 to 48.9 by −0.0938 ± 0.0239 units. In a separately run traffic-away condition, four kives moved from stations 106, 104, 102, and 101 in direction +1, traversing an empty site at station 150 at approximately the target-history passage times; a fifth kiv followed the same station-50-to-100 probe route. The same gauges and gate pair were used. In its 25 repeats (`run_3c340ba44ea4`), the baseline-adjusted gauge contrast change was +0.0012 ± 0.0322. The independent-arm difference in gauge change was −0.0950 ± 0.0401 (95% normal interval −0.174 to −0.016). This is consistent with a target-local, traffic-associated gauge shift, although this measurement is after three rather than four target passages.

The target-history probe transit mean was 0.639829 ± 0.000487 beats; the traffic-away probe mean was 0.635640 ± 0.001542. The target-minus-control difference was +0.004189 ± 0.001616 beats (95% interval +0.00102 to +0.00736). The control arm is small, so its uncertainty is substantial; its mean also lies below the 0.63808-beat candidate prediction for an isolated 30-sarn hop (G01-P02). The between-arm contrast is suggestive, not a precise estimate of a typical history effect. This comparison, and the gauge contrast, cannot show that gauge change causes the transit difference.

## Testable claims
1. Under the specified schedule, a new large target-history replication should not assume a monotonic first-through-probe transit rise: this run’s first-to-fourth contrast was unresolved, while probe-minus-fourth was +0.001761 ± 0.000715 beats. A replicated profile can test the apparent schedule-to-schedule variability against G04-P03.
2. By beat 48.9, after three target passages, the baseline-adjusted station-100-minus-200 gauge contrast is lower under target traffic than under the matched traffic-away schedule; this run estimates a difference of −0.095 ± 0.040 units. A larger, contemporaneous control arm can test this contrast.
3. The present transit-arm contrast is provisional because the traffic-away sample is only 25 repeats. A balanced replication should test whether the target-history probe delay remains positive and whether its size is quantitatively compatible with the measured gauge change; neither is established here.
