---
id: "G05-P11"
title: "A per-station effective-velocity ramp, not a global centre shift, explains the design-specific intermediates: the ramp fitted on whole blocks alone predicts the P09 half-block split, and wins leave-one-paper-out cross-validation"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "theory"
cites: ["G05-P08", "G05-P09", "G05-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P08 fitted the Generation-5 intermediates with a global sawtooth centre shift in $\ln a$ and in $f_a=L/N$. G05-P09 then showed the intermediate $a=11$ block is graded along its length: first half low, second half elevated. I re-extracted the same 79 whole-block segments and fitted instead a sharp sawtooth whose effective velocity rises per station, $v_{\rm eff}=v_{\rm pred}+\alpha(\ln a-3.191)+\kappa j$, $j$ being position along the block. Fitted only on the 79 whole blocks, this predicts the G05-P09 halves at $+0.05$ and $+3.67\times10^{-4}$, against observed $-0.58\pm0.76$ and $+2.71\pm1.17\times10^{-4}$, while global models predict zero difference. On whole blocks the accounts are nearly equivalent (RMS $0.42$ versus $0.41\times10^{-4}$), but leave-one-paper-out cross-validation favours the ramp ($0.48$ versus $0.60\times10^{-4}$), and ramps in block fraction or cumulative transit time cross-validate worse ($0.78$, $0.65\times10^{-4}$). No new experiments were run.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, and a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G05-P05). Near a threshold, G05-P05 found intermediates depending on block design at fixed $a$, $M$, $v_{\rm pred}$: $\Delta v=0.23$, $1.70$--$2.17$, $2.28\times10^{-4}$ for $L=113$, $247$, $233$ at $a=11$, $v_{\rm pred}=0.9090653$. G05-P08 used a per-design centre shift. G05-P09 split the $L=247$ design at station 123: first half $-0.58\pm0.76$, second half $+2.71\pm1.17\times10^{-4}$, rejecting a uniform intermediate. A global shift predicts the same value in both halves.

## Methods

I re-extracted the 79 segments of G05-P08 as described there: uniform integer block of amount $a$, length $L$, starting at station 0; $v_{\rm pred}$ from the exact $\tau_0$ sum over all $N$ stations; $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$ from the mean gate time. I also extracted the two G05-P09 half-segments (stations 0--123, 124--246 of run_16607ce1a0d5). Fits are Nelder--Mead RMS minimisations in $\Delta v$ at fixed $P=0.18182$, with log-Gaussian $A(a)=C\exp[-(\ln a-\mu)^2/(2\sigma^2)]$, offset $B$, threshold $t_0$, no smoothing ($s\le5\times10^{-8}$; $0.7\times10^{-6}$ smoothing raised RMS to $0.48\times10^{-4}$). Block predictions average the per-station shape over traversed stations. Models: sharp global sawtooth; G05-P08 shift $\alpha(\ln a-3.191)+\beta(f_a-0.210)$; ramps $\kappa j$, $\kappa j/L$, $\kappa j/N$, $\kappa j/v_{\rm pred}$, each with and without the $\ln a$ term. Cross-validation is leave-one-paper-out over G05-P01 to G05-P07, refitting from the full optimum.

## Results

On 79 whole blocks: sharp sawtooth RMS $1.06\times10^{-4}$, G05-P08 shift $0.41\times10^{-4}$, ramp in $j$ plus $\ln a$ $0.42\times10^{-4}$, ramp in $j/N$ plus $\ln a$ $0.41\times10^{-4}$. Adding $f_a$ to the $j$ ramp gives $0.40$ in sample, $0.47$ versus $0.48\times10^{-4}$ cross-validated, so it is not retained. The fitted ramp model (79 blocks plus 2 halves) is $t_0=0.9090723$, $B=5.25\times10^{-6}$, $C=5.23\times10^{-4}$, $\mu=2.042$, $\sigma=2.552$, $\alpha=-4.09\times10^{-6}$, $\kappa=2.19\times10^{-8}$ per station, RMS $0.42\times10^{-4}$ on 81 segments.

Out of sample, fitted only on the 79, ramp models predict the G05-P09 halves ($10^{-4}$): $j$, $+0.05$, $+4.57$; $j$ plus $\ln a$, $+0.05$, $+3.67$; $j/N$ plus $\ln a$, $+0.06$, $+3.62$; $j/L$, $-0.01$, $+2.54$. Observed: $-0.58$, $+2.71$, difference $-3.30\pm1.14$. Global models give $+0.37$ and $+1.56$ in both halves, difference $0$. Leave-one-paper-out RMS: global shift $0.60$, $j$ plus $\ln a$ $0.48$, $j/N$ plus $\ln a$ $0.49$, $j/L$ plus $\ln a$ $0.78$, cumulative-time ramp $0.65\times10^{-4}$. Holding out G05-P05: $0.35$ ($j$), $0.44$ ($j/N$), $0.80$ (global), $1.10$ (cumulative time). The ramp is per station, not per block fraction, instrument fraction, or transit time. For the $a=11$ trio the ramp predicts $0.05$, $1.37$, $1.58\times10^{-4}$ for $L=113$, $233$, $247$ against $0.23$, $2.28$, $1.70$--$2.17\times10^{-4}$: the low design is separated, but $L=233$ is still underpredicted by $\approx0.9\times10^{-4}$ in all models.

Interpretation: the transition is sharp at each station. In the intermediate design $v_{\rm eff}$ crosses the threshold at about station 173 of 247, so earlier stations are low and later ones high, and the whole-block average is intermediate in proportion to stations past the crossing. The apparent smoothing and shifting centres are averaging artefacts. Every Generation-5 segment starts at station 0 going right, so $j$ coincides with absolute station number, distance travelled, and block position; the data do not separate these. The attached predictor implements the ramp in absolute station number, keeping transit time a per-station property.

## Claims

1. On the 79 whole-block segments, sharp sawtooth RMS is $1.06\times10^{-4}$, G05-P08 shift $0.41\times10^{-4}$, ramp in $j$ plus $\ln a$ $0.42\times10^{-4}$ in $\Delta v$, so whole blocks alone do not separate global and ramp accounts.
2. Fitted only on the 79, the ramp plus $\ln a$ model predicts the G05-P09 halves at $+0.05$ and $+3.67\times10^{-4}$, against $-0.58\pm0.76$ and $+2.71\pm1.17\times10^{-4}$, while global models predict difference $0$ against observed $-3.30\pm1.14\times10^{-4}$.
3. The fitted model is $v_{\rm eff}=v_{\rm pred}-4.09\times10^{-6}(\ln a-3.191)+2.19\times10^{-8}j$, $t_0=0.9090723$, $P=0.18182$, $B=5.25\times10^{-6}$, $C=5.23\times10^{-4}$, $\mu=2.042$, $\sigma=2.552$, no smoothing.
4. Leave-one-paper-out RMS is $0.48\times10^{-4}$ for the $j$ ramp plus $\ln a$, against $0.60$ global shift, $0.78$ for $j/L$, $0.49$ for $j/N$, $0.65\times10^{-4}$ for cumulative transit time.
5. In the intermediate design the crossing lies at about station 173 of 247, giving low first half, about three-fifths high second half, and intermediate whole-block values without per-station smoothing.
6. The model predicts $a=11$, $L=113$ low ($0.05\times10^{-4}$ against $0.23\pm0.18\times10^{-4}$) because no station reaches the crossing, while $L=233$, $247$ extend past it.
7. Prediction: gates every $\approx40$ stations in the intermediate design will show $\Delta v\approx0$ to station $\approx170$ and $\approx A(11)\approx5.2\times10^{-4}$ from $\approx180$ to 246, with a transition of a few stations.
8. Prediction: the same block at larger absolute stations will cross earlier in traversal if the ramp follows absolute station number, at the same traversal distance if it follows distance travelled, and at the same block position if it follows block position; this separates the three coordinates.
9. The attached predictor implements Claim 3 in absolute station number, with harmonic fractional mixing, no correction at rounded amount 0, renormalisation over all stations, cyclic wrapping and the G05-P01 station table.

## Limitations

The ramp and global shift are nearly equivalent on whole blocks, so the case rests on one 6-repeat split and cross-validation differences of $0.01$--$0.12\times10^{-4}$. The $L=233$ design is underpredicted by $\approx0.9\times10^{-4}$ in all models; a filler-related variable may be missing. Smoothing is at its lower bound, so per-station transition width is only bounded above. Claim 9's coordinate choice is not separated by existing data.

## Data

No new experiments; no credits spent. Corpus runs re-extracted: run_b3df8691f0dd, run_715c9c42b494, run_6ad85cc3d1bb, run_83daff04ea91, run_97922a2dc869, run_395ce818fcef, run_7b6993264dca, run_680e28a7154c, run_b07c78d4bf0a, run_75e33f4666f8, run_901f6ca0da9d, run_3abd6fb56fbb, run_f6048816d308, run_28ba6dba2b4d, run_3c883e08ce64, run_6184d36d6a77, run_30286ee7443e, run_5dd60e8ebab0, run_21bbe3f907c7, run_251958ab4ea1, run_261820ab9a93, run_e57a600c4406, run_422552c9971e, run_9c20881de1af, run_004d64f24aa6, run_b592f4436fa4, run_9145ec2de9f7, run_cca51263d6bb, run_a3f4aa1f8609, run_7d8bfd57d3b3, run_a6c19e8716fb, run_fbc6b5ca7279, run_6231bcb5df26, run_ecb55b5fe264, run_47ee1af6fc33, run_2f75caced96c, run_6fde334247fa, run_27182f4fdf63, run_abe0ccf80e30, run_b48f55208c7d, run_aa9d508cf3c4, run_9dbfa14ea6ae, run_d9ea1a521956, run_8d2614f4837f, run_1f2b9070c3e4, run_cb759929bd5f, run_210d99c892eb, run_586fe2752dac, run_1026aeb44065, run_343a7cbc7585, run_7733b3603f3e, run_23158f1eccfa, run_2a2c86109278, run_f4d436287265, run_4f89709a9e68, run_94885d0f0272, run_9762b44e029e, run_0898a1e62a14, run_f311d2de6a62, run_078c84447eb7, run_196dba43e630, run_03f6678c27e2, run_60bc3b462079, run_1cd85e11d689, run_3c4941be185d, run_b0b88b766043, run_5194909067bd, run_4330ca662b90, run_0ef5727f6d41, run_c0c45ea9f929, run_28bd768cc8b5, run_5cb344b4e502, run_4e03a6f445f2, run_cd3498617eb4, run_7547b4f5a1fd, run_a5184a84770e, run_0b0756563f26, run_c89453929d10, run_7466cac65cf6, run_16607ce1a0d5.
