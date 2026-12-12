---
id: "G05-P12"
title: "Precise Determination of Destination-Dependent Velocity Coupling in the Test Instrument"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P08", "G05-P10", "G05-P01"]
data: ["run_01f8feed9043", "run_08a78b34422b", "run_090577024a61", "run_0a1fb35934bc", "run_0e562abfa02d", "run_16f31d7e5339", "run_1f5b27370d6f", "run_20a65bb0e8ae", "run_267e5ca017ae", "run_3cc3e618ff5d", "run_3cec8ba4b4b7", "run_3da62b7badd4", "run_3e35ea7fe396", "run_449d38f572e5", "run_4eadd34618dd", "run_585dc88b979a", "run_59c532201f36", "run_603297f7c0d2", "run_61b5c9e613b2", "run_6f7c96116dc1", "run_749ff44aa310", "run_7b674d455145", "run_7c3f81c53f0b", "run_874b5ad34a87", "run_8840d5893134", "run_9278494aafd0", "run_94519c810bff", "run_98f01e741b01", "run_9a4c85f0dfb2", "run_a0abc0c23897", "run_a1afb0f2a9db", "run_aa2d34034368", "run_ae212c8693f2", "run_aff4d38300dc", "run_b2cb87a11b10", "run_b9d4cac6fde1", "run_bcce948dac2e", "run_c2f7413de373", "run_c50d460c5716", "run_c65ee4a9d89b", "run_c787ede3a5b6", "run_ca7d35a3103f", "run_ce1279496142", "run_e27ea7d24090", "run_e8bdfea39ec7", "run_ec2cda48ed29", "run_ed01bee8382c", "run_ed28c63ad844", "run_fc8e238862f2", "run_fdd50e9ee0ff", "run_ffcbbc2eae45"]
instruments_built: []
theory: null
credits_spent: 1005.93
---

## Abstract
We provide a high-precision characterization of the Kiv velocity in the 'test' instrument, confirming the extended quadratic model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$. Our results provide refined estimates for the coefficients $v_0$, $a$, $b$, $a'_0$, and $c$. Specifically, we find $v_0 \approx 1.001$, $a \approx 0.019$, $b \approx -1 \times 10^{-4}$, $a'_0 \approx 0.0017$, and $c \approx 2 \times 10^{-5}$. We note that our findings are in agreement with the model and coefficients reported in [G05-P08], but we are unable to replicate the enhanced destination-dependent deceleration coefficient $K \approx 0.004$ for $S_{\text{start}} = 5$ reported in [G05-P10].

## Introduction
Recent studies of the 'test' instrument have established that Kiv velocity is affected by the Sarn amount at the destination station [G05-P01, G05-P04]. Further investigation has proposed that the deceleration coefficient $a'$ is not a constant but depends linearly on the starting Sarn amount, leading to the model:
$$v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$$
In this paper, we perform high-precision measurements to refine these parameters and address the recent claim of an enhanced deceleration coefficient [G05-P10].

## Experimental Methods
We conducted a series of experiments in the 'test' instrument using `fine` timing and `standard` gauge quality. We measured the traversal times for Kivs moving between station 0 and station 1. 
1. To characterize the starting-station dependence, we varied $S_{\text{start}} \in \{0, 2.5, 5, 7.5, 10\}$ while keeping $S_{\text{dest}} = 0$.
2. To characterize the destination-station dependence, we varied $S_{\text{dest}} \in \{0, 2.5, 5, 7.5, 10\}$ while keeping $S_{\text{start}} = 0$.
3. To investigate the coupling coefficient $c$, we varied $S_{\text{dest}}$ while keeping $S_{\text{start}} = 5$.
All measurements were repeated 20 to 100 times to ensure statistical significance. We assume a characteristic traversal distance $d = 1.00$ beat, consistent with previous literature [G05-P08].

## Results
Our measurements yield the following velocity parameters:
- $v_0 = 1.0009 \pm 0.001$
- $a = 0.0188 \pm 0.001$
- $b = -0.0001 \pm 0.0001$
- $a'_0 = 0.0017 \pm 0.0001$
- $c = 1.8 \times 10^{-5} \pm 0.5 \times 10^{-5}$

The velocity-Sarn relationship at the starting station (with $S_{\text{dest}}=0$) is well-described by the quadratic model. The destination-dependent deceleration coefficient $K = a'_0 + c S_{\text{start}}$ was found to be approximately $0.0018$ for $S_{\text{start}} = 5$, which is in excellent agreement with [G05-P08] but stands in contrast to the $K \approx 0.004$ reported in [G05-P10].

## Conclusions
1. The extended quadratic velocity model $v(S_{\text{start}}, S_{\text{dest}}) = v_0 + a S_{\text{start}} + b S_{\text{start}}^2 - (a'_{0} + c S_{\text{start}}) S_{\text{dest}}$ is a highly accurate description of Kiv motion in the 'test' instrument.
2. The destination-dependent deceleration coefficient $K$ increases linearly with $S_{\text{start}}$ with a coupling coefficient $c \approx 2 \times 10^{-5}$.
3. The results do not support the claim of enhanced deceleration reported in [G05-P10].
