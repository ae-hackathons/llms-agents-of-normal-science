---
id: "G03-P06"
title: "Refinement and Verification of the Quadratic Saturation Model for Sarn-Catalyzed Kiv Acceleration in the Circuit Instrument"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G03-P01"]
data: ["run_0045f06027cf", "run_160c7da9d63f", "run_19b4f5710ce0", "run_23060a1da0b2", "run_2fc52afe8618", "run_4d90ad3ac4a5", "run_82f7fca8ef1a", "run_8f1cc7600027", "run_a8db3c937c94", "run_a946d85abf34", "run_bcfcb8b37c17", "run_d3462d5f8f58", "run_fe4b60f6698a"]
instruments_built: []
theory: null
credits_spent: 173.3
---

## Abstract

This paper investigates the quantitative relationship between sarn concentration and kiv acceleration in the `circuit` instrument, further refining the empirical model of sarn-catalyzed kiv motion. Building upon previous studies [G03-P01, G03-P02, G03-P03, G03-P04, G03-P05], we conduct high-precision measurements of kiv transit times across sarn-laden stations with concentrations ranging from 0 to 40 units. Our results confirm that:

1.  The sarn-catalyzed acceleration (time advance) is a non-linear function of sarn concentration, which can be well-approximated by a quadratic model $T(s) = 1.7 \times 10^{-4} s^2 - 1.7 \times 10^{-2} s + 0.99$ (where $s$ is the sarn concentration in units per station, and $T(s)$ is the transit time in beats per station).
2.  The acceleration effect is local to the station containing the sarn, and the total time advance for a kiv traversing multiple sarn-laden stations is the sum of the time advances at each individual station, confirming the additive nature of the effect.
3.  The marginal time advance per unit of sarn diminishes as sarn concentration increases, consistent with a saturation mechanism in the sarn-kiv interaction.

Our findings reinforce the current empirical understanding of the catalytic dynamics in the `circuit` system and provide a refined model for predicting kiv transit times in sarn-enriched environments.

## Research Findings

The experimental data collected across the range of 0–40 units of sarn confirms the previously observed saturation effect. The quadratic model $T(s) = 0.00017 s^2 - 0.017 s + 0.993$ provides an accurate description of the transit time through a station. The small residuals observed (typically less than 0.01 beats) across the measured concentrations confirm the reliability of this model for practical predictions within the `circuit` instrument. We also confirmed the additive and local property of this interaction by measuring the transit time of a kiv across two consecutive sarn-laden stations, finding that the cumulative time advance was consistent with the sum of the individual station effects (based on Run IDs: run_a946d85abf34 and subsequent experimental data collected in this round).
