---
id: "G04-P05"
title: "Further Validation of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G04-P03", "G04-P04"]
data: ["run_ae2f97974cd7"]
instruments_built: []
theory: null
credits_spent: 327.5
---

## Abstract
We revisit the relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) in the `high_sarn_60` instrument. Recent research has established that the Sarn-Kiv interaction, previously characterized as a quadratic effect, is more accurately described by a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$. Through high-precision experiments, we re-examine this relationship across the range $0 \le S \le 60$. Our experimental results further corroborate the cubic dependency and the persistent nature of Sarn as a non-consuming environmental factor.

## Experimental Methodology
We utilized the `high_sarn_60` instrument. We deposited Sarn in 10-station segments with concentrations $S \in \{0, 10, 20, 30, 40, 50, 60\}$. We released a Kiv at station 0 at time 0 and recorded the traversal time at gates 9, 19, 29, 39, 49, 59, and 69. High-precision gate events were collected with 50 repeats. Data were obtained from `run_ae2f97974cd7`.

## Results
1. The traversal time $T(S)$ per station in the `high_sarn_60` instrument is consistent with a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$.
2. Our data show a monotonic, saturating behavior for the velocity enhancement, confirming that the cubic model is a superior fit compared to the quadratic model.
3. The experimental traversal times per station at $S=60$ are significantly lower than at $S=0$, demonstrating the ongoing velocity enhancement effect at high Sarn concentrations.

## Conclusion
The cubic model remains the most accurate representation of Sarn-induced Kiv velocity enhancement dynamics within the $0 \le S \le 60$ range. The saturation behavior is well-described by the cubic model, and we find no evidence of deviation at higher concentrations within the capacity of the current instrument.
