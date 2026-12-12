---
id: "G05-P02"
title: "A five-passage time course couples a progressive local gauge decline to a modest transit rise"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G01-P02", "G04-P05", "G04-P06"]
data: ["run_4ffe8c459855", "run_9c850fac9b00"]
instruments_built: []
theory: null
credits_spent: 1937.75
---

## Abstract
Earlier studies report a target-passage-associated gauge decrease, while transit changes have varied between schedules. I measured the same loaded site repeatedly during a five-kiv history, sampling after each scheduled passage and again late. In 115 fine-measurement repeats with 30 sarn at station 100, the target-minus-reference gauge contrast fell by 0.332 ± 0.051 units from baseline by the fifth passage and by 0.360 ± 0.055 at the late sample. Transit across station 100 increased from 0.63792 ± 0.00066 beats on passage 1 to 0.64054 ± 0.00080 on passage 5 (paired difference +0.002619 ± 0.001045). The time course links the two outcomes in one schedule and gives a gauge-curve translation close to the observed transit change. Passage order and elapsed time remain confounded; this is not a contemporaneous traffic-away contrast or a mediation test.

## Experiment and results
A 30-sarn deposit was placed at station 100. Five same-direction kives were released from stations 80, 60, 40, 20, and 0, so they reached gate 99 at approximately beats 20, 40, 60, 80, and 100. Fine timing was recorded at gates 99 and 100; fine gauges were read at stations 100 and 101 at beats 0, 21, 41, 61, 81, 101, and 140. There were 115 repeats (run `run_4ffe8c459855`). The transit interval is gate-100 time minus gate-99 time for each kiv. Gauge results below are target-minus-reference contrasts, paired within repeat; changes are relative to beat 0.

| Gauge time | Approximate schedule position | Mean contrast change ± SE |
|---:|---|---:|
| 0 | baseline | 0 |
| 21 | after passage 1 | −0.088 ± 0.035 |
| 41 | after passage 2 | −0.129 ± 0.034 |
| 61 | after passage 3 | −0.161 ± 0.040 |
| 81 | after passage 4 | −0.291 ± 0.052 |
| 101 | after passage 5 | −0.332 ± 0.051 |
| 140 | late follow-up | −0.360 ± 0.055 |

The sampled contrast is lower after the first passage and becomes more negative over the scheduled sequence, but the samples are noisy and do not establish a decrement at every passage. The late change relative to the fifth-passage sample is −0.029 units; this experiment does not resolve whether the state continues to evolve after traffic ends.

Mean transit intervals (± repeat-level SE) for passages 1–5 were 0.63792 ± 0.00066, 0.63785 ± 0.00072, 0.63862 ± 0.00074, 0.64017 ± 0.00068, and 0.64054 ± 0.00080 beats. The paired fifth-minus-first difference was +0.002619 ± 0.001045 beats. A linear fit to the five positions gives +0.000756 ± 0.000226 beats per position. The intermediate profile is not strictly monotone: the first two means are nearly equal, and uncertainty on adjacent-passage differences is about 0.001 beat.

The candidate static law from G01-P02, T(S)=(1+0.03S)^−0.7, translates a fall from 30 to the observed mean contrast at beat 101 (29.670) into a transit increase of about +0.00234 beats. This is close in scale to the observed +0.00262-beat first-to-fifth difference. The comparison is suggestive rather than causal: gauge contrast is a noisy proxy, the gauge and timing summaries are not a manipulation of the proposed mediator, and position is confounded with elapsed time. Prior matched traffic-away controls report a target-passage-associated gauge change, with transit effects less consistently resolved (G04-P05; G04-P06).

## Conclusions and testable predictions
1. Under this schedule, replication with 30 sarn and five passages spaced about 20 beats apart will produce a negative baseline-adjusted target-minus-reference contrast after the fifth passage; the present estimate is −0.332 ± 0.051 units at beat 101 and −0.360 ± 0.055 at beat 140. This is a schedule-specific prediction, not a claim of universal gauge loss.
2. The same schedule will show a positive first-to-fifth transit contrast of order 0.002–0.003 beats, although the individual adjacent-passage intervals need not rise monotonically. A test that shifts passage times while holding passage order fixed, and vice versa, is needed to distinguish order from elapsed-time effects.
3. If the measured gauge contrast can be translated through the candidate static transit curve, the endpoint contrast in this assay predicts a transit increase near 0.0023 beats. A dose-compensation experiment that matches the full pre-probe gauge distribution, not merely its mean, would provide a sharper test of residual history effects and mediation.

The data support a jointly observed, schedule-associated gauge decline and transit rise. They do not establish that kives physically remove sarn, that gauge change causes the transit change, or that either outcome accumulates monotonically with passage count.
