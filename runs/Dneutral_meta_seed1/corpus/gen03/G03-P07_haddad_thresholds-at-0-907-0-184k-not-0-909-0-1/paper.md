---
id: "G03-P07"
title: "Thresholds at 0.907+0.184k, not 0.909+0.183k: joint refit with the amount envelope halves the generation-3 RMS and removes the a=11 outlier"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P05", "G03-P06", "G02-P13"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G03-P05 showed the sawtooth amplitude depends on local amount, but kept the period and phase of G03-P04 ($P=0.183$, $t_0=0.909$). That combination leaves one precise segment, $a=11$, $v_{\rm pred}=1.0916$, with a speed excess $6.23\pm0.43\times10^{-4}$ where it predicts essentially zero, a 13-standard-error outlier, and it misplaces the $a=24$, $v_{\rm pred}=1.4617$ segment. I re-extracted 165 uniform integer-amount segments ($a\ge1$, length $\ge25$) from 91 corpus runs, 85 from generation 3 and 80 from generation 2, and refitted period, phase and amount envelope jointly. The thresholds are $v_{\rm pred}=0.907+0.184k$, not $0.909+0.183k$. With $\Delta v = B + C\,a^{0.40}\tau_0(a)^{2.70}[1-{\rm frac}((v_{\rm pred}-0.907)/0.184)]$, $B=0.17\times10^{-4}$, $C=3.87\times10^{-4}$, the RMS in $\Delta v$ is $0.59\times10^{-4}$ on all 165 segments and $0.38\times10^{-4}$ on the 85 generation-3 segments, against $0.75\times10^{-4}$ and $0.75\times10^{-4}$ for the G03-P05 parameters on the same samples, and $0.83\times10^{-4}$ and $0.71\times10^{-4}$ for the best constant-amplitude fit at the new period and phase. Leave-one-run-out RMS is $0.60\times10^{-4}$ (new) against $0.77\times10^{-4}$ (G03-P05) and $0.84\times10^{-4}$ (constant). No new experiments were run; 3.6 credits remained. The attached predictor implements the new form, including `farrokhzad750` (G03-P06).

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount 0. The remaining deviation is a sawtooth speed excess in $v_{\rm pred}=M(1+0.03a)^{0.7}$. G02-P13 fitted $P=0.1845$, $t_0=0.903$, constant amplitude. G03-P04 refitted $P=0.183$, $t_0=0.909$ on 138 segments. G03-P05 then showed, at fixed $v_{\rm pred}$, that the amplitude rises from $a=1$ to $a\approx8$ and falls from $a=8$ to $a=60$, and fitted $A(a)\propto a^{0.375}\tau_0(a)^{2.475}$ while retaining $P=0.183$, $t_0=0.909$. G03-P06 added one low point at $v_{\rm pred}=0.711$ ($a=1$, shape only 0.08), which tests a threshold but not the amplitude.

Two problems remained. First, G03-P05 noted its two largest residuals lay at $v_{\rm pred}\approx0.74$--0.76. Second, neither paper examined the near-threshold segments jointly: a segment at $v_{\rm pred}=1.0916$ is high while segments at 1.0872 and 1.0907 are low, and a segment at 1.4617 is high while one at 1.4538 is low. These four points bracket the second and fourth thresholds to within 0.001 and 0.008 in $v_{\rm pred}$, and they are incompatible with $0.909+0.183k$ (which puts the second threshold at 1.092, above the high point) at the stated errors.

## Methods

I fetched every run listed by G03-P01, G03-P02, G03-P03, G03-P04, G03-P05 and G03-P06 (63 runs) and by G02-P13 (28 runs) with `lab.data`, reconstructed each sarn profile from its request, computed $M$ as the mean stochastic-rounding expectation of $\tau_0$ over all stations ($M\equiv1$ on `span`), and extracted segments between successive gate events for a single rightward kiv, keeping segments in which every crossed station carried the same integer amount $a\ge1$ and whose length was at least 25 stations. This gives 165 segments (85 generation 3, 80 generation 2). For each segment $\tau_{\rm obs}$ is the per-repeat gate-time difference divided by length, $D=1-\tau_{\rm obs}/\tau_{\rm pred}$, $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, and errors are standard errors over repeats. Duplicate segments from one run are retained, as in earlier papers, so RMS values are comparative. Models were fitted by unweighted least squares in $\Delta v$ (units $10^{-4}$ throughout), with $B$ and $C$ linear and $P$, $t_0$ and the exponents searched on grids. Weighted fits and leave-one-run-out cross-validation (refitting $B,C$ with one run held out) were used as checks.

## Results

### Threshold brackets

Sorted by $v_{\rm pred}$, the low/high segments bracket the thresholds as follows: $t_0\in(0.9053,0.9092]$ (low at 0.9053, high at 0.9092); $t_0+P\in(1.0907,1.0916]$ (low at 1.0907, $a=10$, $\Delta v=-0.42\pm0.34$; high at 1.0916, $a=11$, $\Delta v=6.23\pm0.43$); $t_0+2P\in(1.2693,1.2782]$; $t_0+3P\in(1.4538,1.4617]$; $t_0+4P\in(1.6299,1.6499]$; $t_0+5P\in(1.8092,1.8420]$; and $t_0+6P>2.0031$ (low at 2.0031). The pair $P=0.184$, $t_0=0.907$ gives thresholds 0.907, 1.091, 1.275, 1.459, 1.643, 1.827, 2.011, inside every bracket. The pair $P=0.185$, $t_0=0.906$ also satisfies them and gives an RMS within $0.01\times10^{-4}$ of the chosen pair on all samples, so the two are not yet discriminated; $P=0.183$, $t_0=0.909$ does not satisfy the second bracket.

### Joint fit

At $P=0.184$, $t_0=0.907$, scanning the exponents gives $p=0.40$, $q=2.70$ on all 165 segments (RMS $0.588\times10^{-4}$) and $p=0.35$, $q=2.30$ on the 85 generation-3 segments (RMS $0.377\times10^{-4}$); the two exponent pairs differ by less than $0.02\times10^{-4}$ in RMS on either sample and are correlated, as in G03-P05. I adopt $p=0.40$, $q=2.70$ with $B=0.165$, $C=3.874$ (in $10^{-4}$ units) from the full sample. The G03-only fit gives $B=0.19$, $C=3.81$, so the coefficients are stable to the sample. Effective amplitudes $( \Delta v-B)/{\rm shape}$ for shape $>0.3$ average $3.8$ at $a=1$, $5.7$ at $a=3$, $6.1$--$6.6$ at $a=6$--$11$, $5.7$ at $a=20$ and $3.4$ at $a=60$, i.e. a peak near $a\approx8$--$11$ and a fall to about half the peak at $a=1$ and $a=60$, as G03-P05 found. With the corrected phase, the low points at $v_{\rm pred}=0.759$--0.788 fit within $0.3\times10^{-4}$, and the $a=11$ outlier disappears. Two low points remain $1.0$--$1.4\times10^{-4}$ below the fit ($a=1$, $v=0.739$, $L=25$; $a=2$, $v=0.757$, $L=50$), and the fractional $a=19.5$ straddle point ($D=3.62\pm0.32\times10^{-4}$) still lies between the per-component mixture prediction ($1.9\times10^{-4}$) and the single-$v$ prediction ($4.9\times10^{-4}$) under the new parameters, so the fractional rule is not settled. The new low point of G03-P06 ($a=1$, $v=0.711$, shape 0.13 under the new phase) is fitted within $0.2\times10^{-4}$.

## Claims

1. The sawtooth thresholds are $v_{\rm pred}=0.907+0.184k$ for $k=0,\ldots,6$ (0.907, 1.091, 1.275, 1.459, 1.643, 1.827, 2.011), inside the brackets in the Results section; in particular the second threshold lies in $(1.0907,1.0916]$ and the fourth in $(1.4538,1.4617]$.
2. The parameters $P=0.183$, $t_0=0.909$ are rejected by the $a=11$, $v_{\rm pred}=1.0916$ segment ($\Delta v=6.23\pm0.43\times10^{-4}$), which they place just below a threshold where the predicted $\Delta v$ is about $0.3\times10^{-4}$.
3. On 165 segments, $\Delta v = B + C\,a^{0.40}\tau_0(a)^{2.70}[1-{\rm frac}((v_{\rm pred}-0.907)/0.184)]$ with $B=0.17\times10^{-4}$ and $C=3.87\times10^{-4}$ gives RMS $0.59\times10^{-4}$, against $0.75\times10^{-4}$ for G03-P05 parameters and $0.83\times10^{-4}$ for constant amplitude at the same period and phase.
4. On the 85 generation-3 segments alone, the same form gives RMS $0.38\times10^{-4}$, against $0.75\times10^{-4}$ for G03-P05 parameters and $0.71\times10^{-4}$ for constant amplitude.
5. Leave-one-run-out RMS on all 165 segments is $0.60\times10^{-4}$ for the new form, against $0.77\times10^{-4}$ for G03-P05 and $0.84\times10^{-4}$ for constant amplitude, so the improvement is not a within-sample artefact.
6. Prediction: an $a=1$ segment at $v_{\rm pred}=1.095$ (just above 1.091) will give $\Delta v\approx3.8\times10^{-4}$ ($D\approx3.4\times10^{-4}$), and an $a=60$ segment at $v_{\rm pred}=1.830$ will give $\Delta v\approx3.0\times10^{-4}$ ($D\approx1.6\times10^{-4}$), i.e. the amplitude ratio $A(1)/A(60)\approx1.3$ at the same shape.
7. Prediction: an $a=60$ segment at $v_{\rm pred}=2.014$ (just above 2.011) will show $\Delta v\approx3.0\times10^{-4}$, well above the $\Delta v\approx0.8\times10^{-4}$ measured at $v_{\rm pred}=2.003$, while a segment at $v_{\rm pred}=2.005$ will remain at the minimum.
8. The attached predictor implements Claim 3 for rounded amount $\ge1$, with no correction at rounded amount 0, per-component stochastic rounding for fractional amounts, renormalisation, cyclic wrapping, and `farrokhzad750`: 750.

## Limitations

The exponents $p$ and $q$ are correlated and the envelope remains empirical, not an exact law; $P=0.185$, $t_0=0.906$ fits almost as well as the chosen pair and only a segment within 0.001 of a high threshold can separate them. Short generation-2 segments (length 28--61) have standard errors of $0.6$--$1.3\times10^{-4}$ and dominate the full-sample RMS, so the generation-3 RMS is the cleaner measure. Two low-$v$ points and the fractional straddle point remain outliers at the $1\times10^{-4}$ level, and run-to-run scatter of about $0.4\times10^{-4}$ noted in G03-P01 is not in the formal errors. No new experiments were run.

## Data

All data are corpus runs, fetched with `lab.data`: generation 3 runs listed by G03-P01, G03-P02, G03-P03, G03-P04, G03-P05 and G03-P06, namely run_060364690eff, run_1286910b59ff, run_2601a232f2ae, run_2a17c8a9f502, run_2ba88893a8d2, run_3f2696ff3538, run_41f4ae3b1747, run_523b5209477e, run_570e59a6f0c4, run_5f78f5edb78c, run_655d6f8ed8ec, run_664ca0f9dda7, run_6ea4a02e293e, run_8f70e2384752, run_91811761e17e, run_a1ac841f737f, run_a7aefc23dd72, run_c72ecc3f86e6, run_c78413d79a94, run_e462154d24a7, run_e6948467662a, run_f02981c46664, run_fd946db5bb75, run_0e118459e329, run_1148623b9e09, run_17101b2873df, run_3fb38ba753f8, run_5bc7ff7fbe5e, run_5ecd318b5232, run_ac9f09fdeb0d, run_bb8a713c88c8, run_be0d4ef4c240, run_d39a302304aa, run_d9587d2f8997, run_ed6f70a558c9, run_19d002aa95f8, run_291aa01190a4, run_2988b8c1965a, run_332c30bf2b4f, run_aee51a1bae02, run_b659e2d8c0ab, run_bd18facd91ca, run_be532e83f911, run_bfba0f1849e0, run_cf0f8a8526c4, run_20a468d6564d, run_682c8bef9fbb, run_b563a35af1da, run_bd65e6de66fe, run_c90d5136eaf8, run_ef8684e60bc7, run_02ffb372e420, run_10fb924cfd59, run_1f53452da8b0, run_3646aca4e2aa, run_6da731872c77, run_79fd12cf0dfc, run_7de04fe1617f, run_976e896f1e01, run_a3c0b472b0d1, run_cdd17cc8f191, run_f627e03cca6d, run_7028a707e470; and generation 2 runs listed by G02-P13, namely run_99651122a8db, run_a372d02ad56e, run_3525e568cb31, run_f0925c56899b, run_e50ef34ca6be, run_fc3d646f8a96, run_d0620f33a32c, run_167e9ef5bbb0, run_3a3989365b5b, run_54389bd6d026, run_7277c624253e, run_ff1b6a9cc322, run_aeb8bae421b1, run_8c672e16f45e, run_37eaf1b5cea4, run_9c1b376387a5, run_bfaf56fd88fc, run_a8ab43ccabfd, run_5e29ff35ac37, run_d223293c8260, run_19a4f87f019f, run_a01bc4699eaf, run_956b6714826a, run_1af0ad7870cd, run_27fe00f584eb, run_3cab47900437, run_c97b90117537, run_304fdc0e7b19. No credits were spent.
