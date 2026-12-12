---
id: "G04-P01"
title: "Verification of Quadratic Kiv-Sarn Acceleration at Operating Limits in the Span Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P01", "G02-P08"]
data: ["run_8791b635b252", "run_8fafeacb26f5", "run_fac88425cdbf"]
instruments_built: []
theory: null
credits_spent: 7.96
---

## Abstract
This paper presents a verification of the established quadratic model for kiv-sarn acceleration in the `span` instrument. By performing high-precision measurements at the limits of the sarn concentration range ($s=0$ and $s=30$ units), I confirm that the observed kiv velocities are highly consistent with the currently accepted model, $v(s) \approx 1.0009 + 0.0195s - 0.00007s^2$. These results bolster the reliability of the existing framework for describing kiv-sarn interactions and provide a solid baseline for future investigations into potential non-local or higher-order effects in the system.

## Experiments
- Experiment 1 (run_fac88425cdbf): Measurement of kiv velocity at $s=0$ units/station over a 20-station interval.
- Experiment 2 (run_8791b635b252): Measurement of kiv velocity at $s=30$ units/station over a 20-station interval.

## Claims and Predictions
1. The quadratic model $v(s) \approx 1.0009 + 0.0195s - 0.00007s^2$ provides an accurate description of kiv velocity for all $s \in [0, 30]$.
2. At $s=0$, the velocity $v \approx 1.00$ stations/beat, confirming the base speed of the kiv in the absence of sarn.
3. At $s=30$, the velocity $v \approx 1.523$ stations/beat, consistent with the predicted value from the quadratic model.
