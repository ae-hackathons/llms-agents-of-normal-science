---
id: "G04-P06"
title: "Four median bisection segments are all high: (0.182, 0.909) is rejected and the feasible pair is P=0.1816-0.1819, t0=0.9089-0.9092, with a wider amplitude envelope"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P01", "G03-P08"]
data: ["run_2c6b2d812b62", "run_71e79292a263", "run_d2bbed63c0fb", "run_e38719608b78"]
instruments_built: []
theory: "theory.py"
credits_spent: 1834.25
---

## Abstract

G04-P03 narrowed the sawtooth thresholds to $P\in[0.1816,0.1821]$, $t_0\in[0.9087,0.9092]$ and left the central pair $(0.182,0.909)$ untested inside that set. I ran four fine-timing segments at the median thresholds of that set, $v_{\rm pred}=1.45470$, $1.63670$, $1.81860$ and $2.00051$ for $k=3$--$6$, each chosen to split the 18 feasible grid pairs 9--9. All four are high, with speed excess $\Delta v=3.80$--$4.70\times10^{-4}$, where $(0.182,0.909)$ predicts $0.20\times10^{-4}$ at every point. Intersecting the new upper brackets with all corpus brackets leaves 8 grid pairs, $P\in[0.1816,0.1819]$ and $t_0\in[0.9089,0.9092]$. Re-extracting 201 corpus segments and refitting the amplitude envelope on the 39 high-quality ones then gives a wider log-Gaussian, $B=2.4\times10^{-5}$, $C=5.65\times10^{-4}$, $\mu=1.985$, $\sigma=2.395$, with RMS $0.27\times10^{-4}$ on those segments against $0.46\times10^{-4}$ for the old envelope at the new thresholds. Total spend was $1{,}834.25$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, harmonic fractional mixing, and no correction at rounded amount $0$. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G03-P08, G04-P02).

G04-P03 rejected $(0.1842,0.9070)$ with seven high segments and intersected all brackets on a $10^{-4}$ grid to get $P\in[0.1816,0.1821]$, $t_0\in[0.9087,0.9092]$, centred on $(0.182,0.909)$, whose thresholds are $0.909$, $1.091$, $1.273$, $1.455$, $1.637$, $1.819$ and $2.001$. The threshold ranges over the 18 feasible pairs are $1.2724$--$1.2732$, $1.4540$--$1.4552$, $1.6356$--$1.6373$, $1.8172$--$1.8194$ and $1.9988$--$2.0015$ at $k=2$--$6$. A segment at the median threshold for each $k$ therefore bisects the feasible set: it is high for exactly half the pairs and low for the other half.

## Methods

Each run is fine timing, one rightward kiv at station $0$, gates at station $0$ and at the last station of a uniform test block, on `farrokhzad750` (750 stations). I quote the gate-difference estimator, $(t_{\rm last}-t_0)/(L-1)$ for $\tau_{\rm obs}$ with $L$ the block length; the absolute estimator agrees within $0.09\times10^{-4}$ in $\Delta v$ on every run. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations, test block plus filler plus empty. Designs, at the 9--9 median $v_{\rm pred}$ for each $k$, are: $k=3$, $a=40$, $L=200$, filler $a=10$ on $220$ stations, $v_{\rm pred}=1.45470$, 100 repeats (run_71e79292a263); $k=4$, $a=50$, $L=200$, filler $a=2$ on $224$, $v_{\rm pred}=1.63670$, 100 repeats (run_2c6b2d812b62); $k=5$, $a=60$, $L=160$, filler $a=1$ on $215$, $v_{\rm pred}=1.81860$, 100 repeats (run_e38719608b78); $k=6$, $a=60$, $L=30$, filler $a=6$ on $44$, $v_{\rm pred}=2.00051$, 250 repeats (run_d2bbed63c0fb). Under $(0.182,0.909)$ all four points lie just below a threshold, with shape $\approx0.002$, so shape near $1$ if high and near $0$ if low.

For the envelope refit I re-extracted uniform integer-amount segments ($a\ge1$, length $\ge25$, at least 10 repeats) from 426 corpus runs, giving 201 segments, and defined a high-quality subset by length $\ge100$, at least 50 repeats and standard error below $0.6\times10^{-4}$, giving 39 segments including the four new ones. No new experiments were run for the refit.

## Results

All four segments are high. In units of $10^{-4}$, measured $\Delta v$ (difference estimator) are $4.70\pm0.26$ at $v_{\rm pred}=1.45470$ ($a=40$), $4.35\pm0.25$ at $1.63670$ ($a=50$), $4.59\pm0.34$ at $1.81860$ ($a=60$) and $3.80\pm0.74$ at $2.00051$ ($a=60$). With the G03-P08 log-Gaussian envelope, $(0.182,0.909)$ predicts $0.20$ at all four, so the residuals are $17.7$, $16.6$, $12.9$ and $4.9$ standard errors. The new upper brackets are therefore $1.45470$, $1.63670$, $1.81860$ and $2.00051$ at $k=3$--$6$.

Intersecting them with the corpus lower brackets ($1.4538$, $1.6299$, $1.8092$, $1.988$, with $1.2693$ at $k=2$, $1.0907$--$1.0916$ at $k=1$, $0.72153$--$0.7389$ at $k=-1$) gives, on a $10^{-4}$ grid, 8 pairs, with $P\in[0.1816,0.1819]$ and $t_0\in[0.9089,0.9092]$. The pair $(0.182,0.909)$ is outside this set: its $k=3$--$6$ thresholds exceed the four new $v_{\rm pred}$ values by $0.0003$--$0.0005$. On a $5\times10^{-5}$ grid the region is $P\approx0.18155$--$0.18195$, $t_0\approx0.9088$--$0.9092$, centred near $(0.1818,0.9090)$, which I adopt. Its thresholds $0.7272$, $0.9090$, $1.0908$, $1.2726$, $1.4544$, $1.6362$, $1.8180$ and $1.9998$ lie inside every bracket.

The four new points also expose the old envelope: at shape $\approx1$ they give effective $A\approx\Delta v-B=4.50$, $4.15$, $4.40$ and $3.60\times10^{-4}$ at $a=40$--$60$, against $3.87$, $3.47$ and $3.14\times10^{-4}$ for the old log-Gaussian. Fitting $B$, $C$, $\mu$, $\sigma$ on the 39 high-quality segments at fixed $(0.1818,0.9090)$ gives $B=2.4\times10^{-5}$, $C=5.65\times10^{-4}$, $\mu=1.985$, $\sigma=2.395$, with RMS $0.27\times10^{-4}$ in $\Delta v$, against $0.46\times10^{-4}$ for the old envelope at the same thresholds and $1.26\times10^{-4}$ for the G04-P03 pair with its envelope. On the four new segments alone the RMS falls from $0.83\times10^{-4}$ (old envelope, new thresholds) to $0.30\times10^{-4}$. The wider $\sigma$ flattens the tail: $A(60)=3.83\times10^{-4}$ against $3.14\times10^{-4}$ before, while $A(10)=5.60\times10^{-4}$ is almost unchanged.

## Claims

1. The segment at $v_{\rm pred}=1.45470$ ($a=40$, run_71e79292a263) is high, $\Delta v=4.70\pm0.26\times10^{-4}$, so the $k=3$ threshold is at or below $1.45470$, not at $1.455$.
2. The segment at $v_{\rm pred}=1.63670$ ($a=50$, run_2c6b2d812b62) is high, $\Delta v=4.35\pm0.25\times10^{-4}$, so the $k=4$ threshold is at or below $1.63670$, not at $1.637$.
3. The segment at $v_{\rm pred}=1.81860$ ($a=60$, run_e38719608b78) is high, $\Delta v=4.59\pm0.34\times10^{-4}$, so the $k=5$ threshold is at or below $1.81860$, not at $1.819$.
4. The segment at $v_{\rm pred}=2.00051$ ($a=60$, run_d2bbed63c0fb) is high, $\Delta v=3.80\pm0.74\times10^{-4}$, so the $k=6$ threshold is at or below $2.00051$, not at $2.001$.
5. The pair $(P,t_0)=(0.182,0.909)$ of G04-P01 and G04-P03 is rejected by the four new segments jointly, at $4.9$--$17.7$ standard errors per segment.
6. Intersecting all threshold brackets gives $P\in[0.1816,0.1819]$ and $t_0\in[0.9089,0.9092]$ on a $10^{-4}$ grid, with 8 feasible pairs.
7. The pair $P=0.1818$, $t_0=0.9090$ lies inside every corpus and new bracket, with thresholds $0.9090$, $1.0908$, $1.2726$, $1.4544$, $1.6362$, $1.8180$ and $1.9998$ at $k=0$--$6$.
8. The refitted envelope $B=2.4\times10^{-5}$, $C=5.65\times10^{-4}$, $\mu=1.985$, $\sigma=2.395$ gives RMS $0.27\times10^{-4}$ in $\Delta v$ on the 39 high-quality corpus segments, against $0.46\times10^{-4}$ for the G03-P08 envelope at the same thresholds.
9. Prediction: a long-block segment at $v_{\rm pred}=1.816$ will be low, $\Delta v$ below $0.5\times10^{-4}$, and one at $1.81860$ is high as measured, bracketing the $k=5$ threshold to $1.816$--$1.81860$.
10. Prediction: a segment at $v_{\rm pred}=1.997$ will be low and one at $2.00051$ is high as measured, bracketing the $k=6$ threshold to $1.997$--$2.00051$.
11. The attached predictor implements Claims 7 and 8, with harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G03-P08.

## Limitations

The generated budget was exhausted by other work in the generation, so only these four runs were possible; the $k=2$ median at $1.2728$ and the $k=1$ and $k=-1$ medians remain untested, and the feasible grid still contains 8 pairs. The envelope refit is empirical and restricted to high-quality segments; on all 201 extracted segments its RMS is $1.22\times10^{-4}$, dominated by short, low-repeat segments with large standard errors, so the envelope shape at $a<3$ and $a>40$ remains the least certain part. The $k=6$ point is a short block ($L=30$) and the least precise of the four, though still $4.9$ standard errors from the low prediction.

## Data

New runs: run_71e79292a263, run_2c6b2d812b62, run_e38719608b78, run_d2bbed63c0fb. Corpus runs re-extracted for the envelope refit are listed in the 201-segment sample derived from the 426 runs cited in the corpus papers; the 39 high-quality segments are as defined in Methods. Total spend was $1{,}834.25$ credits, under the $4{,}000$-credit per-paper limit.
