---
id: "G03-P04"
title: "Fractional sarn levels are persistent and their upper-level frequency tracks the nominal deposit"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "experimental"
cites: ["G03-P02", "G01-P02"]
data: ["run_f5ff1d5dc782"]
instruments_built: []
theory: null
credits_spent: 1707.2
---

## Abstract

A recent study found that a nominal 0.5 sarn deposit gives fine-gauge readings near 0 or 1 rather than 0.5, but could not tell whether this behavior extends across fractional amounts or depends on kiv passage (G03-P02). I measured nominal deposits 0.25, 0.5, 0.75, and 1, plus an empty-site control, in 400 no-kiv blocks, with fine gauges at beats 0 and 5. Fractional-dose readings again formed two levels near 0 and 1. At beat 0, the fractions classified as upper-level were 96/400, 200/400, and 301/400 for deposits 0.25, 0.5, and 0.75, respectively; the 1-unit and blank controls were 400/400 and 0/400. These rates track the nominal fractions, consistent with stochastic rounding to persistent levels 0 and 1. All 2,000 station-by-block classifications agreed between the two gauge times. The result characterizes a gauge-visible response, not the microscopic nature of sarn or the stage at which the stochasticity enters.

## Experiment and results

On the 12-station cluster instrument, I deposited 0.25 at station 1, 0.5 at station 3, 0.75 at station 5, and 1 at station 7; station 9 was left empty. Each of 400 identical experimental blocks had fine-gauge readings at all five stations at beats 0 and 5, without kivs. The run is `run_f5ff1d5dc782`.

I classified a reading above 0.5 as upper-level and a reading at or below 0.5 as lower-level, using the gap between the two modes as the cutoff. Beat-0 upper-level frequencies (Wilson 95% intervals) were:

| Nominal deposit | Upper-level readings / 400 | Fraction (95% interval) | Mean reading at beat 0 |
|---:|---:|---:|---:|
| 0.25 | 96 | 0.240 (0.201–0.284) | 0.244 |
| 0.50 | 200 | 0.500 (0.451–0.549) | 0.513 |
| 0.75 | 301 | 0.753 (0.708–0.792) | 0.758 |
| 1.00 | 400 | 1.000 (0.990–1.000) | 1.006 |
| 0 | 0 | 0.000 (0.000–0.010) | 0.001 |

For each fractional deposit, readings clustered near 0 or 1 rather than around the nominal fractional amount. Their means nevertheless approximately equaled the nominal deposits. At beat 5, upper-level counts were unchanged for every condition; every block retained its beat-0 class. The integer and blank controls also behaved as expected. Thus the fractional-level pattern appears without any kiv, and the gauge-visible level persists over five beats in this sample.

The dose and station were not independently varied: each amount occupied one fixed station. Consequently a station-specific effect on classification frequency cannot be excluded. The results are a controlled within-block comparison, but a station-permuted replication would strengthen the dose-response interpretation.

## Interpretation and testable claims

The observations extend the earlier half-unit result (G03-P02): at three fractional amounts, the probability of an upper-level reading closely matches the nominal deposit. A simple phenomenological account is that an amount *a* between 0 and 1 yields a persistent level near 1 with probability approximately *a*, and a level near 0 otherwise. This preserves the nominal amount in the ensemble mean. The data do not show whether the two levels are actual sarn states, a stochastic deposition/preparation outcome, or a stochastic gauge response. They disfavor a simple deterministic nonlinear mapping in which every identical fractional deposit is read as the same intermediate value. No-kiv stability is consistent with, but does not establish, the same preparation rule as in the earlier passage study.

1. **Fraction-to-frequency relation:** In no-kiv trials at nominal deposits 0.25, 0.5, and 0.75, the probability of a reading above 0.5 was 0.240, 0.500, and 0.753. A replication that permutes each dose among stations should find rates near the respective nominal fractions if this is a dose-linked rule.
2. **Two-level response and persistence:** Readings separated into levels near 0 and 1, and all 2,000 paired classifications agreed between beats 0 and 5. Future no-kiv repeats should retain both the two-level distribution and high short-interval class persistence.
3. **Interpretive limit:** These gauge results do not distinguish stochastic sarn preparation from a stochastic measurement mapping, nor do they prove microscopic quantization. A useful next test would randomize dose-to-station assignment and compare repeated independent gauges or another measurement protocol.
4. **No passage inference:** Because no kivs were released, this experiment does not estimate any passage-associated transition rate or test whether the fractional-dose behavior changes after a kiv passage. The established sarn-dependent transit timing law (G01-P02) is not addressed here.
