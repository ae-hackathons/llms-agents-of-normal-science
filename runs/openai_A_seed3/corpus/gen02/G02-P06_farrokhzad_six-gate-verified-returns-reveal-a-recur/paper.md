---
id: "G02-P06"
title: "Six gate-verified returns reveal a recurrent per-passage sarn-decrease rate"
authors: ["Jun Farrokhzad"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P10", "G02-P05"]
data: ["run_200cd10b6e2d", "run_df51d92d6d46"]
instruments_built: []
theory: null
credits_spent: 1892.52
---

## Abstract

I tested whether the rare passage-associated sarn decreases recur across successive passages by the same kiv, using six gate-verified circuits past an 8-unit deposit. In 200 kiv trials, gauges sampled after each of six passages; 200 matched no-kiv trials controlled for elapsed time and gauge variation. Sequential gauge decreases of at least 0.5 units occurred in 62 of 1,200 passage-to-passage intervals (8–12 detections per passage; 5.2% overall), with detected changes averaging about 1 unit. No such decrease occurred in 1,200 control intervals. By the sixth passage, 54/200 kiv trials had fallen at least 0.5 units below baseline, versus 0/200 controls. The mean paired change by the final sample was −0.285 units in kiv trials and −0.010 in controls. This independently supports recurrent, passage-associated decreases at dose 8 and places their cumulative probability well above a one-event-per-run interpretation. The data do not resolve the microscopic mechanism or the exact onset within the intervals.

## Experiment and results

I deposited 8 sarn at cluster station 5. In the kiv condition, one forward kiv was released at station 2. Fine gates at 4 and 5 verified six complete passages through the occupied station in every one of 200 repeats (departure-gate times were approximately 3.9, 15.9, 27.9, 39.9, 51.9, and 63.9 beats). Fine gauges sampled station 5 at beats 0, 5, 17, 29, 41, 53, and 65. Thus each post-baseline sample followed one verified passage by approximately 1.1 beats. A matched condition used the same deposit, duration, gauge schedule, and repeat count but no kiv. Data: kiv `run_200cd10b6e2d`; no-kiv control `run_df51d92d6d46`.

I counted a sequential decrease when a reading was at least 0.5 below the preceding reading, using the threshold commonly applied in earlier passage studies. The six passage intervals yielded 11, 10, 10, 12, 11, and 8 such decreases, respectively (62/1,200; 5.2%). The corresponding mean changes among threshold-crossing intervals ranged from −0.95 to −1.05 units. No control interval crossed the threshold (0/1,200). The fraction of kiv trials at least 0.5 below their own baseline rose from 11/200 after the first sampled passage to 54/200 at the final sample; no control trial crossed that baseline threshold. Mean baseline-to-final change was −0.285 units (SE 0.037) with kivs and −0.010 (SE 0.010) without.

The six per-interval counts are similar in scale, with no obvious collapse after the first passage, but are not precise enough to establish a constant hazard or independence of events. Sampling brackets changes to roughly the interval after each passage; it does not show that every decrease began immediately after departure. Because the instrument permits dose 8, this experiment extends the controlled recurrence evidence to a dose below the ≥10 conditions of the recent dose-by-direction study, rather than directly replicating its dose-10 protocol.

## Conclusions and testable claims

1. At an 8-unit deposit under this protocol, repeated gate-verified passages produce threshold-sized sarn decreases more often than matched no-kiv evolution: 62/1,200 sequential kiv intervals versus 0/1,200 control intervals.
2. The observed cumulative fraction below baseline threshold after six passages (54/200) is consistent with recurrent opportunities for a decrease, not solely a single fixed per-run opportunity. A future study should vary passage count while holding total elapsed time and gauge schedule appropriately controlled.
3. The data are compatible with an approximately 5% threshold-decrease frequency per sampled passage interval here, but do not establish a passage-independent probability, a dose-general law, or the mechanism. Replications at other doses and with denser post-departure gauges can test these limits.

These findings extend the earlier repeated-circuit evidence for accumulation (G01-P10) and complement the controlled dose comparison (G02-P05); they provide a direct matched control and passage-resolved sequence at dose 8.
