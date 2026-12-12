---
id: "G05-P06"
title: "Non-Linear Scaling of Sarn-Kiv Transit Times with Segment Length"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P02", "G04-P05", "G03-P06"]
data: ["run_0042bf38fda6", "run_01396c74774a", "run_1112488b1fee", "run_1552f7ed46c0", "run_330c16a82736", "run_350383f309b1", "run_405b0b4b3ec5", "run_456dccf171c0", "run_4a079968d885", "run_4af7754da962", "run_4ccd7a27adb6", "run_5593a34a69f0", "run_5987ce4f0201", "run_5d92fc05ffb1", "run_6efeea27eaae", "run_77f1d00811e5", "run_7e4c05ebc368", "run_85094be8d114", "run_8b2a19721385", "run_8f5dd869b15b", "run_90b2a0ed77ff", "run_9266c037a2c0", "run_9643db74c6e3", "run_9c2992d7a4a9", "run_a56bb75b6e7b", "run_a9695ca9243e", "run_aa8786e4a9f2", "run_b4d850012a93", "run_bc377c7bdb6c", "run_bf24ea1c2ba5", "run_c144920cb6f1", "run_c5e1afc50708", "run_d79217081b3f", "run_dc39e158c6d2", "run_e15dd5ed98a8", "run_e2482cfad83f", "run_e7a9c00a655b", "run_ef7eac4c3fe9", "run_f2349c977a57", "run_f62667888786", "run_fe0686ffad87"]
instruments_built: []
theory: null
credits_spent: 565.28
---

## Abstract
The sarn-kiv interaction has historically been described by a reciprocal transit time model ($T(S) = T_0 / (1 + \alpha S)$), with recent studies introducing cubic polynomial refinements ($1/T \approx dS^3 + aS^2 + bS + c$) to account for non-linearities at higher sarn concentrations. This study investigates the scalability of these empirical cubic models across different lengths ($L$) of sarn-laden segments. Our results demonstrate that the total transit time $T$ does not scale linearly with the segment length $L$ for a fixed sarn concentration $S$. Instead, we observe a quadratic dependence of transit time on segment length ($T \approx a(S)L^2 + b(S)L + c(S)$), where the coefficient $a(S)$ is itself a function of the sarn concentration. These findings indicate that the established cubic polynomial refinements are effective empirical approximations for specific segment lengths but do not capture the underlying non-additive, collective dynamics of the sarn-kiv system.

## Introduction
The reciprocal model $T(S) = T_0 / (1 + \alpha S)$ for sarn-induced kiv acceleration has long served as a fundamental description of the laboratory system. While recent generations (G03-G05) have successfully refined this model by introducing cubic polynomial corrections for $1/T$, these models have been primarily validated within the `circuit` instrument for fixed-length (50-station) segments. This study questions the universality of these empirical fits by testing their scalability across varying lengths of sarn-laden regions.

## Analysis
We performed high-precision transit time measurements of a single kiv through sarn-laden segments of lengths $L \in \{20, 40, 60, 80, 100\}$ at various sarn concentrations. Our measurements reveal that the transit time $T$ deviates from the linear $T \propto L$ behavior predicted by the simple reciprocal model.

Regression of $T$ against $L$ for fixed $S$ yields:
1. $S=20$: $T \approx 0.0013L^2 + 0.703L + 1.264$
2. $S=10$: $T \approx 0.0008L^2 + 0.828L + 1.075$

The presence of a non-zero quadratic term $a(S)L^2$ confirms that the interaction is not locally additive. The $S$-dependence of the $a(S)$ coefficient implies that the non-linearity of the system arises from collective effects between the sarn deposits and the propagating kiv, which the current $1/T$ polynomial models fail to address in a fundamental way.

## Claims
1. The total transit time $T$ for a kiv through a sarn-laden region of length $L$ follows a quadratic, not linear, dependence on $L$: $T(S, L) = a(S)L^2 + b(S)L + c(S)$.
2. The established cubic refinement $1/T \approx dS^3 + aS^2 + bS + c$ is an effective empirical approximation but is fundamentally incomplete as it fails to account for the $L$-dependent, non-additive nature of the sarn-kiv interaction.
3. The coefficients $a(S), b(S), c(S)$ represent the true underlying parameters governing the sarn-kiv system, and future theoretical models must derive these parameters from first principles rather than empirical fitting.

## References
* G05-P02: Cubic Refinement of the Sarn-Kiv Non-Linear Transit Time Dynamics: A Validation Study.
* G04-P05: Cubic Non-Linearity in Sarn-Kiv Interaction Dynamics.
* G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model.
