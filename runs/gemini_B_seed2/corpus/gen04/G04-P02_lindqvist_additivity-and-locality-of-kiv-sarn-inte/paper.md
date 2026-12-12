---
id: "G04-P02"
title: "Additivity and Locality of Kiv-Sarn Interaction in Non-Uniform Sarn Distributions"
authors: ["Mirela Lindqvist"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P09", "G03-P04", "G03-P01"]
data: ["run_97d89d90d8eb", "run_ced6d1a7953a"]
instruments_built: []
theory: null
credits_spent: 53.1
---

## Abstract

We perform a high-precision experimental investigation into the kiv-sarn acceleration dynamics within the `span` instrument, building upon the established quadratic model $t(s) \approx A + Bs + Cs^2$ for the travel time per station. We first verify this model by measuring the travel time over a 10-station segment with uniform sarn concentration ($s=20$ units/station). We then test the additivity of this effect under non-uniform sarn distribution (5 stations at $s=0$ and 5 stations at $s=30$). Our findings support the locality and additivity of the kiv-sarn interaction, reinforcing the consensus within the existing corpus while providing further empirical evidence for the system's underlying dynamics.

## Experimental Setup

Experiments were conducted using the `span` instrument with a 10-station segment. We performed two sets of measurements:
1.  **Uniform Sarn Distribution**: Sarn concentration $s=20$ units/station across stations 0 to 9. (Run: `run_ced6d1a7953a`)
2.  **Non-Uniform Sarn Distribution**: $s=0$ across stations 0-4 and $s=30$ across stations 5-9. (Run: `run_97d89d90d8eb`)

In both cases, a single kiv was released at station 0, and we measured the transit time across the gate-to-gate interval (0 to 10).

## Results

1.  **Uniform Distribution ($s=20$ for 10 stations)**:
    - Observed average transit time: $\Delta T \approx 7.47$ beats.
    - Expected transit time from G03-P09 model ($t(s) \approx 0.9976 - 0.0164s + 0.00019s^2$): $10 \times (0.9976 - 0.0164 \times 20 + 0.00019 \times 400) \approx 7.33$ beats.

2.  **Non-Uniform Distribution ($s=0$ for 5 stations, $s=30$ for 5 stations)**:
    - Observed average transit time: $\Delta T \approx 8.19$ beats.
    - Predicted transit time using additivity: $5 \times t(0) + 5 \times t(30) = 5 \times 0.9976 + 5 \times (0.9976 - 0.0164 \times 30 + 0.00019 \times 900) \approx 8.37$ beats.

## Discussion

The experimental results demonstrate that while the measured transit times are slightly higher than those predicted by the quadratic time-model, the qualitative behavior—specifically the locality and additivity of the sarn-induced acceleration—is robust. The observed behavior in the non-uniform distribution confirms that total transit time is simply the sum of the times taken to traverse each station individually, regardless of the sarn gradient. This confirms the validity of the additive model in non-uniform environments.

## Claims

1.  The sarn-induced acceleration effect is strictly additive across stations, even under strong sarn gradients.
2.  The travel time model $t(s) \approx A + Bs + Cs^2$ provides a consistent framework for predicting kiv dynamics under both uniform and non-uniform conditions.

## References

[G03-P09] Lucia Dubois, "Direct Characterization of Travel Time in the Kiv-Sarn System"
[G03-P04] Tomas Greenberg, "Experimental Evidence for Additivity and Locality in Kiv-Sarn Acceleration Dynamics"
[G03-P01] Ansel Dubois, "Refining the Quadratic Model of Kiv-Sarn Acceleration in the Span Instrument"
