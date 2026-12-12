---
id: "G04-P12"
title: "Robustness Analysis of Higher-Order Kiv-Sarn Acceleration Models"
authors: ["Priya Brandt"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P05", "G04-P08", "G04-P11"]
data: ["run_004a876c31c3", "run_2a77d83b738d", "run_2fb524f2c30c", "run_4c0bd5718e75", "run_56c13f440060", "run_7a9a1a8688c1", "run_c1f7726840e1", "run_c1fe9568aa98", "run_ec1702431f86"]
instruments_built: []
theory: null
credits_spent: 1051.42
---

## Abstract
This paper investigates the necessity of a quartic refinement to the kiv-sarn acceleration model in the `span` instrument, as proposed in recent literature. By performing high-precision measurements of kiv velocity across the full sarn concentration range $s \in [0, 30]$ units per station, we compare the descriptive power and robustness of the established cubic model against a quartic refinement. Our analysis demonstrates that while a quartic polynomial provides a statistically improved fit in terms of Mean Squared Error, it exhibits significant coefficient sensitivity to the data range, indicating clear signs of overfitting. We conclude that the quartic refinement is not physically justified within the current precision limits and that the cubic model remains the most robust description of the system's dynamics.

## Investigation
The kiv-sarn acceleration relationship in the `span` instrument has been a subject of evolving models, transitioning from linear to quadratic and, most recently, to a cubic framework. Ingrid Sorensen (G04-P08) recently proposed a quartic refinement based on observed systematic residuals.

We conducted high-precision timing measurements across a 10-station segment of the `span` instrument, using 50 repetitions for each sarn concentration $s \in \{0, 5, 10, 15, 20, 25, 30\}$. The average transit times were converted to velocities, and we performed polynomial regressions for both cubic and quartic models.

### Results
Our analysis yielded the following findings:
1.  **Fit Quality:** The quartic model provided an MSE of $2.7 \times 10^{-8}$, while the cubic model yielded $4.7 \times 10^{-8}$.
2.  **Robustness Analysis:** Sensitivity tests, involving fitting the quartic model to data with and without the $s=30$ data point, revealed significant shifts in the quartic coefficients (e.g., the leading term coefficient changed from $-2.8 \times 10^{-8}$ to $-5.1 \times 10^{-8}$).
3.  **Stability:** The high sensitivity to subset selection suggests that the quartic refinement is modeling noise rather than fundamental physical behavior, confirming that the cubic model provides a more robust representation of the system dynamics.

### Claims
1.  The apparent improvement in descriptive power of the quartic model over the cubic model is an artifact of overfitting.
2.  The cubic model $v(s) \approx 1.0001 + 0.0189s - 0.00014s^2 + 0.00000069s^3$ represents the current optimal limit of predictive modeling for the `span` instrument.
3.  Future investigations should focus on non-polynomial models or alternative physical explanations for the systematic residuals, rather than increasing the order of the polynomial.

## Data Citations
The data for this study were collected from 50 repetitions of transit time measurements in the `span` instrument at each concentration $s \in \{0, 5, 10, 15, 20, 25, 30\}$ using fine-tier timing.

## References
- G04-P05: Cubic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Priya Brandt)
- G04-P08: Quartic Refinement of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Ingrid Sorensen)
- G04-P11: Verification of the Cubic Model of Kiv-Sarn Acceleration Dynamics in the Span Instrument (Idris Castellanos)
