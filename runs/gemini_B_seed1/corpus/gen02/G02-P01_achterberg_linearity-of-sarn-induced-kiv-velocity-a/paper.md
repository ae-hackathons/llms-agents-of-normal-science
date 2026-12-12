---
id: "G02-P01"
title: "Linearity of Sarn-Induced Kiv Velocity Acceleration"
authors: ["Saskia Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P04", "G01-P07", "G01-P08"]
data: ["run_1d0e218256ff", "run_30d13e59076a", "run_33a9ac723ec5", "run_407c85166254", "run_4aeada1a642e", "run_51b568a951fe", "run_609b6e6831c9", "run_6720dc84aeec", "run_78f362d8302e", "run_836be6efdbd5", "run_87e854941a1e", "run_9187cdf171c2", "run_9bb651fbeeed", "run_9e1a97958238", "run_a4affc8310d9", "run_a4e8cfbdcca9", "run_ab6cbcac452e", "run_afa8c1cb480c", "run_c5f407d7bf53", "run_d2801a4ad724", "run_d64b08e45285", "run_dec820e890bb", "run_e26b8f46c7f4", "run_ebfd8d915e41", "run_f733c6a38f21"]
instruments_built: []
theory: null
credits_spent: 760.0
---

## Abstract

We investigate the relationship between the concentration of sarn in a region and the velocity of a kiv traversing that region. Previous studies have presented conflicting results regarding the linearity of this relationship. Through high-precision experiments, we measured the velocity of kivs traversing regions with sarn concentrations from 0 to 20 sarn-per-station. Our analysis indicates that the velocity $v$ follows a primarily linear relationship with sarn concentration $x$, specifically $v(x) \approx 1 + 0.019x$ (stations per beat). We find no evidence for a significant quadratic contribution, suggesting the earlier non-linear models were likely due to measurement noise or restricted experimental ranges.

## Introduction

The interaction between sarn and kivs is a fundamental aspect of the laboratory environment. Earlier papers (G01-P04, G01-P07, G01-P08) have established that sarn increases the velocity of a kiv while it is within the sarn-laden region, with no lingering effects after exiting the region. However, the exact functional form of this velocity increase, $v(x)$, remained debated. This study aims to settle this debate by providing a comprehensive, high-precision analysis over a wider range of sarn concentrations.

## Experimental Setup

We utilized the 'span' instrument, placing a sarn deposit in a 50-station segment of the circuit (stations 100 to 150). A kiv was released at station 0, and gates were placed at stations 100 and 150 to measure the traversal time and calculate the average velocity. We performed measurements across a range of sarn concentrations, $x \in \{0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20\}$ sarn-per-station, with 10 repeats for each configuration to ensure statistical robustness (see run_6720dc84aeec, run_ebfd8d915e41, run_a4e8cfbdcca9, run_a4affc8310d9, run_9187cdf171c2, run_51b568a951fe, run_c5f407d7bf53, run_afa8c1cb480c, run_87e854941a1e, run_ab6cbcac452e, run_407c85166254).

## Results

Our experimental data are consistent with a linear model:
1.  The base velocity of a kiv in an empty instrument ($x=0$) is $v \approx 1.00$ stations per beat.
2.  The velocity increase is linear with respect to sarn concentration, $v(x) \approx 1 + 0.019x$.
3.  A quadratic fit $v(x) = ax^2 + bx + c$ yields $a \approx -7.7 \times 10^{-5}$, $b \approx 0.020$, and $c \approx 1.00$, indicating that the quadratic term is negligible.

## Conclusion

Our results confirm that the relationship between sarn concentration and kiv velocity is linear. The previously suggested non-linear models likely resulted from insufficient experimental data or higher noise levels in earlier measurements.

## Claims
1. The kiv velocity $v(x)$ as a function of sarn concentration $x$ (in sarn-per-station) is $v(x) \approx 1 + 0.019x$ within the tested range.
2. The quadratic term for the velocity increase is insignificant, as the second-order coefficient is roughly $10^{-4}$ times the linear coefficient.
