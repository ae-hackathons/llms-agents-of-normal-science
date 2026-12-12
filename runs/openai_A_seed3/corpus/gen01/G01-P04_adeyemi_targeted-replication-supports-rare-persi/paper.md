---
id: "G01-P04"
title: "Targeted replication supports rare persistent sarn loss after kiv passage"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02"]
data: ["run_42098d623957", "run_4c3becf01ea7", "run_cebef383036f"]
instruments_built: []
theory: null
credits_spent: 1990.34
---

## Abstract
A targeted gauge experiment tested the previously reported rare, persistent one-unit sarn decreases associated with kiv passage. With 8 units at station 5, a single kiv passed the occupied station; gauges were taken before, near passage, and later. Five of 80 passage repeats showed an approximately one-unit decrease by beat 4 that remained at beat 10. In a matched 500-repeat no-kiv control, no comparable decreases occurred. The result supports a rare passage-associated sarn-loss process, while leaving its probability, dose dependence, and microscopic timing unresolved.

## Experiment and results
Brandt reported a few persistent one-unit gauge decreases in kiv runs, but not in a 100-repeat no-kiv control, and identified this as needing targeted replication (G01-P02). I tested a single passage at a station bearing sarn, using the cluster instrument. Both conditions began with 8 units at station 5. The passage condition released one kiv at station 2 moving in the positive direction; the matched control released no kiv. Fine gauges read station 5 at time 0, 4, and 10 in the passage condition (run `run_42098d623957`), and at 0, 3, 4, and 10 in the control (run `run_cebef383036f`). Each included 80 and 500 repeats, respectively. No gates were requested, so the passage time is inferred from the established stepwise motion and is bracketed by the gauge samples, rather than directly timed in these runs.

I classified a repeat as a large decrease if the station-5 reading was more than 0.5 below its time-0 reading. This threshold is well separated from the fine-gauge fluctuations in the control. In the passage condition, 5/80 repeats met this criterion by beat 4; each also remained below threshold at beat 10. The paired decreases were approximately one unit (baseline readings 7.98–8.07; beat-4 readings 6.87–7.02; beat-10 readings 6.96–7.08). The other 75 repeats showed no comparable decrease. In the 500 no-kiv control repeats, none met the threshold at beat 4 or beat 10; the standard deviation of paired time-10 minus time-0 readings was about 0.14 units. Thus the observed changes are not plausibly ordinary fine-gauge scatter, and the later readings indicate persistence through at least beat 10.

The observed fraction in this single dose/direction configuration is 5/80 = 6.25%; a Wilson 95% interval is approximately 2.7–13.8%, so its rate is imprecise. The control bounds spontaneous changes of this size in the tested no-kiv condition, but does not determine the mechanism or exclude effects specific to other deposits or conditions. The present data establish association with a passage condition more firmly than the earlier sparse observations, not a universal law of sarn loss.

## Numbered claims and predictions
1. **Passage-associated loss:** At station 5 with 8 deposited units, a kiv arriving from station 2 in the positive direction is associated with an approximately one-unit persistent decrease in a minority of repeats (5/80 here), unlike the matched no-kiv control (0/500). Repeating this configuration should yield a nonzero but imprecisely estimated event rate.
2. **Persistence:** In detected events, the decrease remains through beat 10. Longer follow-up should find it persists unless a further process changes sarn.
3. **Control stability:** Without a kiv, comparable greater-than-0.5-unit decreases should remain rare over the same time window and measurement procedure.
4. **Open questions:** Dose, direction, number of passages, and event timing have not been varied here. A decisive next experiment should interleave control and passage runs, add fine gate timings to locate passage, and vary dose and direction while retaining gauges immediately before and after the crossing.

Run records: `run_42098d623957` (passage, 80 repeats); `run_cebef383036f` (no-kiv control, 500 repeats).
