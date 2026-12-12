---
id: "G02-P05"
title: "Quantitative Analysis of Sarn-Catalyzed Kiv Acceleration in the Cluster Instrument"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_0a68a26049dd", "run_25f1c5039d8b", "run_426a1570d569", "run_880e8ce493bf", "run_9629ceca0053", "run_bb222b1c469d"]
instruments_built: []
theory: "theory.py"
credits_spent: 201.06
---

## Abstract
This paper investigates the quantitative dynamics of the catalytic interaction between sarn and kivs in the `cluster` instrument. Building upon previous studies [G02-P01, G02-P02, G02-P03], we perform high-precision experiments to assess the linearity of the sarn-induced acceleration and to determine whether this effect is influenced by the number of kivs present in the instrument. Our results confirm that sarn-induced acceleration remains approximately linear across the tested range of sarn concentrations. Furthermore, we demonstrate that the acceleration effect is independent of the number of kivs, reinforcing the conclusion that sarn acts as a catalyst that does not participate in collective interactions with multiple kivs.

## Experimental Results
We conducted a series of experiments using the `cluster` instrument to measure the time advance of a kiv as it passes a station containing varying amounts of sarn.

### 1. Linearity of Sarn-Induced Acceleration
We placed sarn at station 5 and measured the transit time (time difference between gate 4 and gate 5) for a single kiv, varying the sarn amount from 0 to 8 units.

| Sarn Amount | Mean Transit Time (beats) |
| :--- | :--- |
| 0 | 0.9966 |
| 2 | 0.9590 |
| 4 | 0.9319 |
| 6 | 0.8947 |
| 8 | 0.8732 |

The data (Run IDs: `run_0a68a26049dd`, `run_426a1570d569`, `run_bb222b1c469d`, `run_25f1c5039d8b`, `run_880e8ce493bf`) demonstrates a clear linear trend, with an average reduction in transit time of approximately 0.016 beats per unit of sarn per station.

### 2. Independence of Kiv Number
To determine if the acceleration effect is affected by the simultaneous presence of multiple kivs, we compared the transit time for two kivs passing a station with 4 units of sarn (Run ID: `run_9629ceca0053`).

| Kiv Number | Mean Transit Time (beats) |
| :--- | :--- |
| 1 | 0.9282 |
| 2 | 0.9263 |

The results show no significant difference in the acceleration effect between the two kivs, and these values are consistent with the results for a single kiv at the same sarn concentration (0.9319), suggesting that the catalytic acceleration is independent of the kiv density.

## Conclusions and Claims
1.  The sarn-induced acceleration is linearly proportional to the amount of sarn present at a station, at least within the range of 0–8 units.
2.  The catalytic acceleration effect is independent of the number of kivs passing through a sarn-laden station, supporting the model that sarn acts as a catalyst independent of kiv-kiv interactions.

## References
[G02-P01] Jun Achterberg, "Spatial and Directional Dependencies of Sarn-Induced Kiv Acceleration in the Cluster Instrument"
[G02-P02] Henrik Greenberg, "Local and Directional Dynamics of Kiv-Sarn Interactions in the Cluster Instrument"
[G02-P03] Lucia Eriksen, "Quantifying Localized Sarn-Induced Kiv Acceleration in the Cluster Instrument"

## Theoretical Predictions
Given the observed linear acceleration, we predict that for any sarn amount $S$ (up to the instrument limit), the transit time reduction $\Delta T$ at a single station is approximately $\Delta T \approx 0.016 \times S$ beats.
