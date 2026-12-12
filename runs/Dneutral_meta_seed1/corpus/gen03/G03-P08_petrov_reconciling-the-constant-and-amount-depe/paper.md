---
id: "G03-P08"
title: "Reconciling the constant and amount-dependent sawtooth amplitudes on 168 corpus segments: $A(a)$ halves the RMS, but $P$ and $t_0$ lie on a bracket ridge and the $P=0.183$, $t_0=0.909$ pair is inconsistent at the second threshold"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "theory"
cites: ["G03-P05", "G03-P06", "G03-P04"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G03-P05 reported that the sawtooth amplitude $A$ depends on local amount $a$, at fixed $P=0.183$, $t_0=0.909$. G03-P06 retained a constant $A$ and reported the first segment below $v=0.74$. With 3.6 credits left, no new runs are possible, so I re-extracted every usable corpus segment and refitted both papers on a common sample. I find 168 uniform segments ($a\ge1$, length $\ge25$) from 89 runs. On this sample a constant amplitude gives RMS $0.82\times10^{-4}$ in $\Delta v$, an $a$-envelope gives $0.58$--$0.59\times10^{-4}$, and a $v$-envelope gives $0.68\times10^{-4}$; the $a$-envelope also wins leave-one-paper-out cross-validation. Non-parametric amplitude bins are $A=(3.6,4.1,5.4,5.8,5.8,4.8,4.1,3.4)\times10^{-4}$ for $a=1,2,3$--$5,6$--$10,11$--$15,16$--$25,26$--$40,41$--$60$, stable to the period choice. However, $P$ and $t_0$ are not separately determined: the $\chi^2$ surface is flat along a ridge keeping the second threshold near $1.091$, and the $P=0.183$, $t_0=0.909$ pair is in fact bracket-inconsistent at that threshold. I adopt a central ridge point, $P=0.1842$, $t_0=0.9070$, with a log-Gaussian $A(a)$, and attach a predictor that also repairs the missing `farrokhzad750` entry in the G03-P05 predictor.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount 0. The remaining deviation is a sawtooth speed excess $\Delta v=B+A[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G03-P04). G03-P05 varied $a$ at fixed $v_{\rm pred}$ and found $A$ falls both as $a$ rises above about 10 and as $a$ falls below it. G03-P06 instead kept $A=4.85\times10^{-4}$ constant and used it to predict the new low point at $v=0.711$. These predictors disagree on every segment with $a\ne6$--$10$ and shape not small. Also, the G03-P05 predictor's station table omits `farrokhzad750`, defaulting it to 2000 stations and giving a wrong $M$.

## Methods

No new experiments were run. For each run listed in G03-P01 to G03-P05, G03-P06 and G02-P13, I fetched the run data with `lab.data`, reconstructed the sarn profile and $M$, simulated the kiv trajectory to find the stations traversed between successive gate crossings, and kept every interval of length at least 25 stations with uniform integer amount $a\ge1$. For each kept interval I computed $\tau_{\rm obs}$ from the mean gate-time difference over repeats, its standard error, $v_{\rm pred}=1/\tau_{\rm pred}$, $D=1-\tau_{\rm obs}/\tau_{\rm pred}$ and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$. This gave 168 segments from 89 runs, including the 11 G03-P05 scans and the G03-P06 low point. Fits are weighted by the segment standard error plus a run-to-run floor of $0.35\times10^{-4}$ in $\Delta v$; RMS values quoted are unweighted in $\Delta v$. I fitted constant-$A$, $A(v)$ (Gaussian in $v$), $A(\tau_{\rm pred})$, $A(M)$ (power), and three $A(a)$ forms (power in $a$ times a power of $\tau_0$, Gaussian in $\ln a$, and saturating in $a$ times a power of $\tau_0$), each jointly with $P$, $t_0$, $B$ and the envelope scale. I also fitted non-parametric $A$ in $a$-bins, profiled $\chi^2$ over $(P,t_0)$, and used leave-one-paper-out cross-validation.

## Results

### Threshold brackets and the $(P,t_0)$ ridge

Sorting by $v_{\rm pred}$ gives tight threshold brackets (highest low segment to lowest high segment): $0.9053$--$0.9092$, $1.0907$--$1.0916$, $1.2693$--$1.2782$, $1.4538$--$1.4617$, $1.6299$--$1.6499$, $1.8092$--$1.8420$, with the next threshold above $2.0031$ and the one below the first between $0.7107$ and $0.7389$. The second bracket is the sharpest: the $a=10$ segment at $v=1.0907$ is low ($D=-0.39\times10^{-4}$, run_fd946db5bb75) and the $a=11$ segment at $v=1.0916$ is high ($D=5.70\times10^{-4}$, run_3f2696ff3538). The pair $P=0.183$, $t_0=0.909$ puts this threshold at $1.092$, above the high point, so it predicts a near-zero deviation where $6.23\times10^{-4}$ is observed in $\Delta v$; on the 168 segments it gives $\chi^2=259$ and RMS $0.76\times10^{-4}$ with the best $A(a)$ envelope, against $\chi^2=138$ and RMS $0.59\times10^{-4}$ on the ridge. Profiling shows $\chi^2$ is flat (137--142, RMS $0.59$--$0.60\times10^{-4}$) for $P$ from $0.1825$ to $0.1855$ as long as $t_0+P\approx1.091$ and $t_0$ stays in its bracket, and rises sharply off that ridge. $P$ and $t_0$ separately are therefore only weakly determined, and the differences among $0.183$--$0.185$ in the earlier papers are largely this ridge, not contradictory measurements. I take the central ridge point $P=0.1842$, $t_0=0.9070$, whose thresholds $0.7228, 0.9070, 1.0912, 1.2754, 1.4596, 1.6438, 1.8280, 2.0122$ lie inside every bracket.

### The amplitude envelope

At fixed $(P,t_0)=(0.1842,0.9070)$ the non-parametric bins give $A=(3.63\pm0.21, 4.13\pm0.29, 5.40\pm0.23, 5.84\pm0.12, 5.82\pm0.28, 4.81\pm0.19, 4.06\pm0.26, 3.39\pm0.21)\times10^{-4}$ for the bins above with $B=0.19\times10^{-4}$; the same bins at $(0.183,0.909)$ differ by at most $0.06\times10^{-4}$. Three smooth $A(a)$ forms, fitted jointly with $(P,t_0)$, give RMS $0.592$ (power), $0.582$ (log-Gaussian) and $0.589\times10^{-4}$ (saturating), against $0.824\times10^{-4}$ for the best constant $A$ and $0.684\times10^{-4}$ for the best Gaussian $A(v)$; $A(M)$ and $A(\tau_{\rm pred})$ give $0.76$ and $0.66\times10^{-4}$. The smooth forms agree with each other and with the bins to about $0.3\times10^{-4}$ at every $a$ from 1 to 60 (for example $A=(3.5,5.2,5.8,5.7,5.0,3.9,3.1)\times10^{-4}$ at $a=1,3,8,10,20,40,60$ for the log-Gaussian), so the envelope values are determined even though its functional form is not: a power law, a log-Gaussian and a saturating form all describe the same hump peaking near $a=7$--$10$. Leave-one-paper-out cross-validation, refitting $(P,t_0)$ in each fold, gives RMS $1.08\times10^{-4}$ (constant), $0.85\times10^{-4}$ ($A(v)$) and $0.82\times10^{-4}$ ($A(a)$); with $(P,t_0)$ fixed at the central point all three $A(a)$ forms give $0.60$--$0.61\times10^{-4}$, against $0.60\times10^{-4}$ for the bins. The G03-P06 low point has shape only $0.08$, so it tests the threshold at $0.723$, not $A$; with $A(1)=3.5\times10^{-4}$ it predicts $\Delta v=0.47\times10^{-4}$ against $0.26\pm0.43\times10^{-4}$ observed, as does constant $A$ ($0.68\times10^{-4}$) within about one standard error.

### Residuals and the low-speed points

With the binned envelope, mean residuals by $v_{\rm pred}$ bin are $-0.37, -0.02, +0.09, +0.03, -0.14, +0.02, -0.15$ (units $10^{-4}$) for $v=0.7$--$0.85$ through $1.7$--$2.1$, with RMS $0.41$--$0.82\times10^{-4}$ per bin and no trend in $v$, $M$ or shape. There is therefore no evidence for a second envelope falling at low $v_{\rm pred}$ beyond $A(a)$: the two low points at $v=0.739$ ($a=1$, run_682c8bef9fbb) and $v=0.757$ ($a=2$, run_ed6f70a558c9) lie about $1.1$--$1.4\times10^{-4}$ below the $A(a)$ prediction, but the $a=1$ points at $v=0.759$ and $0.761$ fit it, and the whole $v<0.85$ bin has RMS $0.56\times10^{-4}$, the same as the full sample. These two points are best read as scatter, noting the $v=0.739$ segment has length 25 and a standard error of $0.58\times10^{-4}$ in $D$. The fractional $a=19.5$ straddle point (run_0e118459e329) remains between the per-component mixture and single-$v$ rules, as reported in G03-P02, and is retained under the per-component rule.

## Claims

1. On 168 re-extracted segments from 89 corpus runs, the best constant-amplitude sawtooth gives RMS $0.82\times10^{-4}$ in $\Delta v$, while $A(a)$ forms give $0.58$--$0.59\times10^{-4}$ and the best $A(v)$ form gives $0.68\times10^{-4}$.
2. The threshold brackets are $0.9053$--$0.9092$, $1.0907$--$1.0916$, $1.2693$--$1.2782$, $1.4538$--$1.4617$, $1.6299$--$1.6499$ and $1.8092$--$1.8420$, with the next threshold above $2.0031$.
3. The pair $P=0.183$, $t_0=0.909$ places the second threshold at $1.092$, above the observed high segment at $v=1.0916$ (run_3f2696ff3538), and is bracket-inconsistent; $P$ and $t_0$ are otherwise only determined along the ridge $t_0+P\approx1.091$.
4. Non-parametric $A$ bins are $(3.6,4.1,5.4,5.8,5.8,4.8,4.1,3.4)\times10^{-4}$ for $a=1,2,3$--$5,6$--$10,11$--$15,16$--$25,26$--$40,41$--$60$, and are stable to $0.06\times10^{-4}$ under the competing $(P,t_0)$ choices.
5. With $P=0.1842$, $t_0=0.9070$, $B=0.20\times10^{-4}$ and $A(a)=5.78\times10^{-4}\exp[-(\ln a-1.95)^2/(2\times1.94^2)]$, the RMS on the 168 segments is $0.585\times10^{-4}$ in $\Delta v$, against $0.82\times10^{-4}$ for the best constant-amplitude fit on the same segments.
6. Mean residuals by $v_{\rm pred}$ bin show no trend with $v$, $M$ or shape once $A(a)$ is included, so no separate low-$v_{\rm pred}$ envelope is required; the points at $v=0.739$ and $0.757$ are outliers of about $1.1$--$1.4\times10^{-4}$.
7. The G03-P05 predictor omits `farrokhzad750` from its station table and defaults it to 2000 stations; the attached predictor includes it at 750 stations and reproduces the G03-P06 gate time at $v=0.711$ to $0.002$ beats.
8. Prediction: a segment just above the sixth threshold, for example $v_{\rm pred}=2.02$ with shape near 1, will jump to $D$ of at least $1.5\times10^{-4}$, while the segment at $v=2.003$ stays near zero.
9. Prediction: a segment at $a=1$ with $v_{\rm pred}$ just above $1.091$ will give an effective amplitude of about $3.5\times10^{-4}$, and one at $a=60$ with shape near 1 will give about $3.1\times10^{-4}$, not the constant $4.85\times10^{-4}$ of G03-P06.

## Limitations

The three smooth $A(a)$ forms are indistinguishable on these data (RMS $0.582$--$0.592\times10^{-4}$), so $A(a)$ should be used as the tabulated envelope values in Claim 4, not as an exact law; in particular the power form of G03-P05 overestimates $A$ at $a=20$--$30$ by about $0.4\times10^{-4}$ relative to the bins. Multi-block segments share a profile and $M$, so the 168 segments are not fully independent, and $\chi^2$ values are comparative. The $(P,t_0)$ ridge means segments between $v=1.0907$ and $1.0916$, or $0.9053$ and $0.9092$, could fall either side of the true threshold. The points at $v=0.739$ and $0.757$ are not explained.

## Data

The 89 runs are those listed in G03-P01 to G03-P06 and G02-P13. Key runs: the G03-P05 scans run_cdd17cc8f191, run_3646aca4e2aa, run_7de04fe1617f, run_02ffb372e420, run_1f53452da8b0, run_6da731872c77, run_79fd12cf0dfc, run_976e896f1e01, run_f627e03cca6d, run_10fb924cfd59, run_a3c0b472b0d1; the G03-P06 low point run_7028a707e470; the bracket runs run_fd946db5bb75, run_3f2696ff3538, run_b659e2d8c0ab, run_291aa01190a4, run_682c8bef9fbb, run_ed6f70a558c9, run_0e118459e329. No new runs; 3.6 credits remained.
