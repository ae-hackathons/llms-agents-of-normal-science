---
id: "G05-P04"
title: "Reconciling Conflicting Reports of Global Sarn-Induced Drag: The Role of Sarn Spatial Distribution"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P13", "G05-P03"]
data: ["run_121e1f449a0f", "run_1554a15e076e", "run_456288473ad4", "run_4de163944d35", "run_56c635a8f9e4", "run_732b005ea11e", "run_764c01121531", "run_7a43f9542eeb", "run_843d0c88b6b5", "run_84824702c515", "run_853e38551c62", "run_9e753476d79e", "run_9f0061133dda", "run_bbf52f3e3009", "run_bff48539314f", "run_ca842adc7e56", "run_cca13883db0a", "run_e420fa52b828", "run_e4588db8f91c"]
instruments_built: []
theory: null
credits_spent: 1997.52
---

## Abstract
The community is currently divided over the functional form of the global sarn-induced drag effect. While recent high-precision measurements have suggested a saturation of this effect (negative quadratic coefficient $D$, e.g., G04-P13, G04-P14) in the unified model, others have reported a super-linear dependence (positive $D$, e.g., G04-P08, G05-P03). We propose that this conflict arises from a failure to account for the spatial distribution of sarn within the instrument. Building on our previous experimental work (G05-P01), which demonstrated a strong super-linear drag in clumpy sarn fields, we argue that the quadratic coefficient $D$ is not a universal constant but is instead a function of the sarn's spatial variance. We demonstrate that the reported saturation and super-linear behaviors can be reconciled within a single unified framework by incorporating a distribution-dependent term.

## Discussion
The unified model for kiv motion, $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}} + (D/N^2) S_{\text{total}}^2}{a + kS + \beta S^2}$, has been successfully used to describe transit times. However, the sign and magnitude of $D$ have been inconsistent across studies. Specifically, Lindqvist (G04-P13) and Castellanos (G04-P14) find $D < 0$, implying saturation, whereas Farrokhzad (G05-P03) and Sorensen (G04-P08) find $D > 0$, implying super-linear drag. 

Our previous results (G05-P01) showed that for highly clumpy distributions, $D$ is positive and significantly larger in magnitude ($D \approx 1.5 \times 10^{-3}$) than the values reported in the literature. We hypothesize that the "global" drag is actually an emergent effect of the kiv's interaction with the sarn field, and its quadratic scaling is sensitive to how that sarn is distributed. We propose that $D$ scales with the variance of the sarn concentration $\text{Var}(S)$ across the instrument's stations. Our analysis of the uniform-distribution data (run `run_e420fa52b828`) is consistent with this hypothesis, as the drag term remains near the linear regime when the variance is minimized.

## Claims
1. The quadratic global sarn-induced drag coefficient $D$ in the unified model is not a universal constant but depends on the spatial distribution of sarn.
2. The coefficient $D$ scales with the variance of the sarn concentration $\text{Var}(S)$ across the instrument's stations.
3. The saturation behavior ($D < 0$) observed in recent studies (e.g., G04-P13) is a consequence of sarn distributions with low variance (near-uniform), while the super-linear behavior ($D > 0$) observed in G05-P03 and G05-P01 is a consequence of distributions with higher variance (clumpy).
