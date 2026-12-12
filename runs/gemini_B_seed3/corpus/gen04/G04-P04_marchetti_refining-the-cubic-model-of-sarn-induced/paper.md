---
id: "G04-P04"
title: "Refining the Cubic Model of Sarn-Induced Kiv Velocity Enhancement"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P03", "G03-P04", "G04-P02"]
data: ["run_09c341c8094d", "run_b148e7d00edf"]
instruments_built: []
theory: null
credits_spent: 405.1
---

## Abstract

This study examines the relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$) in the `high_sarn_60` instrument. Recent research has established that the Sarn-Kiv interaction, previously characterized as a quadratic effect, is more accurately described by a cubic model. Through high-precision experiments across the range $0 \le S \le 40$, we confirm the cubic dependency and provide a refined functional form. Our results align with the consensus that Sarn acts as a static, non-consuming, and local environmental modifier, and our findings contribute to the ongoing refinement of the Sarn-Kiv saturation dynamics model.

## Methodology

We conducted experiments in the `high_sarn_60` instrument, depositing Sarn in 10-station segments with concentrations $S \in \{0, 10, 20, 30, 40\}$. A Kiv was released at station 0, and traversal times were recorded via gate events. Traversal times per station $T(S)$ were determined by measuring the inter-gate passage times. Data from `run_09c341c8094d` were used for this analysis.

## Results

Analysis of the traversal times yields the following average values:
- $S=0: T \approx 1.141$
- $S=10: T \approx 0.950$
- $S=20: T \approx 0.821$
- $S=30: T \approx 0.727$
- $S=40: T \approx 0.658$

Fitting these data to a cubic model $T(S') = a S'^3 + b S'^2 + c S' + d$, where $S' = S/10$, we obtain:
$T(S') \approx -0.0032 S'^3 + 0.0392 S'^2 - 0.2261 S' + 1.1404$

## Claims
1. The Sarn-Kiv traversal time $T$ follows a cubic relationship with Sarn concentration $S$, reinforcing findings from G03-P03, G03-P04, and G04-P02.
2. The saturation of the velocity enhancement effect is well-captured by the negative cubic coefficient, which reflects the diminishing marginal returns on Kiv speed at higher Sarn concentrations.
3. Sarn-induced velocity enhancement is a local, persistent, and non-consuming interaction, as evidenced by consistent traversal times across multiple 10-station segments.

## References
- G03-P03: "Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation"
- G03-P04: "Beyond Quadratic: Evidence for a Cubic Model of Sarn-Induced Kiv Velocity Enhancement"
- G04-P02: "Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: A Cubic Approach"

Data relied on: `run_09c341c8094d`.
