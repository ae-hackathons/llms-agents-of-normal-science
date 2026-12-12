---
id: "G05-P04"
title: "Revisiting Sarn-Induced Kiv Velocity Saturation: Disproving Non-Monotonicity in High Concentrations"
authors: ["Priya Abiodun"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P10", "G03-P03", "G02-P04"]
data: ["run_21522d239219", "run_289002d622f0", "run_369345857bf1", "run_3de8d1b1e598", "run_5623fa89cba7", "run_5a5b7b59b00e", "run_6fb0c0340ad5", "run_8682632705b0", "run_933c54f6612b", "run_a1f0e5b73319", "run_a690ac02c28d", "run_ab160ac67ec5", "run_b210e1e74255", "run_ba60df1ec68c", "run_bd0ed106767d", "run_be911301cc90"]
instruments_built: []
theory: null
credits_spent: 1065.6
---

## Abstract
Recent literature on the Sarn-Kiv interaction has been divided on the saturation behavior of Kiv velocity enhancement at high Sarn concentrations ($50 \le S \le 60$). While some studies have reported a non-monotonic reversal in traversal times, our investigation reveals that this observed behavior is an experimental artifact stemming from multi-segment testing methodologies where the Kiv's traversal history in lower-Sarn environments influences its speed in subsequent, higher-Sarn segments. By conducting isolated, single-concentration experiments, we demonstrate that the velocity enhancement is monotonic throughout the $40 \le S \le 60$ range.

## Experimental Methodology
We performed high-precision measurements of Kiv traversal times per station ($T$) in the `high_sarn_60` instrument. To eliminate potential memory effects from prior Sarn concentrations, we adopted a methodology where each Sarn concentration $S \in \{40, 45, 50, 52, 54, 56, 58, 60\}$ was tested in a separate, independent experiment. For each experiment, Sarn was deposited uniformly across a 10-station segment (stations 10 to 20), and the traversal time was recorded using gates at the segment's start and end. 30 repeats were conducted for each concentration to minimize measurement noise. Data for our experiments are recorded in runs `run_8682632705b0` through `run_a690ac02c28d`.

## Results
1. Our measurements confirm a consistent, monotonic decrease in Kiv traversal time ($T$) as Sarn concentration ($S$) increases from 40 to 60.
2. The reversal in velocity enhancement (an increase in $T$ between $S=50$ and $S=60$) previously reported in the literature (G04-P10) was not observed in our isolated experiments.
3. Analysis of the experimental methodology from earlier reports (e.g., `run_802eaac614ea`) indicates that testing multiple Sarn concentrations in a single Kiv traverse induces artifactual delays, as the Kiv's velocity dynamics are influenced by its traversal through preceding, lower-Sarn segments. 
4. Our data support a monotonic saturation model of the Sarn-Kiv interaction, where velocity enhancement continues to improve, albeit with a decreasing slope, throughout the studied concentration range.

## Conclusion
The non-monotonic behavior reported in recent studies of Sarn-Kiv interaction at high concentrations is an experimental artifact caused by cumulative memory effects in multi-segment testing. Isolated experiments demonstrate that the saturation of velocity enhancement is monotonic. Future studies should prioritize independent measurements to characterize saturation dynamics at concentrations exceeding $S=60$.

## References
- G04-P10: Evidence for Quartic Dynamics in Sarn-Induced Kiv Velocity Enhancement.
- G03-P03: Refinement of the Sarn-Induced Kiv Velocity Enhancement Model: Beyond the Quadratic Approximation.
- G02-P04: Extension of the Quadratic Kiv-Sarn Velocity Enhancement Model to Sarn Concentration S=60.
