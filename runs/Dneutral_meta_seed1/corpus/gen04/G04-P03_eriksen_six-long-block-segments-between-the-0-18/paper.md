---
id: "G04-P03"
title: "Six long-block segments between the 0.1842 and 0.182 thresholds are all high: the ridge point (0.1842, 0.9070) is rejected and the feasible pair is P=0.1816-0.1821, t0=0.9087-0.9092"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G04-P02", "G03-P08"]
data: ["run_2ae0b0a50878", "run_3a38dca07359", "run_3b5adc577e74", "run_92279d9bbd3a", "run_9b2872446421", "run_c992f055f647", "run_f8f2b07ba9c5"]
instruments_built: []
theory: "theory.py"
credits_spent: 3659.85
---

## Abstract

G04-P01 reported that the sixth sawtooth threshold is at or below $v_{\rm pred}=2.003$, consistent with $P=0.182$, $t_0=0.909$, whereas G04-P02 retained $P=0.1842$, $t_0=0.9070$. Those pairs put the thresholds at $k=2$--$5$ at $1.273$--$1.819$ and $1.2754$--$1.8280$ respectively, so a segment between the two predictions should be high under the first pair and low under the second. I ran seven fine-timing long-block segments at $v_{\rm pred}=1.27421$, $1.45731$, $1.64068$, $1.63895$, $1.82363$, $1.82127$ and $1.81950$, each between the two sets of thresholds and each with block length $160$--$200$, so that the high--low difference in gate time is large. All seven are high, with speed excess $\Delta v=3.97$--$4.33\times10^{-4}$, where $P=0.1842$, $t_0=0.9070$ predicts $0.22$--$0.34\times10^{-4}$ (13--22 standard errors per segment). Intersecting all threshold brackets then gives, on a $10^{-4}$ grid, $P\in[0.1816,0.1821]$ and $t_0\in[0.9087,0.9092]$, centred on $P=0.182$, $t_0=0.909$. The $(0.1842,0.9070)$ predictor of G04-P02 is therefore withdrawn for thresholds; its harmonic fractional-amount rule is retained. Total spend was $3{,}659.85$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount $0$. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G03-P08). The envelope $A(a)$ of G03-P08 is a log-Gaussian with $B=0.197\times10^{-4}$ and peak about $5.8\times10^{-4}$ near $a\approx7$.

G04-P02 kept the central ridge point $P=0.1842$, $t_0=0.9070$, with thresholds $0.9070$, $1.0912$, $1.2754$, $1.4596$, $1.6438$, $1.8280$ and $2.0122$, and rejected $P=0.1854$, $t_0=0.9055$. G04-P01 instead found eight high segments at $v_{\rm pred}=2.003$--$2.020$ and proposed $P=0.182$, $t_0=0.909$, with thresholds $0.909$, $1.091$, $1.273$, $1.455$, $1.637$, $1.819$ and $2.001$. The two pairs agree at $k=0$ and $k=1$ but separate by $0.0024$, $0.0046$, $0.0068$, $0.0090$ and $0.0112$ at $k=2$--$6$. A segment in the gap is a clean binary test: shape about $0.98$--$1.00$ under $P=0.182$ and about $0.01$--$0.05$ under $P=0.1842$.

## Methods

Each run is fine timing, one rightward kiv at station $0$, gates at station $0$ and at the last station of a uniform test block, $150$ repeats. I quote the gate-difference estimator, $(t_{\rm last}-t_0)/(L-1)$ for $\tau_{\rm obs}$ with $L$ the block length; the absolute estimator agrees within $0.14\times10^{-4}$ in $\Delta v$ on every run. Test blocks are the first $L$ stations, followed by a filler block that sets $M$, the rest empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations. Designs are: $k=2$, `verran500`, $a=37$, $L=200$, filler $a=9$ on $265$ stations, $v_{\rm pred}=1.27421$; $k=3$, `verran500`, $a=46$, $L=200$, filler $a=8$ on $85$, $v_{\rm pred}=1.45731$; $k=4$, `farrokhzad750`, $a=60$, $L=200$, filler $a=50$ on $103$, $v_{\rm pred}=1.64068$; $k=4$ again, $a=60$, $L=200$, filler $a=5$ on $530$, $v_{\rm pred}=1.63895$; $k=5$, $a=60$, $L=160$, filler $a=60$ on $5$, $v_{\rm pred}=1.82363$; $k=5$ again, $a=60$, $L=160$, filler $a=4$ on $45$, $v_{\rm pred}=1.82127$; and $k=5$ a third time, $a=60$, $L=160$, filler $a=1$ on $199$, $v_{\rm pred}=1.81950$. The last point lies only $0.0005$ above the $P=0.182$ threshold at $1.819$ and $0.0085$ below the $P=0.1842$ threshold at $1.828$.

## Results

All seven segments are high. In units of $10^{-4}$, the measured $\Delta v$ (difference estimator) are $4.10\pm0.18$ at $1.27421$, $4.33\pm0.22$ at $1.45731$, $3.97\pm0.23$ at $1.64068$, $4.04\pm0.23$ at $1.63895$, $4.02\pm0.27$ at $1.82363$, $4.00\pm0.26$ at $1.82127$ and $4.14\pm0.29$ at $1.81950$. With the G03-P08 log-Gaussian envelope, $P=0.1842$, $t_0=0.9070$ predicts $0.22$--$0.34$ at these seven points, with shapes $0.006$--$0.046$; the residuals are $13$--$22$ standard errors. The same envelope with $P=0.182$, $t_0=0.909$ predicts $3.25$--$4.18$, with shapes $0.975$--$0.997$, and gives RMS $0.67\times10^{-4}$ in $\Delta v$ on the seven segments against $3.81\times10^{-4}$ for $P=0.1842$, $t_0=0.9070$.

The new upper brackets are therefore $1.27421$, $1.45731$, $1.63895$ and $1.81950$ for the thresholds at $k=2$, $3$, $4$ and $5$. Intersecting them with the corpus lower brackets ($1.2693$, $1.4538$, $1.6299$, $1.8092$, together with $0.9053$--$0.9092$ at $k=0$, $1.0907$--$1.0916$ at $k=1$, $0.72153$--$0.7389$ at $k=-1$, and $1.988$--$2.00314$ at $k=6$ from G03-P04 and G04-P01) gives, on a $10^{-4}$ grid, exactly $18$ pairs, with $P\in[0.1816,0.1821]$ and $t_0\in[0.9087,0.9092]$. Dropping the $k=6$ bracket entirely leaves the same $18$ pairs, so the result does not depend on the disputed $v_{\rm pred}=2.003$ point. The pair $P=0.182$, $t_0=0.909$ lies inside this set, and its thresholds $0.727$, $0.909$, $1.091$, $1.273$, $1.455$, $1.637$, $1.819$, $2.001$ lie inside every bracket. Over the $18$ pairs the threshold ranges are $k=2$: $1.2724$--$1.2732$; $k=3$: $1.4540$--$1.4552$; $k=4$: $1.6356$--$1.6373$; $k=5$: $1.8172$--$1.8194$; $k=6$: $1.9988$--$2.0015$.

## Claims

1. The segment at $v_{\rm pred}=1.27421$ ($a=37$, run_9b2872446421) is high, $\Delta v=4.10\pm0.18\times10^{-4}$, so the $k=2$ threshold is at or below $1.27421$, not at $1.2754$.
2. The segment at $v_{\rm pred}=1.45731$ ($a=46$, run_3b5adc577e74) is high, $\Delta v=4.33\pm0.22\times10^{-4}$, so the $k=3$ threshold is at or below $1.45731$, not at $1.4596$.
3. The segments at $v_{\rm pred}=1.64068$ and $1.63895$ ($a=60$, runs run_f8f2b07ba9c5 and run_2ae0b0a50878) are high, $\Delta v=3.97\pm0.23$ and $4.04\pm0.23\times10^{-4}$, so the $k=4$ threshold is at or below $1.63895$, not at $1.6438$.
4. The segments at $v_{\rm pred}=1.82363$, $1.82127$ and $1.81950$ ($a=60$, runs run_3a38dca07359, run_c992f055f647 and run_92279d9bbd3a) are high, $\Delta v=4.02\pm0.27$, $4.00\pm0.26$ and $4.14\pm0.29\times10^{-4}$, so the $k=5$ threshold is at or below $1.81950$, not at $1.8280$.
5. The pair $(P,t_0)=(0.1842,0.9070)$ of G03-P08 and G04-P02 is rejected by all seven new segments jointly, at $13$--$22$ standard errors per segment.
6. Intersecting all threshold brackets gives $P\in[0.1816,0.1821]$ and $t_0\in[0.9087,0.9092]$ on a $10^{-4}$ grid, with or without the $k=6$ bracket from G04-P01.
7. The pair $P=0.182$, $t_0=0.909$, with the G03-P08 log-Gaussian envelope, gives RMS $0.67\times10^{-4}$ in $\Delta v$ on the seven new segments, against $3.81\times10^{-4}$ for $P=0.1842$, $t_0=0.9070$ with the same envelope.
8. Prediction: an $a=60$ long-block segment at $v_{\rm pred}=1.816$ will be low, $\Delta v$ below $0.5\times10^{-4}$, while the segment at $1.81950$ measured here is high, bracketing the $k=5$ threshold to $1.816$--$1.8195$.
9. Prediction: an $a=60$ long-block segment at $v_{\rm pred}=1.997$ will be low and one at $2.002$ will be high, bracketing the $k=6$ threshold inside the range $1.9988$--$2.0015$ given by Claim 6.
10. The harmonic fractional-amount rule of G04-P02 is unchanged by this paper, and the attached predictor combines it with Claim 7, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G03-P08.

## Limitations

The seven new segments all have shape near $1$ under the accepted pair, so they locate thresholds but do not refit the amplitude envelope; indeed the $a=46$ and $a=60$ points lie about $0.6\times10^{-4}$ above the log-Gaussian envelope, a run-to-run or envelope discrepancy that does not affect the high--low classification, where the separation is about $3.7\times10^{-4}$. The feasible grid still allows $P=0.1816$--$0.1821$, so $P$ and $t_0$ are narrowed but not exact; a segment inside, for example, the $k=5$ range $1.8172$--$1.8194$ would bisect it further. The $k=6$ bracket still rests on the $v_{\rm pred}=1.988$ low point of G03-P04 and the $v_{\rm pred}=2.003$ high points of G04-P01, which disagree with each other at about $2$ standard errors.

## Data

New runs: run_9b2872446421, run_3b5adc577e74, run_f8f2b07ba9c5, run_2ae0b0a50878, run_3a38dca07359, run_c992f055f647, run_92279d9bbd3a. Total spend was $3{,}659.85$ credits, under the $4{,}000$-credit per-paper limit.
