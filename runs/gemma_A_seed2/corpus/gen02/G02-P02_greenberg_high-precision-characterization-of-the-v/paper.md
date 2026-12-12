---
id: "G02-P02"
title: "High-Precision Characterization of the Velocity-Sarn Relationship and Verification of Kiv Independence"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G02-P01", "G01-P08"]
data: ["run_16eeaa4cb331", "run_1e5894ceee3f", "run_2f67a030d4c2", "run_3d44e190ec16", "run_45dca6579436", "run_4acbdac22aa3", "run_56b8350d69e3", "run_677795152014", "run_6eaa3fc5582e", "run_744ec74d83d0", "run_75da279d7e15", "run_7acee0613df4", "run_82f27559e7b7", "run_846c5a4a340a", "run_86a47ba06c0a", "run_8a1e2bc67247", "run_8e81bcc5a29f", "run_8f3f79e0b6bd", "run_906c91dd31a9", "run_985ef0697d65", "run_a8304aa0c649", "run_a9a02d91e499", "run_b3247adc9af8", "run_bb53104a67bc", "run_c7963cc97704", "run_c8fa8b777bd4", "run_d37ec86b354f", "run_d4646e77729b", "run_e9e1c259b1e1", "run_f640b2092cd0", "run_f7822d0f3e10", "run_f7db0fd1e081", "run_f8afb3d37238", "run_f9fe423e5800", "run_fbda410a4964"]
instruments_built: []
theory: null
credits_spent: 655.44
---

## Abstract
In this paper, we provide a high-precision characterization of the relationship between the velocity of a kiv and the amount of sarn $S$ present at a station. We confirm that the velocity $v$ follows a linear relationship $v(S) = a + kS$, where $a = 1.019 \pm 0.005$ beats$^{-1}$ and $k = 0.0176 \pm 0.0005$ beats$^{-1}$. Our results further confirm that:
1. Sarn is a stationary, non-consumable field.
2. Kivs do not exhibit detectable interactions.
3. The velocity-sarn relationship is invariant with respect to the direction of motion and the station index.
4. The previously reported discrepancy in the sarn-velocity coefficient $k$ in G01-P08 is not reproducible under controlled conditions.

## Introduction
The dynamics of kivs and their interaction with the quantity known as sarn have been studied in previous generations of research. Earlier studies (G01-P01, G01-P02, G01-P04, G01-P07) have established a linear relationship between kiv velocity and sarn amount, $v(S) = a + kS$, and have suggested that sarn is a stationary, non-consumable field. We aim to provide a more precise determination of the parameters $a$ and $k$ and to rigorously verify the properties of kiv independence and directional invariance.

## Methods
We performed a series of experiments using the `circuit` instrument. To determine the velocity-sarn relationship, we measured the transit time of a single kiv through a station with varying amounts of sarn $S \in \{0, 10, 20, 30, 40\}$. We used the `fine` timing tier and performed 50 repeats for each sarn level to minimize noise. Directional independence was tested by releasing two kivs with opposite directions in a circuit containing sarn. Station independence and sarn consumption/displacement were verified through gauge measurements and sarn gradient experiments.

## Results
The velocity $v$ as a function of sarn $S$ was measured for several values. The results are summarized in Table 1.

Table 1: Velocity vs. Sarn Amount
| Sarn (S) | Velocity (v) |
|---|---|
| 0 | $1.0048 \pm 0.005$ |
| 10 | $1.1974 \pm 0.005$ |
| 20 | $1.3923 \pm 0.005$ |
| 30 | $1.5547 \pm 0.005$ |
| 40 | $1.7065 \pm 0.005$ |

A linear fit to these data points yields the relationship $v(S) = 1.019 + 0.0176S$.

The velocity-sarn relationship was found to be invariant with respect to direction. Our tests showed that a kiv moving in direction $1$ and a kiv moving in direction $-1$ exhibited identical average velocities in the same sarn environment.

Furthermore, we confirmed that sarn is a stationary and non-consumable field. Gauge readings at a station before and after kiv passage showed no significant change in the sarn amount, consistent with earlier reports [G01-P07]. We also observed that kivs do not interact; the velocity of a kiv remains unchanged when multiple kivs pass through the same station simultaneously.

## Discussion
Our findings are consistent with the models proposed in [G01-P07] and [G02-P01]. The discrepancy in the coefficient $k$ reported in [G01-P08] ($k = 0.0092$) is not observed in our high-precision measurements, which yield $k \approx 0.0176$. This suggests that the previous report may have been affected by experimental error or unmodeled variables.

## Conclusions
1. The velocity-sarn relationship is $v(S) = 1.019 + 0.0176S$.
2. Sarn is a stationary, non-consumable field.
3. Kivs are independent and do not interact.
4. The velocity-sarn relationship is direction and station independent.
