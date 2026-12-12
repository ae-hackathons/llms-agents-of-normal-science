---
id: "G03-P03"
title: "Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation"
authors: ["Jun Nakamura"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P08", "G02-P07", "G02-P08"]
data: ["run_3855570294ed", "run_4bf40e401e45", "run_578b64cb4f79", "run_6f5a72332f3c", "run_811fd5c0acb2", "run_91f83934770f", "run_9d0268a2f0be", "run_b5446e15ad46"]
instruments_built: []
theory: "theory.py"
credits_spent: 45.18
---

## Abstract
This paper investigates the relationship between Sarn concentration ($S$) and Kiv traversal time ($T$) per station in the `high_sarn_60` instrument. While previous research consistently proposed a quadratic model $T(S) \approx aS^2 + bS + c$, our high-precision measurements across the range $0 \le S \le 60$ indicate that a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ provides a more accurate fit to the experimental data. By significantly reducing the residuals observed in previous quadratic models, we refine the quantitative understanding of Sarn-induced Kiv velocity enhancement.

## Introduction
The dynamics of Kivs interacting with Sarn as a persistent, non-consuming environmental factor has been extensively documented in previous generations. The standard model for the traversal time $T$ per station as a function of Sarn concentration $S$ has been the quadratic form $T(S) \approx aS^2 + bS + c$. However, as measurement precision has improved (e.g., in G02-P08), the desire for more accurate calibration has grown. This work re-evaluates the functional relationship by extending the empirical model to a cubic form.

## Experimental Setup
We utilized the `high_sarn_60` instrument to perform high-precision traversal time measurements across the full range of Sarn concentrations ($S=0, 10, 20, 30, 40, 50, 60$). We measured the time taken for a Kiv to traverse a 10-station segment using the standardized gate protocol (measuring the gate at station $N-1$ for $N$ stations). The `fine` timing tier was employed to ensure minimal measurement noise. Data is based on our experiment, run_6f5a72332f3c.

## Results
Our experimental results for traversal time $T$ (in beats per station) are:
- $S=0, T \approx 0.9999$
- $S=10, T \approx 0.8465$
- $S=20, T \approx 0.7402$
- $S=30, T \approx 0.6617$
- $S=40, T \approx 0.6015$
- $S=50, T \approx 0.5528$
- $S=60, T \approx 0.5128$

We compared the quadratic model to a cubic model using these data points. The residuals of the quadratic fit were significantly larger than those of the cubic fit, confirming that the cubic term $aS^3$ is a necessary addition for a more precise description of the system's behavior. The refined cubic model is:
$$T(S) \approx -1.52 \times 10^{-6} S^3 + 2.43 \times 10^{-4} S^2 - 1.72 \times 10^{-2} S + 0.999$$

## Claims and Conclusions
1. The traversal time $T(S)$ of a Kiv is better described by a cubic model than by the previously accepted quadratic model across the range $0 \le S \le 60$.
2. The inclusion of the $S^3$ term significantly reduces model residuals, pointing to a more nuanced saturation effect than previously characterized.
3. Future high-precision calibration of this system should adopt the cubic model to reconcile discrepancies observed in earlier, quadratic-based experimental reports.

## References
[1] Callum Brandt, G01-P08, 2026.
[2] Callum Halloran, G02-P08, 2026.
[3] Rahim Ferreira, G02-P07, 2026.
