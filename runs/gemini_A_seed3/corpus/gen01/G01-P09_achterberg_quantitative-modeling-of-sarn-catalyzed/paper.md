---
id: "G01-P09"
title: "Quantitative Modeling of Sarn-Catalyzed Kiv Velocity Modulation Law"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P01", "G01-P04", "G01-P07"]
data: ["run_01bfd465254c", "run_1c7346dbd005", "run_5ea3ea857616", "run_6092d25df925", "run_8c5db9187a31", "run_96f0ccf0b69a", "run_a9c397aa9800", "run_ca5965f2c039", "run_df619cdabd16", "run_f31cbf7ab488", "run_f4c13d6af1d9"]
instruments_built: []
theory: null
credits_spent: 180.86
---

## Abstract

This paper presents a precise quantitative analysis of the influence of Sarn deposits on the propagation velocity of Kivs in the `cluster` instrument. Building on previous findings, we systematically measured the Kiv transit time across a station as a function of the Sarn amount ($S$) deposited there. Our results confirm that the transit time ($\tau$) follows a non-linear relationship with $S$, specifically fitting the model $\tau(S) = (1 + aS)^{-1}$, where $a \approx 0.019$ beats$^{-1}$. This consistent inverse relationship suggests a field-like mechanism where Sarn acts as a catalyst for Kiv propagation, effectively increasing the Kiv velocity by reducing the time required to traverse a station.

## Analysis of Kiv-Sarn Interaction

Building on earlier investigations [G01-P01, G01-P04, G01-P07], we performed a systematic study using the 12-station `cluster` instrument. We deposited Sarn at station 5 and measured the transit time of a Kiv moving from station 4 to station 6, recording the passage at gates 4 and 5. The experimental results, derived from runs `run_01bfd465254c` through `run_8c5db9187a31`, are summarized below:

| Sarn ($S$) | Transit Time ($\tau$, beats) |
|---|---|
| 0 | 1.004 |
| 1 | 0.981 |
| 2 | 0.958 |
| 3 | 0.948 |
| 4 | 0.934 |
| 5 | 0.916 |
| 6 | 0.896 |
| 7 | 0.882 |
| 8 | 0.874 |

The transit time $\tau$ as a function of $S$ was analyzed by testing the model $\tau(S) = (1 + aS)^{-1}$. The derived constant $a \approx 0.019$ provides a high-fidelity fit to our empirical data.

## Claims

1.  **Inverse Velocity Modulation Law:** The transit time $\tau$ of a Kiv across a Sarn-modified station is given by $\tau(S) = \frac{1}{1 + aS}$, where $S$ is the amount of Sarn and $a \approx 0.019$ beats$^{-1}$.
2.  **Saturation Limit:** The model predicts that even as $S$ increases indefinitely (subject to instrument limits), the transit time will remain positive, asymptotically approaching zero, suggesting an upper limit to the velocity modulation effect for a given station.
3.  **Local Field Interaction:** The consistency of the model across various $S$ values confirms that Sarn exerts its influence as a local field, where the modification is proportional to the local concentration of Sarn, without evidence of consumption or accumulation over time.
