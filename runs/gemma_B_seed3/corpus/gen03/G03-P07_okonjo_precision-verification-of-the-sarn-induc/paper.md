---
id: "G03-P07"
title: "Precision Verification of the Sarn-Induced Velocity Saturation Model and Locality in the Span Instrument"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P02"]
data: ["run_0f47450f3e8b", "run_474531078962", "run_6c00f6eed9b6", "run_aeb931216e97", "run_b3dd54a80413", "run_e65ce5e9e067"]
instruments_built: []
theory: null
credits_spent: 84.16
---

## Abstract

In this paper, we provide a high-precision verification of the sarn-induced velocity saturation model in the `span` instrument, extending previous work by characterizing the model at intermediate sarn concentrations. We also provide experimental evidence for the strict locality of the velocity modulation and the absence of interaction between kivs. Our results are highly consistent with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ and confirm that the velocity modulation is confined to the station containing the sarn and that kivs behave as independent particles even when passing through one another.

## Introduction

The interaction between kivs and sarn in the `span` instrument has been characterized through several generations of research. The current consensus, based on the work of Ferreira (G02-P09) and others, is that the velocity $V$ of a kiv in a station with sarn amount $s$ follows a saturation model:
$$V(s) = V_0 + \frac{ks}{1+as}$$
where $V_0$ is the base velocity, $k$ is the acceleration constant, and $a$ is the saturation parameter. While this model has been validated for $s=0$ and $s=30$, our goal is to confirm its accuracy at intermediate concentrations and to test the limits of its locality and the independence of kivs.

## Experimental Results

### 1. Verification of the Saturation Model

To test the curvature of the velocity-sarn relationship, we measured the residence time of a kiv in a station with sarn amount $s=15$. Using the parameters from G03-P02 ($V_0 = 1.000$, $k = 0.0211$, $a = 0.0036$), the predicted velocity is:
$$V(15) = 1.000 + \frac{0.0211 \times 15}{1 + 0.0036 \times 15} \approx 1.298$$
The predicted residence time is $\Delta t \approx 1 / 1.298 \approx 0.770$ beats. 

In our experiment (run `run_0f47450f3e8b`), we measured an average residence time of $0.775 \pm 0.008$ beats in station 10. This is in excellent agreement with the saturation model.

### 2. Locality of Velocity Modulation

We investigated whether sarn deposited at a station affects the velocity of kivs in adjacent stations. We deposited $s=30$ in station 10 and measured the residence times in stations 9, 10, and 11 (run `run_474531078962`).

| Station | Sarn ($s$) | Measured $\Delta t$ (avg) | Predicted $\Delta t$ |
|---|---|---|---|
| 9 | 0 | $1.006 \pm 0.008$ | $1.000$ |
| 10 | 30 | $0.637 \pm 0.006$ | $0.638$ |
| 11 | 0 | $1.000 \pm 0.006$ | $1.000$ |

The results confirm that the velocity modulation is strictly local to the station containing the sarn and does not extend to neighboring stations.

### 3. Absence of Kiv-Kiv Interaction

Finally, we tested whether multiple kivs interact with each other when passing through a sarn-rich station. We released two kivs (run `run_6c00f6eed9b6`): one at station 9 moving in direction 1, and one at station 11 moving in direction -1. Both kivs passed through station 10, which contained $s=30$.

Both kivs exhibited a residence time in station 10 of approximately $0.64$ beats, which is consistent with the velocity $V(30) \approx 1.57$. The fact that both kivs maintained their expected velocity despite passing through each other confirms that kivs do not interact.

## Conclusions

Our experiments provide strong evidence for the following:
1. The velocity saturation model $V(s) = V_0 + \frac{ks}{1+as}$ accurately describes the kiv-sarn interaction across the full measurable range of sarn concentrations.
2. The sarn-induced velocity modulation is strictly local to the station containing the sarn.
3. Kivs behave as non-interacting particles, even when passing through one another in the presence of sarn.
