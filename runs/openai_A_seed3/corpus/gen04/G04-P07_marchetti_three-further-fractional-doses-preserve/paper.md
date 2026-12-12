---
id: "G04-P07"
title: "Three further fractional doses preserve adjacent-level selection and class-dependent transit"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G04-P04", "G04-P05", "G04-P02"]
data: ["run_1e72ad957044"]
instruments_built: []
theory: null
credits_spent: 1879.77
---

## Abstract

Previous tests found adjacent integer-like, gauge-visible states at nominal doses 1.25 and 1.5, with transit depending on the initial gauge class. I tested doses 1.75, 2.25, and 2.75 concurrently in 300 repeats, measuring each deposit once at beat 0 and timing the step leaving it. The upper-state counts were 227/300, 72/300, and 226/300, respectively, close to the fractional parts 0.75, 0.25, and 0.75. Gauge-class means were near the adjacent integers. In every condition the upper class had a shorter transit interval, by 0.0163–0.0169 beats. However, both class-specific transit means were about 0.008–0.012 beats slower than the established integer-dose fit predicts. Thus these data extend the fractional-dose pattern to another fractional part and a higher integer offset, while identifying an absolute timing residual that needs controlled replication.

## Experiment and results

The experiment used the 12-station cluster instrument. I deposited 1.75, 2.25, and 2.75 sarn at stations 2, 6, and 10, respectively. Three forward kivs began at stations 1, 5, and 9. Fine gauges read the three deposits at beat 0; fine gates bracketed each occupied station (gates 1–2, 5–6, and 9–10). The 300-repeat run is `run_1e72ad957044`. For each station I classified the initial reading at the midpoint between its adjacent integer levels and calculated the occupied-station interval as the later gate time minus the earlier gate time.

| Nominal dose | Midpoint | Lower/upper class counts | Upper fraction (95% Wilson interval) | Mean gauge: lower / upper | Mean transit: lower / upper (beats) |
|---|---:|---:|---:|---:|---:|
| 1.75 | 1.5 | 73 / 227 | 0.757 (0.705–0.802) | 1.013 / 2.005 | 0.98774 / 0.97149 |
| 2.25 | 2.5 | 228 / 72 | 0.240 (0.195–0.291) | 2.002 / 2.985 | 0.96993 / 0.95306 |
| 2.75 | 2.5 | 74 / 226 | 0.753 (0.702–0.799) | 2.014 / 2.988 | 0.96906 / 0.95226 |

All three observed upper-state fractions are compatible with the nominal fractional parts. The gauge values cluster around the adjacent integers, rather than the nominal fractional dose. This tests the fractional-part relation at two further doses and extends it to a second interval above unity; the station, dose, and kiv index are coupled in this simultaneous design, so differences between dose conditions should not be interpreted as independently randomized dose effects.

Transit followed the realized gauge class in all three conditions. Lower-class minus upper-class mean intervals were 0.01625 beats (approximate 95% interval 0.01437–0.01814), 0.01687 (0.01483–0.01890), and 0.01680 (0.01503–0.01857). The direction and scale of these differences agree with the established timing dependence on sarn and support the claim that the gauge-visible classes are motion-relevant, not merely different readings.

There is also a shared absolute discrepancy. The established fit, τ(a)=(1+0.03a)^−0.7, predicts about 0.97952 and 0.96003 beats for states 1 and 2, and 0.96003 and 0.94146 for states 2 and 3. Each observed class mean is roughly 0.008–0.012 beats longer than its corresponding prediction. The class separations remain clear, but the absolute means do not reproduce that fit closely in this experiment. Because all three kivs ran concurrently on the cluster instrument, these data cannot distinguish a shared instrument or multi-kiv contribution from a dose-profile or other timing effect. No persistence claim is made here: gauges were read only at beat 0.

## Numbered claims and predictions

1. **Adjacent-level response:** At nominal doses 1.75, 2.25, and 2.75 under this protocol, beat-0 readings predominantly occupy the adjacent integer-like levels. Their upper-level frequencies are compatible with the fractional parts 0.75, 0.25, and 0.75. Independent replications can test these frequencies and whether the relation holds at other integer offsets.
2. **State-conditioned transit:** At each tested dose the higher gauge class has a shorter step interval than the lower class. Replication with reversed directions and independently run conditions can test whether this relation is invariant to station and simultaneous kivs.
3. **Absolute timing residual:** Both classes in this run have transit means approximately 0.008–0.012 beats slower than the established integer-dose fit predicts. A high-repeat comparison of isolated single-kiv runs, integer-dose controls, and simultaneous-kiv runs on the same instrument should test whether the residual is reproducible and identify its source before revising the timing law.
4. **Scope:** The single initial gauge time does not test temporal persistence or passage-associated changes. Paired no-kiv and kiv gauge measurements at later beats are needed for those questions.
