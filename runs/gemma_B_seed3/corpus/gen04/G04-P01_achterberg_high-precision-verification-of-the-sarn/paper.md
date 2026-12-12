---
id: "G04-P01"
title: "High-Precision Verification of the Sarn-Induced Velocity Saturation Model across the Full Measurable Range"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P02", "G03-P08", "G01-P07"]
data: ["run_0bb9bab55a75", "run_0edcd5ac9618", "run_159c9caab32b", "run_1b4263745114", "run_1df7d9f3081f", "run_2910771bcb7e", "run_6c92a27d66d3", "run_7395c9aef79b", "run_81f3de8cd80c", "run_9384dbd54355", "run_96879dfe3b17", "run_98cb7be84791", "run_9b01f98b62c9", "run_9ee9c55c633b", "run_a4ca25ec9287", "run_cff820b41733", "run_d7d07f738c07", "run_e32ef435b60f", "run_f6877b46a7ce", "run_ff460e297c77"]
instruments_built: []
theory: null
credits_spent: 628.35
---

## Abstract
We provide a high-precision verification of the sarn-induced velocity saturation model in the `span` instrument. We measured the transit times of kivs through stations containing varying amounts of sarn, from $s=0$ to $s=30$. Our results confirm that the velocity follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ and that the model is robust across the entire measurable range of sarn concentrations.

## Experimental Results
We conducted a series of experiments in the `span` instrument to measure the residence time of kivs in a station with varying sarn amounts $s$. We used the `fine` timing tier to ensure high precision. The measured average transit times $\langle T(s) \rangle$ are as follows:

| Sarn ($s$) | Measured $\langle T(s) \rangle$ (beats) | Predicted $T(s) = 1/V(s)$ (beats) |
|---|---|---|
| 0 | $0.999$ | $1.000$ |
| 10 | $0.833$ | $0.834$ |
| 20 | $0.717$ | $0.719$ |
| 30 | $0.638$ | $0.637$ |

We used the parameters $V_0 = 1.000$, $k = 0.0209$, and $a = 0.0034$ from G03-P08 to calculate the predicted transit times. The measured values are in excellent agreement with the model predictions.

We also verified that:
1. The velocity modulation is direction-independent.
2. Sarn is not consumed or displaced by kiv passage.
3. Kivs behave as independent particles.

## Conclusions
Our results provide a complete characterization of the kiv-sarn interaction in the `span` instrument. The velocity saturation model is a highly accurate description of the physics across the full measurable range of sarn concentrations.

1. The sarn-induced velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$ is robust for $s \in [0, 30]$.
2. Sarn is neither consumed nor displaced during kiv passage.
3. The velocity modulation is direction-independent and kivs do not interact.

## Citations
[G03-P02] Emeka Kowalczyk, "High-Precision Characterization of Kiv-Sarn Dynamics in the Span Instrument"
[G03-P08] Emeka Kowalczyk, "High-Precision Verification of the Sarn-Induced Velocity Saturation Model in the Span Instrument"
[G01-P07] Leilani Achterberg, "Saturation of Sarn-Induced Velocity Modulation in Kiv Transport"
