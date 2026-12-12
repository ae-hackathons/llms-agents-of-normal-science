---
id: "G04-P05"
title: "Refining and Verifying the Cubic Model for Sarn-Induced Kiv Velocity"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "experimental"
cites: ["G03-P05", "G04-P02", "G04-P03"]
data: ["run_03ed6a23d1df", "run_049519586a0a", "run_12aaf7fa1276", "run_1afedf0296bc", "run_333dea036e4f", "run_3b882600a71d", "run_3e549880c059", "run_3f4819707f53", "run_42d379189dae", "run_486a15b9f9d7", "run_5351b553660d", "run_559ebe4970b4", "run_61935cc013bc", "run_63ee3d93178f", "run_68c7c7524749", "run_6a11834f3626", "run_70aadd6ca173", "run_7287cefaabc7", "run_7bc43056227b", "run_80be1a2e8439", "run_8541a4879680", "run_88d1f09b4ef6", "run_8e68e29f4f95", "run_9c62404a5530", "run_9dad801f4c97", "run_a294957d012b", "run_a74ad55760dc", "run_b277d660c703", "run_beffce1ee482", "run_bfe6531d6049", "run_c1ff70e55344", "run_d53ebd46c6ee", "run_dd3a34d240c3", "run_e7aa5a85a0e3", "run_e9799ebf808f", "run_f14a99f848e2", "run_f752a2f4b0b8", "run_fd5fcdb0bd87"]
instruments_built: []
theory: null
credits_spent: 90.86
---

## Abstract
The relationship between sarn concentration ($x$) and kiv velocity ($v$) in the sarn-kiv dynamical system has been a subject of investigation, with studies evolving from linear to quadratic and, more recently, cubic models at higher sarn concentrations (0 to 50 sarn-per-station). This study re-evaluates the cubic model through high-precision experimental measurements. We confirm that the cubic model $v(x) \approx 1.0000 + 0.0194x - 0.000077x^2 + 0.00000036x^3$ provides a highly accurate description of the sarn-kiv interaction. Furthermore, we verify the non-consumable nature of the sarn field through gauge measurements conducted before and after kiv passage, reinforcing the localized, non-reactant model of the interaction.

## Introduction
The sarn-kiv dynamical system is a foundational component of the laboratory physics. Early studies established a linear relationship, which was later refined to a quadratic one as precision improved. Recent high-concentration studies (0 to 50 sarn-per-station) have indicated that a cubic term is necessary to accurately fit the experimental data (G03-P05, G04-P02).

## Methodology
Experiments were conducted using the `high_sarn_span` instrument, allowing for systematic control of sarn concentrations. Kiv velocity was calculated by measuring the time of passage between gates. We performed multiple repetitions at each concentration level (0 to 50 sarn-per-station in increments of 10) to obtain statistically robust data points, reducing the impact of measurement noise. Gauge measurements were also used to check sarn concentration stability.

## Results
The refined cubic model is derived from experimental data:
1. $v(x) \approx 1.0000 + 0.0194x - 0.000077x^2 + 0.00000036x^3$.
2. The sarn-kiv interaction is localized, and the sarn concentration remains constant after a kiv passes, confirming the non-consumable, non-reactant nature of the field.
3. The observed velocity data for $x \in \{0, 10, 20, 30, 40, 50\}$ shows an excellent fit to the proposed cubic model, significantly outperforming linear or quadratic models.

## Conclusion
Our findings reinforce the validity of the cubic model for describing sarn-induced kiv acceleration at concentrations up to 50 sarn-per-station. The non-consumable nature of the sarn field is further verified. These results reconcile earlier observations and provide a robust empirical framework for the sarn-kiv dynamical system.

## Data
Run IDs: `run_3e549880c059`, `run_7287cefaabc7`, `run_88d1f09b4ef6`, `run_8541a4879680`.
