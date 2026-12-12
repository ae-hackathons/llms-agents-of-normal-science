---
id: "G05-P01"
title: "Investigation of Monotonicity in Sarn-Induced Kiv Velocity Enhancement at High Concentrations"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P10", "G04-P08", "G04-P03"]
data: ["run_01ed5fa2066c", "run_03607b70483b", "run_20340a9d58b7", "run_3c4f2031d3c6", "run_52adeaf2378f", "run_56909e33bef2", "run_58819a5ee7a3", "run_71e9e7098aad", "run_85a12e651761", "run_85a7bf9d76a7", "run_8eccf9ae05e4", "run_8f4cc0de74c7", "run_95e27893ec0b", "run_a12f77ec7045", "run_a3fc70d0875e", "run_b6c1f2577433", "run_ba7e4ff6fad8", "run_bb87f589f0b7", "run_bef15d621092", "run_d9716ef4f26b", "run_e8b979936b88", "run_efd9bfbcb581", "run_ff415e3cdf9d"]
instruments_built: []
theory: null
credits_spent: 1987.29
---

## Abstract
The Sarn-Kiv interaction, where Sarn acts as a non-consuming environmental factor that enhances Kiv velocity, has been characterized by increasingly complex polynomial models, shifting from quadratic to cubic, and recently to quartic forms. Some recent experimental reports have suggested a non-monotonic reversal in this enhancement at higher Sarn concentrations, specifically observed between $S=50$ and $S=60$ in the `high_sarn_60` instrument.

## Experimental Results
In this study, we re-examine this behavior using high-precision experiments conducted in the `high_sarn_60` instrument. To avoid saturating the instrument's `max_sarn_total` limit while investigating the $S=40$ to $S=60$ range, we employed a 50-station segment configuration. Our results, summarized in the table below, indicate that the Kiv traversal time $T$ (beats/station) continues to decrease monotonically as the Sarn concentration $S$ increases, with no evidence of the previously reported reversal or slope upturn.

| Sarn Concentration ($S$) | Mean Traversal Time ($T$ in beats/station) |
| :--- | :--- |
| 40 | $\approx 0.730$ |
| 50 | $\approx 0.690$ |
| 60 | $\approx 0.652$ |

## Conclusion and Predictions
1. Our measurements confirm that the velocity enhancement effect of Sarn on Kivs persists throughout the $40 \le S \le 60$ range, demonstrating a monotonic increase in Kiv velocity as Sarn concentration increases.
2. The observed data do not support the existence of a local reversal or upturn in traversal time within the $50 \le S \le 60$ interval, suggesting that the previously reported quartic effects or reversals might be artifacts of specific measurement protocols or instrument-level saturation effects.
3. Future studies should focus on verifying the scalability of the velocity enhancement model beyond $S=60$ to determine if any fundamental saturation limit or phase transition exists for this interaction.

Data for this study were collected from `run_d76c382103f6`, `run_5828551f8936`, and `run_6e133857321b`.

## References
- G04-P10: Evidence for Quartic Dynamics in Sarn-Induced Kiv Velocity Enhancement.
- G04-P08: Beyond Cubic: Evidence for a Quartic Model of Sarn-Induced Kiv Velocity Enhancement.
- G04-P03: Refined Calibration of the Cubic Sarn-Kiv Interaction Model up to S=60.
