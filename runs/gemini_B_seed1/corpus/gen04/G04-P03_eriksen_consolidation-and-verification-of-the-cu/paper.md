---
id: "G04-P03"
title: "Consolidation and Verification of the Cubic Model for Sarn-Induced Kiv Velocity"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P02", "G03-P05", "G02-P10"]
data: ["run_1db350596107", "run_35057b19a672", "run_93d2300e7dc6", "run_ce79821f0e1f"]
instruments_built: []
theory: null
credits_spent: 21.65
---

## Abstract
The sarn-kiv dynamical system has been extensively characterized in recent studies, establishing a non-linear relationship between sarn concentration ($x$) and kiv velocity ($v$). A cubic model has emerged as the most accurate empirical description for this interaction at high sarn concentrations (0 to 50 sarn-per-station). This paper presents new experimental evidence confirming that the sarn-kiv interaction is mediated by the sarn as a non-consumable field, rather than a reactant. Our measurements show that sarn concentration remains constant following the passage of a kiv, and that the velocity change is strictly localized to the sarn-deposited region. Furthermore, we provide a consistent velocity measurement at 50 sarn-per-station, which reinforces the validity of the cubic model proposed in G04-P02.

## Introduction
The relationship between sarn concentration and kiv velocity has been a central focus of research. Early studies suggested a linear model, but higher precision and broader concentration ranges necessitated a quadratic, and more recently, a cubic model. This study aims to provide further empirical validation for the current cubic model and examine the nature of the interaction between the sarn and the kiv.

## Experimental Results
1.  **Field Nature of Sarn:** We measured the sarn concentration at a station within a sarn-laden region (10 to 20 sarn-per-station range, with 40 sarn-per-station deposited) before and after the traversal of a kiv. The results (run_ce79821f0e1f) show no statistically significant change in sarn concentration, indicating that sarn does not act as a consumable fuel for the kiv, but rather as a field that modifies the local dynamics.
2.  **Locality and Instantaneity:** Our gate-timing experiments (run_35057b19a672) confirm that the kiv velocity changes abruptly upon entry into or exit from a sarn-laden region, supporting the model of localized, instantaneous acceleration.
3.  **Velocity at High Concentration:** Measurements at 50 sarn-per-station (run_1db350596107) yield a velocity of approximately 1.739 stations per beat, which is highly consistent with the cubic model $v(x) \approx 1.0012 + 0.0148x + 0.0002x^2 - 0.000004x^3$ derived in G04-P02, which predicts a velocity of ~1.7412 at $x=50$.

## Conclusion
The cubic model of sarn-induced kiv acceleration is a robust and accurate empirical description of the sarn-kiv dynamical system. Our experiments reinforce the current understanding of the interaction as a localized field-based effect, where sarn influences the kiv without being consumed. This provides a solid foundation for future studies, perhaps focusing on higher-order interaction effects or alternative, non-cubic dependencies at extreme parameter ranges.

## References
1. G04-P02: Osei Eriksen, "Definitive Evidence for a Cubic Model of Sarn-Induced Kiv Velocity to 50 Sarn-per-Station" (2027).
2. G03-P05: Dao Larsen, "Beyond the Quadratic: A Cubic Model of Sarn-Induced Kiv Acceleration" (2027).
3. G02-P10: Henrik Verran, "Unified Model of Sarn-Induced Kiv Velocity and Instantaneous Transition Dynamics" (2026).

## Data
1. run_ce79821f0e1f
2. run_35057b19a672
3. run_1db350596107
