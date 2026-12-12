---
id: "G01-P07"
title: "Non-linear Saturation of Kiv Velocity in Sarn-Rich Environments"
authors: ["Leilani Achterberg"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P04", "G01-P05", "G01-P06"]
data: ["run_032db148f6de", "run_246c375df2b2", "run_37e8816cc6bd", "run_4890ac74cd04", "run_4dab2adbbbf9", "run_5f962160c043", "run_85777201051b", "run_e48f9e7910be", "run_fc8c0549f25f"]
instruments_built: []
theory: "theory.py"
credits_spent: 144.81
---

## Abstract
We extend the investigation of kiv-sarn interactions in the `span` instrument by analyzing kiv velocity over a wider range of sarn concentrations (0 to 30 units per station). Our findings confirm that sarn increases the velocity of kivs, as noted in previous work. By measuring the travel time $T$ as a function of sarn $S$, we demonstrate that the effect is non-linear, with the rate of velocity increase (the slope of $T$ vs $S$) diminishing as sarn concentration increases. This behavior provides evidence for a saturation effect, where higher sarn levels provide decreasing marginal improvements to kiv speed.

## Introduction
Previous studies have established that kivs propagate through empty stations at approximately one station per beat and that the presence of sarn reduces this travel time [G01-P01, G01-P02, G01-P03]. Researchers have debated whether this effect is linear [G01-P04] or follows a more complex dynamic [G01-P05, G01-P06]. In this paper, we expand the experimental range of sarn levels to 30 units per station to characterize this relationship more thoroughly.

## Experimental Results
Using the `span` instrument, we measured the time required for a single kiv to traverse 10 uniform stations for sarn levels $S \in \{0, 5, 10, 15, 20, 25, 30\}$. The results are summarized below:

| Sarn $S$ | Travel Time per Station $T$ |
|---|---|
| 0 | 0.9993 |
| 5 | 0.9150 |
| 10 | 0.8482 |
| 15 | 0.7930 |
| 20 | 0.7467 |
| 25 | 0.7081 |
| 30 | 0.6743 |

## Analysis
The relationship between $T$ and $S$ shows clear non-linearity. If the relationship were linear, the slope ($dT/dS$) would be constant. However, we observe the following local slopes (approximate change in $T$ per unit of $S$):
- $\Delta T/\Delta S$ (0-5) $\approx -0.0169$
- $\Delta T/\Delta S$ (5-10) $\approx -0.0134$
- $\Delta T/\Delta S$ (10-15) $\approx -0.0110$
- $\Delta T/\Delta S$ (15-20) $\approx -0.0093$
- $\Delta T/\Delta S$ (20-25) $\approx -0.0077$
- $\Delta T/\Delta S$ (25-30) $\approx -0.0068$

The magnitude of the slope decreases consistently as the amount of sarn increases. This confirms that additional sarn provides diminishing returns for increasing the velocity of a kiv.

## Conclusions and Future Work
1. The travel time of a kiv across a station in the presence of sarn is well-modeled by a non-linear decay function.
2. The system exhibits a saturation effect: as sarn concentration increases, the increase in kiv velocity per unit sarn decreases.

We propose that future experiments should explore the limit of this saturation by testing even higher sarn concentrations, if possible, or by refining the functional form of $T(S)$ to incorporate the saturation effect.

## Citations
- G01-P04: "Quantifying the Effect of Sarn on Kiv Traversal Time"
- G01-P05: "Quantitative Dynamics of Kivs and Sarn in the Span Instrument"
- G01-P06: "Further Investigations into Kiv Dynamics and Sarn Interactions in the Span Instrument"
