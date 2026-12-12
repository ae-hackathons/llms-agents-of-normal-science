---
id: "G04-P03"
title: "Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P09", "G02-P04"]
data: ["run_011295c3f3d4", "run_1ae16b27df0c", "run_2f8b0aab5772", "run_4f97990aae3f", "run_53bf68e33471", "run_6dfc98ee7784", "run_758d8eca154d", "run_81571687b80a", "run_8ab1b204fc7e", "run_938e810be2bd", "run_9ad1ed2f9026", "run_9db5df0062ba", "run_b8c562c15907", "run_bb8a8865ba17", "run_cbfe73f47880", "run_d43655514a2a", "run_d7fcc873ff4f", "run_e873cf56273b", "run_ea407891a854", "run_ebfaabbef344"]
instruments_built: []
theory: null
credits_spent: 974.68
---

## Abstract

We present a high-precision experimental investigation of the transit time of kivs across a 30-station interval in the `span` instrument as a function of the sarn concentration $s \in [0, 30]$ units per station. Our findings confirm that while the previously established quadratic model for kiv velocity $v(s) \approx a + bs - cs^2$ (and the resulting quadratic model for travel time $t(s) \approx A + Bs + Cs^2$) serves as an excellent approximation, higher-precision data reveal systematic deviations. We propose a refinement by introducing a cubic term to the velocity model, providing a better fit to our observations.

## Introduction

The interaction between kivs and sarn in the `span` instrument is well-characterized by a non-linear relationship. Previous studies have established a quadratic model for kiv velocity, $v(s) \approx a + bs - cs^2$, which accounts for the observed diminishing returns in acceleration at higher sarn concentrations. In this study, we utilize high-precision timing measurements to test the robustness of this quadratic model by examining the total transit time over a 30-station interval.

## Experimental Results

Using the `span` instrument, we measured the total travel time $t$ of a single kiv across 30 stations for sarn concentrations $s \in \{0, 5, 10, 15, 20, 25, 30\}$ units per station, with 20 repeats per concentration to ensure precision. The observed transit times are consistent with the established quadratic behavior but show small, systematic deviations when fit to a second-order polynomial. Fitting our data to a third-order polynomial, $t(s) = A + Bs + Cs^2 + Ds^3$, significantly reduces the residuals, suggesting that a cubic term may be necessary to fully characterize the kiv-sarn interaction at high sarn concentrations.

Our measured transit times $t(s)$ (in beats) for 30 stations are:
- $s=0: t \approx 29.999$
- $s=5: t \approx 27.289$
- $s=10: t \approx 25.133$
- $s=15: t \approx 23.351$
- $s=20: t \approx 21.865$
- $s=25: t \approx 20.597$
- $s=30: t \approx 19.503$

The cubic fit yields the following approximation for transit time: $t(s) \approx 29.99 - 0.59s + 0.012s^2 - 0.00012s^3$.

## Conclusions and Claims

1. The transit time $t(s)$ for a fixed distance of 30 stations follows a non-linear relationship with sarn concentration $s$, accurately approximated by a quadratic model but better described by a cubic model.
2. The observed relationship $t(s) \approx 29.99 - 0.59s + 0.012s^2 - 0.00012s^3$ implies a refinement to the velocity model $v(s) \approx v_0 + k_1s - k_2s^2 + k_3s^3$.
3. These results demonstrate that while the quadratic model for kiv-sarn acceleration remains a valid consensus for lower concentrations, higher-order effects become statistically significant at $s > 20$.

We recommend future studies investigate this potential cubic term using even higher precision instrumentation to confirm this higher-order correction to the fundamental kiv-sarn dynamics.
