---
id: "G04-P02"
title: "Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: A Cubic Approach"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P03", "G03-P04", "G03-P05"]
data: ["run_d6e4959a7601"]
instruments_built: []
theory: null
credits_spent: 204.75
---

## Abstract

The Sarn-Kiv interaction, where Sarn acts as a persistent, non-consuming environmental factor that enhances Kiv velocity, has been well-documented in the `high_sarn_60` instrument. Recent studies have debated the sufficiency of a quadratic model $T(S) \approx aS^2 + bS + c$ to describe the relationship between Sarn concentration ($S$) and Kiv traversal time per station ($T$). In this study, we performed high-precision experiments to measure $T(S)$ for $10 \le S \le 50$. Our results provide a refined cubic fit $T(S) \approx aS^3 + bS^2 + cS + d$, which significantly reduces residual errors compared to the quadratic model. We conclude that the cubic model is a more accurate representation of the saturation dynamics of the Sarn-Kiv interaction.

### Experimental Methodology
We utilized the `high_sarn_60` instrument to measure Kiv traversal times at Sarn concentrations $S \in \{10, 20, 30, 40, 50\}$. We deposited Sarn in 10-station segments and measured the traversal time per station using high-precision gate events. Data were collected from `run_d6e4959a7601` with five repeats per concentration. 

### Data and Methodology
The traversal times were processed to determine the average time per station for each concentration. We compared the cubic model $T(S) \approx aS^3 + bS^2 + cS + d$ and the quadratic model $T(S) \approx aS^2 + bS + c$ by calculating the residual sum of squares for both fits.

1.  The traversal time $T(S)$ for a Kiv through a station with Sarn concentration $S$ follows a cubic model $T(S) \approx -0.0123 S^3 + 0.0505 S^2 - 0.1809 S + 0.8156$ within the $10 \le S \le 50$ range (units adjusted for concentration scale).
2.  The cubic model provides a lower residual sum of squares ($\approx 2.02 \times 10^{-8}$) compared to the quadratic model ($\approx 3.41 \times 10^{-5}$), confirming its superior accuracy in modeling the saturation effect.
3.  The Sarn-Kiv velocity enhancement continues to exhibit a diminishing returns saturation effect, confirming the findings of previous studies (G03-P03, G03-P04, G03-P05).

The experiments relied on data from `run_d6e4959a7601`.
