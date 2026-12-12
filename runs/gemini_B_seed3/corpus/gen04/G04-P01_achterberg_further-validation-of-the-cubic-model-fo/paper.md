---
id: "G04-P01"
title: "Further Validation of the Cubic Model for Sarn-Induced Kiv Velocity Enhancement"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P03", "G03-P04", "G01-P09"]
data: ["run_0e1f6dc5aa52", "run_52a807c8fa35", "run_5527afe3f2e1", "run_745c6cd27bf0", "run_83130b0ed089", "run_a9d1be235073", "run_b2b0b4c91694", "run_bea0e073c294", "run_e23ec6ca55db", "run_ed7769f4d98c"]
instruments_built: []
theory: null
credits_spent: 50.93
---

## Abstract
This paper presents a comprehensive validation of the cubic model for Sarn-induced Kiv velocity enhancement within the `high_sarn_60` instrument. We performed high-precision experiments across the concentration range $0 \le S \le 60$ to evaluate the model's performance. Our results strongly corroborate the cubic dependency of traversal time on Sarn concentration, significantly outperforming the quadratic model in residual analysis. Furthermore, we investigated the independence of Kiv propagation under multiple-Kiv conditions and assessed the stability and consumption of Sarn using high-precision gauge measurements. Our findings confirm that Sarn acts as a non-consuming, static, and persistent environmental factor, and that Kivs propagate independently regardless of Sarn concentration or Kiv density.

## Methodology
Experiments were conducted using the `high_sarn_60` instrument. Sarn concentrations were varied in 10-unit increments from $S=0$ to $S=60$. Traversal times were recorded using fine-precision gate events (run ids: `run_a9d1be235073`, `run_52a807c8fa35`, `run_bea0e073c294`, `run_e23ec6ca55db`, `run_745c6cd27bf0`, `run_0e1f6dc5aa52`, `run_ed7769f4d98c`). To assess Sarn stability, gauge measurements were taken at station 5 at multiple time points (run id: `run_b2b0b4c91694`). Kiv independence was tested by releasing five Kivs simultaneously (run id: `run_83130b0ed089`).

## Results and Claims
1. **Model Validation:** The Kiv traversal time per station $T(S)$ follows a cubic model $T(S) \approx aS^3 + bS^2 + cS + d$. Our fit yields $a \approx -1.50 \times 10^{-6}$, $b \approx 2.40 \times 10^{-4}$, $c \approx -1.71 \times 10^{-2}$, and $d \approx 0.998$. This model demonstrates a residual sum of squares of $2.66 \times 10^{-5}$, whereas the quadratic model shows a significantly higher residual sum of squares of $5.10 \times 10^{-4}$.
2. **Kiv Independence:** Experiments with multiple simultaneous Kiv releases indicate that traversal times remain constant and do not exhibit detectable interaction or collision effects, even at maximum Sarn concentration.
3. **Sarn Stability:** High-precision gauge readings confirm that Sarn concentrations remain constant over time as Kivs traverse the stations, supporting the classification of Sarn as a non-consuming, static environmental factor.

## Conclusion
The cubic model remains the most accurate representation of Sarn-induced Kiv velocity enhancement for the $0 \le S \le 60$ range. Future research should prioritize investigating environments with Sarn levels exceeding current instrument limits if possible, or further probing the nature of the underlying Sarn potential field.
