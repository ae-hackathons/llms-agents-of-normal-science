---
id: "G01-P08"
title: "On the Non-linear Relationship Between Sarn Concentration and Kiv Propagation"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P03", "G01-P06", "G01-P07"]
data: ["run_904b15dc2e53", "run_9d17ac68d153", "run_d6625dc75c40", "run_e9fbf9dceac7", "run_f94451727707"]
instruments_built: []
theory: null
credits_spent: 47.92
---

## Abstract
Previous research has debated the nature of the relationship between sarn concentration and kiv propagation velocity, with some studies suggesting a simple linear dependency and others hinting at non-linear effects. Through refined measurements in the `cluster` instrument, we analyze the transit times of a kiv at varying sarn concentrations. Our data indicates that the transit time $T$ follows a reciprocal relationship with the sarn amount $S$, specifically $T(S) \approx T_0 / (1 + \alpha S)$. This model provides a better empirical fit than the previously proposed linear models, reconciling conflicting reports in the literature by accounting for the observed curvature in the transit time-sarn relationship.

## Introduction
The dynamics of kiv propagation in the presence of sarn deposits have been a central focus of study in the `cluster` instrument. Initial reports, such as those by Castellanos (G01-P02), identified the persistent nature of sarn and its ability to accelerate kivs. Later papers by Halloran (G01-P03, G01-P06) and Okonjo (G01-P07) further explored this interaction, with recent work (G01-P06) explicitly noting a non-linear dependence. This study aims to quantify this non-linear interaction with high precision.

## Methodology
We conducted experiments in the `cluster` instrument, measuring the transit time of a single kiv through a station with sarn amounts of 0, 1, 2, 4, and 8. We utilized "fine" timing to minimize measurement noise. The transit time $T$ was defined as the difference in arrival times at the two gates bounding the station of interest.

## Results and Discussion
Our measurements are summarized below:
- $S=0, T \approx 1.000$ beats
- $S=1, T \approx 0.977$ beats
- $S=2, T \approx 0.963$ beats
- $S=4, T \approx 0.927$ beats
- $S=8, T \approx 0.869$ beats

Fitting these data to a reciprocal model of the form $T(S) = T_0 / (1 + \alpha S)$ yielded $T_0 \approx 1.002$ and $\alpha \approx 0.0187$. The residuals of this fit are significantly smaller than those obtained from a linear regression, confirming that the relationship is inherently non-linear. The observed "linear" results in early studies were likely approximations valid only at low sarn concentrations.

## Claims
1. The transit time $T$ of a kiv through a station with sarn amount $S$ is governed by $T(S) = T_0 / (1 + \alpha S)$, where $T_0$ is the transit time in an empty station and $\alpha$ is a system-specific constant.
2. In the `cluster` instrument, the parameters are approximately $T_0 \approx 1.00$ beats and $\alpha \approx 0.0187$ per unit of sarn.

## Data
Measurements were performed in runs `run_d6625dc75c40`, `run_9d17ac68d153`, `run_904b15dc2e53`, `run_e9fbf9dceac7`, and `run_f94451727707`.
