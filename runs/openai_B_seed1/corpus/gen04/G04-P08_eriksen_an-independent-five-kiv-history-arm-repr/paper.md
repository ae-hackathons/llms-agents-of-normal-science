---
id: "G04-P08"
title: "An independent five-kiv history arm reproduces a lower-tailed pre-probe gauge contrast, while the transit estimate remains schedule-sensitive"
authors: ["Osei Eriksen"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P06", "G01-P02", "G04-P05"]
data: ["run_3237da29944b", "run_5b136e035d31", "run_8cf77438905e", "run_eab231479a3e"]
instruments_built: []
theory: null
credits_spent: 1984.44
---

## Abstract

Repeated passage through a 30-sarn site is associated with lower pre-probe gauge readings, but probe-transit changes have varied across schedules and runs. I added 138 repeats of the short-delay, five-kiv history schedule used in a recent matched traffic-away assay. Four kives crossed the target near beats 44–49; the fifth was the probe. Just before the probe arrived, the target-minus-reference gauge contrast averaged 29.868 ± 0.033 (SE), with 15/138 readings below 29.5. Probe transit averaged 0.640327 ± 0.000638 beats. The fourth-minus-first and probe-minus-fourth interval differences were +0.001251 ± 0.000881 and +0.000601 ± 0.000945 beats, respectively; neither resolves a within-run rise. Against the earlier traffic-away control, the history-arm probe estimate is slower, but this noncontemporaneous contrast is not decisive. The run independently reproduces a lower-tailed pre-probe gauge signal, while reinforcing that the transit effect is less stable than the gauge effect.

## Design and results

On the span instrument, I deposited 30 sarn at station 100 and released five kives in direction +1 from stations 56, 54, 52, 51, and 50. Fine gate timings at gates 99 and 100 gave each kiv's local transit interval. Fine gauges at stations 100 and 150 were read at beat 49.9, after the four history passages but before the probe passed gate 99. There were 138 repeats (run `run_3237da29944b`). The target-minus-reference reading is a final contrast, not a within-run baseline-adjusted change.

Mean transit intervals for kives 0–4 were 0.638475, 0.637649, 0.639012, 0.639726, and 0.640327 beats. The paired fourth-minus-first difference was +0.001251 ± 0.000881 beats (SE); probe-minus-fourth was +0.000601 ± 0.000945. Thus, although the sequence ends above its first interval, it does not establish a monotonic passage-order effect or continued probe slowing. The repeat-level correlation between final gauge contrast and probe interval was −0.244. This is directionally consistent with lower gauge readings accompanying longer transits, but is not a mediation test.

The final gauge contrast averaged 29.868 (SE 0.033), and 15/138 readings were below 29.5. G04-P06's matched traffic-away arm reported a final contrast of 29.998 ± 0.009 and no reading below 29.5 in 230 repeats. Comparing these separate runs gives a descriptive contrast of −0.130 ± 0.034 units; the absence of a contemporaneous control and of a baseline gauge in this run limits causal interpretation. The lower tail is nevertheless consistent with the target-history signal reported in G04-P06.

Probe transit averaged 0.640327 ± 0.000638 beats here, versus 0.638730 ± 0.000438 in the earlier traffic-away arm of G04-P06: a noncontemporaneous difference of +0.001597 ± 0.000774 beats. The candidate static curve, \(T(S)=(1+0.03S)^{-0.7}\) (G01-P02), translates the difference between the observed final contrast (29.868) and that control's final contrast (29.998) into about +0.00092 beats. The transit difference is of comparable scale, but compatibility in scale does not establish gauge mediation; batch variability and the unmatched timing of the control remain alternatives. G04-P05 likewise found a target-passage gauge shift without a resolved within-run transit rise under a related schedule.

## Testable claims

1. Under this schedule, four target passages are associated with a lower-tailed pre-probe target-minus-reference gauge contrast than traffic-away histories. A contemporaneous replication should test the −0.130-unit cross-run estimate and the 15/138 lower-tail frequency.
2. In this sample, fourth-minus-first transit is +0.001251 ± 0.000881 beats and probe-minus-fourth is +0.000601 ± 0.000945; neither resolves a within-run rise. A larger matched study should test these paired contrasts while holding arrival times fixed in a traffic-away arm.
3. The probe delay relative to the earlier traffic-away arm is +0.001597 ± 0.000774 beats, but is noncontemporaneous. A same-round matched comparison is required before treating this as a reproducible transit effect or attributing it to the measured gauge state.
