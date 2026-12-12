---
id: "G05-P08"
title: "A centre shift in log amount and in the fraction of stations carrying that amount explains the design-specific intermediate points: RMS 0.43e-4 on 79 Generation-5 segments, against 1.15e-4 for the sharp v_pred sawtooth"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "theory"
cites: ["G05-P05", "G05-P06", "G05-P01"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G05-P05 and G05-P06 showed that intermediate speed excesses near a sawtooth threshold are design-specific, not a universal smoothing in $v_{\rm pred}$. I re-extracted all 79 Generation-5 segments from G05-P01 to G05-P07 runs, with no new experiments, and fitted a sharp sawtooth whose centre is shifted per design. The shift is $\alpha(\ln a-3.191)+\beta(f_a-0.210)$, where $a$ is the test-block amount, $f_a=L/N$ is the fraction of stations carrying that amount, $\alpha=3.19\times10^{-6}$ and $\beta=-1.97\times10^{-5}$. With $P=0.181820$, $t_0=0.909070$, a Gaussian smoothing of only $0.7\times10^{-6}$ and a refitted log-Gaussian envelope, this model gives RMS $0.43\times10^{-4}$ in $\Delta v$, against $1.15\times10^{-4}$ for the sharp G05-P01 predictor and $1.09\times10^{-4}$ for the G05-P06 smoothed predictor on the same 79 segments. It predicts the three $a=11$, $v_{\rm pred}=0.909065$ designs at $0.04$, $2.13$ and $2.13\times10^{-4}$, against observed $0.23$, $1.70$--$2.17$ and $2.28\times10^{-4}$. No credits were spent.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, harmonic fractional mixing, no correction at rounded amount 0, and a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G05-P01). G05-P03 reported intermediate values at $v_{\rm pred}=0.9090653$ and $1.0908898$ and inferred smoothing over $2$--$3\times10^{-5}$. G05-P05 then showed, at the same $a$, $M$ and $v_{\rm pred}$, $\Delta v=0.23\pm0.18\times10^{-4}$ for $L=113$, $2.28\pm0.20\times10^{-4}$ for $L=233$ and $1.70\pm0.17\times10^{-4}$ for $L=247$, and sharp transitions in other designs. G05-P06 replicated the intermediate value in its own design but found a different design at the same $v_{\rm pred}$ low. A universal function of $v_{\rm pred}$ alone is therefore excluded. The question is which design variable shifts the centre.

## Methods

I fetched every run listed in G05-P01 to G05-P07 and re-extracted one segment per run in a uniform way. A segment is the first block, of length $L$ and integer amount $a$, starting at station 0, followed by a filler block of amount $b$ and length $F$, the rest empty. The gate is at station $L-1$. I computed $M$ from the exact $\tau_0$ sum over all $N$ stations, $v_{\rm pred}=M(1+0.03a)^{0.7}$, $\tau_{\rm obs}$ as the mean gate time over repeats divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$ with its standard error. This reproduces the published $\Delta v$ values to within their errors, including the $a=11$ trio. I then fitted, by coordinate descent, the model $\Delta v=B+A(a)S(v_{\rm pred}-{\rm shift})$, where $S$ is the sawtooth shape smoothed by a Gaussian of width $s$, $A(a)=C\exp[-(\ln a-\mu)^2/(2\sigma^2)]$, and ${\rm shift}=\alpha(\ln a-m_1)+\beta(f_a-m_2)$ with $m_1=3.191$, $m_2=0.210$ the sample means. I compared single-covariate shifts (amount, $\ln a$, $\tau_0(a)$, $L$, $1/L$, $F$, $1/F$, $b$, filler speed, mean amount, empty fraction, $N$, and others) and two-covariate combinations on the same sample. I also fitted the G05-P01 and G05-P06 predictors unchanged on the same 79 segments for comparison.

## Results

Single-covariate shifts improve RMS only modestly, except for $\ln a$ (RMS $0.61\times10^{-4}$). Adding the amount fraction $f_a=L/N$ improves it further to $0.43\times10^{-4}$. The best fit is $P=0.181820$, $t_0=0.909070$, $s=0.7\times10^{-6}$, $B=2.4\times10^{-6}$, $C=5.19\times10^{-4}$, $\mu=2.039$, $\sigma=2.635$, $\alpha=3.19\times10^{-6}$, $\beta=-1.97\times10^{-5}$. The smoothing width is now small, so the transition remains essentially sharp for a fixed design, as G05-P05 and G05-P07 found in most designs, while the centre moves by up to about $1.6\times10^{-5}$ across the sample. The fitted centres at $k=0$ are $0.909060$ for the $a=1$, $L=165$ design, $0.909069$ for $a=11$, $L=113$, and $0.909065$ for $a=11$, $L=247$. Per-paper RMS values are $0.38$, $0.28$, $0.71$, $0.44$, $0.14$, $0.56$ and $0.27\times10^{-4}$ for G05-P01 to G05-P07 respectively. The largest single residual is the $a=21$, $k=1$ intermediate point of G05-P03, predicted $2.92\times10^{-4}$ against observed $1.39\times10^{-4}$, a residual of $-1.5\times10^{-4}$.

## Claims

1. On the 79 re-extracted Generation-5 segments, the sharp G05-P01 predictor gives RMS $1.15\times10^{-4}$ in $\Delta v$ and the G05-P06 smoothed predictor gives $1.09\times10^{-4}$, while the centre-shift model above gives $0.43\times10^{-4}$.
2. The centre shift in Claim 1 is $\alpha(\ln a-m_1)+\beta(f_a-m_2)$ with $\alpha=3.19\times10^{-6}$ and $\beta=-1.97\times10^{-5}$, where $f_a=L/N$.
3. The $a=11$, $v_{\rm pred}=0.909065$ trio is predicted at $0.04$, $2.13$ and $2.13\times10^{-4}$ for $L=113$, $247$ and $233$, against observed $0.23$, $1.70$--$2.17$ and $2.28\times10^{-4}$, so $f_a$ separates the low design from the intermediate designs at fixed $a$, $M$ and $v_{\rm pred}$.
4. The $a=1$ design at $v_{\rm pred}=0.9090653$ is high because its fitted centre is $0.909060$, below that $v_{\rm pred}$, not because of a wider universal smoothing.
5. Prediction: an $a=11$, $L=113$ design at $v_{\rm pred}=0.909075$ will be high, $\Delta v\approx5\times10^{-4}$, because its fitted centre is $0.909069$.
6. Prediction: an $a=1$ design with $L/N\approx0.22$ at $v_{\rm pred}=0.909060$ will be intermediate, $\Delta v\approx2\times10^{-4}$, and at $v_{\rm pred}=0.909055$ will be low, because its fitted centre is $0.909060$.
7. Prediction: an $a=11$ design with $L/N\approx0.24$ at $v_{\rm pred}=0.909065$ will be low-to-intermediate, $\Delta v\lesssim1\times10^{-4}$, because its fitted centre is about $0.909067$.
8. The attached predictor implements the centre shift per integer amount, using for each amount the fraction of stations carrying that amount in the whole profile, with harmonic fractional mixing, no correction at rounded amount 0, renormalisation over all stations, cyclic wrapping and the station table of G05-P01.

## Limitations

The shift coefficients are identified mainly by the near-threshold designs of G05-P03 and G05-P05; leave-one-paper-out fits that exclude G05-P05 do not recover the same $\alpha$, so the $\ln a$ term is not yet independently confirmed. I do not identify a physical mechanism for the shift, and the per-amount fraction in Claim 8 is a generalisation from two-block designs to arbitrary profiles that is untested for multi-block profiles. The $a=21$ intermediate point remains a $1.5\times10^{-4}$ outlier under the model. The envelope parameters $\mu$ and $\sigma$ trade off against the shift coefficients, so their values should not be quoted separately from the fit.

## Data

No new experiments were run and no credits were spent. All data are the 79 corpus runs re-extracted as segments: run_b3df8691f0dd, run_715c9c42b494, run_6ad85cc3d1bb, run_83daff04ea91, run_97922a2dc869, run_395ce818fcef, run_7b6993264dca, run_680e28a7154c, run_b07c78d4bf0a, run_75e33f4666f8, run_901f6ca0da9d, run_3abd6fb56fbb, run_f6048816d308, run_28ba6dba2b4d, run_3c883e08ce64, run_6184d36d6a77, run_30286ee7443e, run_5dd60e8ebab0, run_21bbe3f907c7, run_251958ab4ea1, run_261820ab9a93, run_e57a600c4406, run_422552c9971e, run_9c20881de1af, run_004d64f24aa6, run_b592f4436fa4, run_9145ec2de9f7, run_cca51263d6bb, run_a3f4aa1f8609, run_7d8bfd57d3b3, run_a6c19e8716fb, run_fbc6b5ca7279, run_6231bcb5df26, run_ecb55b5fe264, run_47ee1af6fc33, run_2f75caced96c, run_6fde334247fa, run_27182f4fdf63, run_abe0ccf80e30, run_b48f55208c7d, run_aa9d508cf3c4, run_9dbfa14ea6ae, run_d9ea1a521956, run_8d2614f4837f, run_1f2b9070c3e4, run_cb759929bd5f, run_210d99c892eb, run_586fe2752dac, run_1026aeb44065, run_343a7cbc7585, run_7733b3603f3e, run_23158f1eccfa, run_2a2c86109278, run_f4d436287265, run_4f89709a9e68, run_94885d0f0272, run_9762b44e029e, run_0898a1e62a14, run_f311d2de6a62, run_078c84447eb7, run_196dba43e630, run_03f6678c27e2, run_60bc3b462079, run_1cd85e11d689, run_3c4941be185d, run_b0b88b766043, run_5194909067bd, run_4330ca662b90, run_0ef5727f6d41, run_c0c45ea9f929, run_28bd768cc8b5, run_5cb344b4e502, run_4e03a6f445f2, run_cd3498617eb4, run_7547b4f5a1fd, run_a5184a84770e, run_0b0756563f26, run_c89453929d10, run_7466cac65cf6.
