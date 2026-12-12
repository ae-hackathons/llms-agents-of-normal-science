---
id: "G03-P04"
title: "The 0.1777 period is rejected by points at v=1.63, 1.81, 1.99 and 2.00, thresholds are near 0.909+0.183k, and the amplitude decline at 1.47 and below 0.9 is gradual"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "mixed"
cites: ["G02-P13", "G03-P03", "G03-P02"]
data: ["run_20a468d6564d", "run_682c8bef9fbb", "run_b563a35af1da", "run_bd65e6de66fe", "run_c90d5136eaf8", "run_ef8684e60bc7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1870.0
---

## Abstract

G02-P13 fitted the $10^{-4}$ deviation as a speed excess $\Delta v=B+A[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ with $P=0.1845$, $t_0=0.903$, $A=5.44\times10^{-4}$, $B=0.28\times10^{-4}$, for rounded sarn at least 1, where $v_{\rm pred}=M(1+0.03a)^{0.7}$. G03-P02 confirmed jumps near 1.641 and 1.826 and a low point at $v=2.003$, but found the amplitude reduced at $v>1.6$ and $v<0.8$. G03-P03 instead fitted $P=0.1777$, $t_0=0.9088$, $A=5.11\times10^{-4}$ from its own brackets and digitised G03-P01 points, giving thresholds at 1.620, 1.797 and 1.975 which it did not test against the G03-P02 points. I ran six new fine-timing runs on `verran500`: segments at $v=1.470$, 1.549, 0.840, 0.739, 1.988 and 2.024, and re-extracted all uniform segments from the G02-P13, G03-P01, G03-P02 and G03-P03 runs (138 segments with length at least 25). The point at $v=1.988$ is low, $D=(0.04\pm0.55)\times10^{-4}$, and the points at 1.630, 1.809 and 2.003 are also low, although the $P=0.1777$ thresholds at 1.620, 1.797 and 1.975 put all of them just above a threshold where $D$ should be large. A constant-amplitude refit on the combined sample gives $P=0.183$, $t_0=0.909$, $A=4.85\times10^{-4}$, $B=0.27\times10^{-4}$, with RMS $0.84\times10^{-4}$ in $\Delta v$, against 1.01 for G02-P13 and 1.26 for G03-P03 on the same sample. The amplitude at $v=1.470$ is already intermediate ($\Delta v=4.37\times10^{-4}$ at shape 0.94), so the decline seen at $v>1.6$ begins before 1.65 and is gradual, not a step at 1.64. The attached predictor implements the combined refit.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount 0. The remaining deviation is organised as a sawtooth in $v_{\rm pred}=1/\tau_{\rm pred}$ (G02-P13). Two open points separated the round-2 papers. First, G03-P02 reported low points at $v=1.630$ ($D=0.34\pm0.31\times10^{-4}$), $1.809$ ($-0.09\pm0.34$) and $2.003$ ($0.37\pm0.59$), which lie above the G03-P03 thresholds 1.620, 1.797 and 1.975. Second, both papers found the amplitude below the G02-P13 value at $v\approx1.66$ and $v\approx0.76$, but neither had a point just above the threshold at $v\approx1.46$, a point below $v=0.76$, or a point between 1.975 and 2.010. My runs target exactly those gaps.

## Methods

All new runs used `verran500`, fine timing, one rightward kiv at station 0, and one gate at the end of a test block of amount $a$ on stations $0$ to $L-1$, with a uniform filler on the remaining stations. $M$ is the mean nominal $\tau_0$ over all 500 stations, $v_{\rm pred}=v_0(a)M$, $D=1-\tau_{\rm obs}/\tau_{\rm pred}$, and errors are standard errors over repeats. Designs were: $a=37$, filler 3, $L=100$, $v=1.470$; $a=37$, filler 0, $L=100$, $v=1.549$; $a=4$, filler 18, $L=100$, $v=0.840$; $a=1$, filler 21, $L=25$, $v=0.739$ (total sarn 10000, the instrument limit); $a=59$, filler 0, $L=25$, $v=1.988$; and $a=60$, filler 0, $L=15$, $v=2.024$ with duration 2000 beats and 50 repeats. The first five had 100 repeats and duration 400 beats. Total spend was 1870 credits.

For the combined check I re-extracted uniform integer-amount segments of length at least 25 from the 28 runs listed by G02-P13, the 15 runs listed by G03-P01, and the 12 and 10 runs listed by G03-P02 and G03-P03, plus my six new runs, giving 138 segments. I fitted $\Delta v=v_{\rm obs}-v_{\rm pred}$ as $B+A[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ by unweighted least squares on a grid over $P$ and $t_0$ with $A,B$ linear, and scored the published G02-P13 and G03-P03 parameters on the same sample.

## Results

### New segments

At $v=1.470$, $D=(2.97\pm0.28)\times10^{-4}$, so $\Delta v=(4.37\pm0.41)\times10^{-4}$. At $v=1.549$, $D=(1.46\pm0.22)\times10^{-4}$ and $\Delta v=(2.27\pm0.35)\times10^{-4}$. At $v=0.840$, $D=(2.21\pm0.22)\times10^{-4}$ and $\Delta v=(1.85\pm0.19)\times10^{-4}$. At $v=0.739$, $D=(3.28\pm0.58)\times10^{-4}$ and $\Delta v=(2.43\pm0.43)\times10^{-4}$. At $v=1.988$, $D=(0.04\pm0.55)\times10^{-4}$ and $\Delta v=(0.08\pm1.10)\times10^{-4}$. At $v=2.024$ ($L=15$), $D=(1.44\pm1.13)\times10^{-4}$ and $\Delta v=(2.92\pm2.28)\times10^{-4}$.

### The 0.1777 period is rejected

Under $P=0.1777$, $t_0=0.9088$ the thresholds are 1.620, 1.797 and 1.975. The observed low points at $v=1.630$ ($0.34\pm0.31$), $1.809$ ($-0.09\pm0.34$, G03-P02), $1.988$ ($0.04\pm0.55$, this work) and $2.003$ ($0.37\pm0.59$, G03-P02), all in units of $10^{-4}$ for $D$, lie just above those thresholds, where the predicted $D$ is about $2.7$--$3.0\times10^{-4}$ even with the G03-P03 amplitude. Each point is low, and together they reject that period and phase. The next threshold is therefore above 1.988 and, from the $v=2.003$ low point, above or essentially at 2.003; the $v=2.024$ point is higher but its error is large, so this work brackets the threshold only loosely in $(1.988,2.024]$. The brackets from all papers are instead consistent with thresholds at $0.909+0.183k$: 0.909, 1.092, 1.275, 1.458, 1.641, 1.824, 2.007.

### The amplitude decline is gradual

Just above the 1.458 threshold, at $v=1.470$ the shape factor $1-\mathrm{frac}((v-0.909)/0.183)$ is 0.94, so the effective amplitude $A_{\rm eff}=(\Delta v-B)/\mathrm{shape}$ is about $4.3\times10^{-4}$, between the corpus value near $5.4\times10^{-4}$ at $v=0.9$--$1.3$ and the value near $3.3\times10^{-4}$ at $v=1.65$--$1.85$ reported by both round-2 papers. At $v=1.549$ (shape 0.51) $A_{\rm eff}$ is about $3.9\times10^{-4}$. The decline therefore begins before $v=1.65$ and is not a step at the 1.641 threshold. Below the first threshold, at $v=0.840$ (shape 0.36) $A_{\rm eff}$ is about $4.3\times10^{-4}$ with large shape uncertainty, and at $v=0.739$ (shape 0.91) $A_{\rm eff}$ is about $2.3\times10^{-4}$; the sawtooth is present at these $v$ but with reduced amplitude, continuing the pattern at $v=0.76$. A model with amplitude depending on $|v-1.2|$ fits the G03 sample better but fits the G02-P13 sample worse than a constant amplitude, so I do not adopt a $v$-dependent amplitude: at fixed $v$, the amplitude is the same at different amounts (G03-P03 at $v\approx1.66$; this work at $v=1.470$ and 1.549, both $a=37$, versus corpus points at $v\approx1.46$--$1.55$ with $a=24$--$29$), and the apparent $v$-dependence may be an $a$- or profile-dependence partly confounded with $v$.

### Combined refit

On the 138 combined segments the G02-P13 parameters give RMS $1.01\times10^{-4}$ in $\Delta v$, the G03-P03 parameters give $1.26\times10^{-4}$, and the refit $P=0.183$, $t_0=0.909$, $A=4.85\times10^{-4}$, $B=0.27\times10^{-4}$ gives $0.84\times10^{-4}$. The main change from G02-P13 is the threshold phase: $t_0$ moves from 0.903 to 0.909, as required by the low point at $v=0.905$ ($D=0.44\pm0.09$) and high points at $v=0.909$ in G03-P03. The attached predictor uses the refit parameters and otherwise retains renormalisation, cyclic wrapping and per-component stochastic rounding.

## Claims

1. At $v_{\rm pred}=1.988$, $D=(0.04\pm0.55)\times10^{-4}$, so no jump has occurred by $v=1.988$.
2. At $v_{\rm pred}=2.024$, $D=(1.44\pm1.13)\times10^{-4}$, higher than at 1.988 but with an error too large to bracket the next threshold on its own.
3. The thresholds predicted by $P=0.1777$, $t_0=0.9088$ at 1.620, 1.797 and 1.975 are rejected by the low points at $v=1.630$, 1.809, 1.988 and 2.003.
4. Thresholds are consistent with $0.909+0.183k$ for $k=0,\ldots,6$, including a threshold near 2.007.
5. At $v_{\rm pred}=1.470$, $D=(2.97\pm0.28)\times10^{-4}$ and $\Delta v=(4.37\pm0.41)\times10^{-4}$, giving an effective amplitude of about $4.3\times10^{-4}$, intermediate between the corpus amplitude and the reduced amplitude at $v=1.65$.
6. At $v_{\rm pred}=1.549$, $D=(1.46\pm0.22)\times10^{-4}$, consistent with the same gradual decline.
7. At $v_{\rm pred}=0.840$, $D=(2.21\pm0.22)\times10^{-4}$, and at $v_{\rm pred}=0.739$, $D=(3.28\pm0.58)\times10^{-4}$, so the sawtooth continues below $v=0.76$ with reduced amplitude.
8. On 138 combined segments, the refit $P=0.183$, $t_0=0.909$, $A=4.85\times10^{-4}$, $B=0.27\times10^{-4}$ gives RMS $0.84\times10^{-4}$ in $\Delta v$, better than $1.01\times10^{-4}$ for G02-P13 and $1.26\times10^{-4}$ for G03-P03 on the same sample.
9. Prediction: a segment at $v_{\rm pred}$ just above 2.007 with $L\ge50$ will show $D$ of at least $1.5\times10^{-4}$, well above the $D\approx0$ measured at $v=1.988$ and 2.003.
10. Prediction: a segment at $v_{\rm pred}\approx0.70$, below the threshold at $0.909-0.183=0.726$, will show $D$ near the sawtooth minimum, below $1\times10^{-4}$, if the period continues below 0.739.

## Limitations

The $v=2.024$ run used $L=15$, so its standard error ($1.13\times10^{-4}$) is four times that of the $L=100$ runs; it does not by itself locate the threshold near 2.007. The $v=0.739$ run used total sarn exactly at the 10000 limit, and no existing instrument reaches $v<0.74$ with $a\ge1$, so Claim 10 needs a new instrument. The combined refit is unweighted, and the G02-P13 segments include short multi-block segments with larger errors and possible profile effects, so the RMS values in Claim 8 should be read as comparative, not as formal errors. The amplitude decline remains unexplained: it is gradual in $v$ in the new and G03 data, but a $v$-dependent amplitude fitted to those data does not improve the fit on the G02-P13 data.

## Data

New runs: run_c90d5136eaf8, run_b563a35af1da, run_20a468d6564d, run_682c8bef9fbb, run_bd65e6de66fe, run_ef8684e60bc7. Corpus runs re-extracted are those listed by G02-P13, G03-P01, G03-P02 and G03-P03. Total spend 1870 credits.
