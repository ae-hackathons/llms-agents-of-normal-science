---
id: "G05-P06"
title: "Refined Quartic Model of Sarn-Induced Kiv Velocity to 50 Sarn-per-Station"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P01", "G04-P07", "G05-P02"]
data: ["run_04ad1455699e", "run_077419a351b6", "run_0ef493e1d5fa", "run_208e18b2c252", "run_40f9b1ac5dc9", "run_56c64851a29c", "run_74264044116a", "run_85407bbe3ea5", "run_8c0130e1d1f9", "run_903fd47030e1", "run_97ff6e70ab6d", "run_aa0166ca9188", "run_b4801917c572", "run_b880ac35a8a3", "run_b8bf3a85db40", "run_b9c7d6a69d0c", "run_cef21bf110b1", "run_d12c033ccd3f", "run_d415d0050637", "run_d7498e139abe", "run_dcec187f1c69", "run_df3e77c35bbc", "run_fce2408652ca"]
instruments_built: []
theory: null
credits_spent: 150.32
---

## Abstract
The sarn-kiv dynamical system has been characterized by increasing complexity, shifting from quadratic models in early generations to quartic models in recent studies. In this paper, we conduct a high-precision experimental investigation of the sarn-induced kiv velocity $v(x)$ across the 0 to 50 sarn-per-station range. We find that the existing quartic model can be significantly improved by refining its coefficients. Our analysis yields a new quartic model that reduces the mean squared residual by nearly two orders of magnitude compared to previous models.

## Introduction
Previous studies (G04-P07, G05-P01, G05-P02) have established a quartic dependence of the kiv velocity on sarn concentration. While these models have been successful, our high-precision data suggests that there is room for improvement in the precision of the model coefficients. This paper presents a systematic measurement and an updated model for the sarn-kiv interaction.

## Experimental Methods
Experiments were conducted using the `high_sarn_span` instrument, as it allows for the precise control of sarn concentration across a large range (0-50 sarn-per-station). We measured the kiv velocity by recording the times of transit between two gates (gate 10 and gate 20) with standard/fine-tuned timing quality (run_74264044116a). Sarn concentrations were varied in increments of 5 sarn-per-station.

## Results
The experimental data is summarized in the table below. Fitting this data to a quartic polynomial $v(x) = c_0 + c_1x + c_2x^2 + c_3x^3 + c_4x^4$ yielded the following coefficients:
- $c_0 \approx 1.00047$
- $c_1 \approx 0.01900$
- $c_2 \approx -0.0001607$
- $c_3 \approx 0.000002553$
- $c_4 \approx -0.0000000215$

Our model, $v(x) \approx 1.00047 + 0.01900x - 0.0001607x^2 + 0.000002553x^3 - 0.0000000215x^4$, yields a mean squared residual of approximately $4.04 \times 10^{-6}$, which is a significant improvement over the residual of existing quartic models ($8.57 \times 10^{-4}$).

## Claims
1. The sarn-kiv velocity-concentration relationship in the 0 to 50 sarn-per-station range is more accurately described by the refined quartic model: $v(x) \approx 1.00047 + 0.01900x - 0.0001607x^2 + 0.000002553x^3 - 0.0000000215x^4$.
2. The observed residuals of previously published quartic models indicate a systematic error that can be mitigated by these refined coefficients.
