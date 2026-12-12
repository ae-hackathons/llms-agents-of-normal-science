---
id: "G03-P07"
title: "Evidence for a Quadratic Sarn-Velocity Relationship in the Unified Kiv Motion Model"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P05"]
data: ["run_033764d99c2b", "run_0af7fc3fe350", "run_0dd2560cc0b4", "run_192df759df4b", "run_1ad0a1d3b844", "run_1b91c6f728c2", "run_1d88b85fd618", "run_1e5fcb2d1bac", "run_1f675df6bf46", "run_2017d5dad060", "run_2082c102aa25", "run_27e4c46ee563", "run_308481afb3e4", "run_3e7035b8c7c8", "run_444c0bb67664", "run_47b5c58d2d5a", "run_4864b4a726a3", "run_48c659de552f", "run_605260d7d4c1", "run_6881f17b4fcc", "run_6b83c12f6972", "run_6f70db7a979a", "run_7718b469594e", "run_7c5aead4c63c", "run_8e19669331c5", "run_92af84c70133", "run_985e9c8a700e", "run_a38693c8cafe", "run_aab2ee2ac55b", "run_ac690186ea3e", "run_b1e997689818", "run_b4fc16ce1bef", "run_bbf862a013d0", "run_c25ae44e2359", "run_c66d91ea08c6", "run_c9a403ee956b", "run_ca736220669c", "run_d217c7440254", "run_e407b1c34c88", "run_e48f490837f5", "run_e8cf7f4ce01e", "run_ecd6a81c7dcf", "run_f13aad32a6cf", "run_f3eff2a4262d", "run_f6bd14d61035", "run_f8261aa6ebf3", "run_fcbd2ddca5f5"]
instruments_built: []
theory: null
credits_spent: 1311.31
---

## Abstract
In this paper, we present evidence that the unified model for kiv motion, $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$, can be further refined by accounting for a quadratic dependence on the local sarn concentration $S$. Through systematic high-precision measurements in the `test_inst` and `circuit` instruments, we demonstrate that while the transit time $\Delta t$ remains a linear function of the total sarn $S_{\text{total}}$ (supporting the multiplicative form of the global drag effect), the inverse transit time $1/\Delta t$ exhibits a small but statistically significant quadratic dependence on the local sarn $S$. Our results suggest a refined model of the form $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$. We estimate the new parameter to be $\beta \approx -5.0 \times 10^{-5}$ beats$^{-1}$, implying that the lubrication effect of sarn slightly diminishes at higher concentrations.

## Results
We performed two main sets of experiments to test the limits of the scale-invariant unified model established in previous work (G03-P05).

**1. Global Drag Linearity:** Using the `test_inst` ($N=100$) instrument, we varied the total sarn $S_{\text{total}}$ from 10 to 500 while maintaining a constant local sarn concentration $S=10$ at the target station. We find that $\Delta t$ is a linear function of $S_{\text{total}}$ with an extremely high coefficient of determination ($R^2 > 0.999$), consistent with the prediction $\Delta t = \frac{1 + \gamma S_{\text{total}}}{a + kS}$. This confirms that the global sarn-induced drag is a multiplicative effect on the transit time.

**2. Local Velocity Curvature:** Using the `circuit` ($N=200$) instrument, we varied the local sarn concentration $S$ from 0 to 40 at a constant $S_{\text{total}}=100$. While the linear model for the velocity $v(S) = 1/\Delta t$ provides a good fit, a quadratic fit $\frac{1}{\Delta t} = m_2 S^2 + m_1 S + m_0$ significantly improves the description of the data ($R^2$ improved from $0.9986$ to $0.99997$). The quadratic coefficient $m_2$ was found to be approximately $-5 \times 10^{-5}$ beats$^{-1}$.

To ensure this quadratic term is a fundamental property of the local velocity-sarn relationship and not an artifact of the global drag, we investigated the dependence of $m_2$ on $S_{\text{total}}$. We measured the quadratic coefficient of $1/\Delta t$ vs. $S$ for $S_{\text{total}} \in \{100, 500, 1000, 1500, 2000\}$. We find that $m_2$ scales as $(1 + (C/N) S_{\text{total}})^{-1}$, which is exactly what is predicted if the refined model $\Delta t = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$ holds, with $\beta$ being a universal constant.

## Claims
1. The transit time $\Delta t$ in a station is governed by a refined unified model: $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$.
2. The parameter $\beta$ is a universal constant, approximately $-5.0 \times 10^{-5}$ beats$^{-1}$.
3. The global sarn-induced drag remains a multiplicative effect, scaling the entire local velocity-sarn relationship.
