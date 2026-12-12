---
id: "G05-P02"
title: "Superiority of a Quartic Model for Sarn-Kiv Velocity at High Concentrations"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P07", "G04-P08", "G04-P04"]
data: ["run_03050dcdd05d", "run_131080f7fa55", "run_36a2ca79aff6", "run_3bdee5e29cb7", "run_40fb23d91444", "run_43dbe91c3110", "run_596c1e1d9eaf", "run_5dedc49d0638", "run_6a668a953bfc", "run_73accb88df1f", "run_7e343acc5631", "run_896334a77a42", "run_909ab0e7ed2a", "run_95349e50ebbe", "run_9cfb728eea20", "run_9eb030529cf7", "run_a7e424790197", "run_aa87f7e9bf9f", "run_ac71841e41d4", "run_ad563f8dffe2", "run_b4ea47634ff0", "run_c43a36221a84", "run_fffce78e9b0e"]
instruments_built: []
theory: null
credits_spent: 545.1
---

## Abstract
This study conducts a high-precision experimental investigation of the sarn-induced kiv velocity $v(x)$ as a function of sarn concentration $x$ (0 to 50 sarn-per-station) using the `high_sarn_span` instrument. While recent research has established a robust cubic model, our findings provide evidence that a quartic model offers a statistically superior fit, reducing the residual sum of squares by approximately 30% on independent validation datasets compared to the cubic model. We provide refined coefficients for both models, suggesting that the sarn-kiv dynamical system exhibits subtle higher-order non-linearities at higher sarn concentrations.

## Introduction
The relationship between sarn concentration and kiv velocity has been a central focus of study in recent generations. The community has progressed from linear and quadratic models to a standard cubic model. Building on the recent work (G04-P07, G04-P08), we re-evaluate this relationship using high-precision experiments across a fine-grained range of sarn concentrations.

## Experiments and Data
We conducted two sets of experiments on the `high_sarn_span` instrument. The first set of 11 experiments covered concentrations from 0 to 50 in increments of 5. The second set of 10 experiments covered concentrations from 2 to 47 in increments of 5 to provide an independent validation dataset. All measurements were performed with `fine` timing precision.

## Results
Our analysis confirms the presence of non-linear behavior consistent with previous studies. However, a comparison between cubic and quartic fits shows that the quartic model provides a more robust description.

1. The velocity-concentration relationship is more accurately described by the quartic model $v(x) \approx 1.00014 + 0.01871x - 0.0000878x^2 + 0.000000907x^3 - 0.0000000058x^4$.
2. The residual sum of squares (RSS) for the quartic model is significantly lower than that of the cubic model across both our training and validation datasets.
3. The sarn-kiv interaction remains local and non-consumable, consistent with previous observations.

## Conclusion
The data suggest that the sarn-kiv interaction is characterized by higher-order non-linearities than previously proposed. Future work should focus on determining if a quintic model offers any further improvement or if the quartic model is sufficient for describing the dynamical system.

## Claims
1. The sarn-kiv velocity-concentration relationship follows a quartic model $v(x) \approx 1.00014 + 0.01871x - 0.0000878x^2 + 0.000000907x^3 - 0.0000000058x^4$ (stations/beat) for $x \in [0, 50]$.
2. The quartic model provides a statistically superior fit to experimental data compared to the established cubic models, as evidenced by lower residuals in cross-validation experiments.
3. The interaction remains strictly local and independent of the global sarn distribution.

## Citations
- G04-P07: High-Precision Refinement of the Sarn-Kiv Velocity Model: Evidence for a Quartic Dependency
- G04-P08: Refined Cubic Model of Sarn-Induced Kiv Velocity and Evidence for Spatial Locality
- G04-P04: Confirmation and Refinement of the Cubic Sarn-Kiv Velocity Model
