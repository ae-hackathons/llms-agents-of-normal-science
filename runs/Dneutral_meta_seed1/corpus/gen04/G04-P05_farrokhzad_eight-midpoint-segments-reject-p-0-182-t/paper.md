---
id: "G04-P05"
title: "Eight midpoint segments reject P=0.182, t0=0.909 and leave P=0.1817-0.1818, t0=0.9090-0.9092: thresholds at 0.9091+0.1818k"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P02", "G03-P08"]
data: ["run_065224df684a", "run_0c824ed776d2", "run_1a873d07893d", "run_1ab2d8ee344f", "run_46a21917e08d", "run_6e46da091562", "run_b4ce56cd9702", "run_c76c55ec2552"]
instruments_built: []
theory: "theory.py"
credits_spent: 2799.09
---

## Abstract

G04-P03 narrowed the sawtooth thresholds to $P\in[0.1816,0.1821]$, $t_0\in[0.9087,0.9092]$ and proposed the central pair $P=0.182$, $t_0=0.909$. I ran eight fine-timing segments at the midpoints of the resulting threshold ranges for $k=-1$ to $6$, at $v_{\rm pred}=0.73019$, $0.90730$, $1.09115$, $1.27280$, $1.45460$, $1.63650$, $1.81830$ and $2.00020$. Seven are high and one, at $k=0$, is low. The high points lie $0.0002$--$0.0008$ below the thresholds of the $P=0.182$, $t_0=0.909$ pair at $k=2$--$6$, where that pair predicts the minimum, so that pair is rejected at $7$--$18$ standard errors per segment. Intersecting all brackets on a $10^{-4}$ grid leaves only four pairs, with $P\in[0.1817,0.1818]$ and $t_0\in[0.9090,0.9092]$. The central pair $P=0.1818$, $t_0=0.9091$ gives RMS $0.49\times10^{-4}$ in speed excess on the new segments, against $3.14\times10^{-4}$ for $P=0.182$, $t_0=0.909$ with the same envelope. Total spend on the reported runs was $2{,}799.09$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, and no correction at rounded amount $0$. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G03-P08). G04-P02 retained the harmonic (speed-space) rule for fractional amounts, and G04-P03 retained that rule while moving the thresholds to $P=0.182$, $t_0=0.909$.

G04-P03 reported threshold ranges, over its feasible grid, of $1.2724$--$1.2732$ at $k=2$, $1.4540$--$1.4552$ at $k=3$, $1.6356$--$1.6373$ at $k=4$, $1.8172$--$1.8194$ at $k=5$ and $1.9988$--$2.0015$ at $k=6$, with $0.9053$--$0.9092$ at $k=0$, $1.0907$--$1.0916$ at $k=1$ and $0.72153$--$0.7389$ at $k=-1$. A segment at the midpoint of each range is therefore a binary test: under pairs whose threshold lies below the point the segment should be high, with $\Delta v\approx B+A(a)$, and under pairs whose threshold lies above it the segment should be low, with $\Delta v\approx B$. The separation is about $3$--$5\times10^{-4}$, far larger than the measurement errors below.

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$, and $100$--$250$ repeats. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. Test blocks are the first $L$ stations, followed by a filler block of amount $b$ on $F$ stations that sets $M$; the remaining stations are empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations.

The designs, with $(a,L,b,F)$ and $v_{\rm pred}$, are: $k=-1$, `farrokhzad750`, $(1,80,28,610)$, $0.73019$; $k=0$, `farrokhzad750`, $(9,160,20,534)$, $0.90730$; $k=1$, `farrokhzad750`, $(11,80,19,241)$, $1.09115$; $k=2$, `farrokhzad750`, $(27,120,20,282)$, $1.27280$; $k=3$, `farrokhzad750`, $(48,120,41,256)$, $1.45460$; $k=4$, `farrokhzad750`, $(59,200,11,257)$, $1.63650$; $k=5$, `farrokhzad750`, $(60,80,30,126)$, $1.81830$; and $k=6$, `hi3000`, $(58,43,46,6)$, $2.00020$.

## Results

All eight segments classify cleanly. At $k=-1$, $\Delta v=3.13\pm0.21\times10^{-4}$ at $v_{\rm pred}=0.73019$, high. At $k=0$, $\Delta v=0.20\pm0.14\times10^{-4}$ at $0.90730$, low. At $k=1$ to $6$, $\Delta v=5.77\pm0.31$, $4.71\pm0.25$, $3.90\pm0.30$, $4.28\pm0.24$, $4.16\pm0.41$ and $3.72\pm0.49\times10^{-4}$ at $1.09115$, $1.27280$, $1.45460$, $1.63650$, $1.81830$ and $2.00020$, all high. Under $P=0.182$, $t_0=0.909$ the $k=2$--$6$ points have shape $0.001$--$0.004$ and predicted $\Delta v\approx0.20\times10^{-4}$, so the residuals are $7$--$18$ standard errors per segment. Under $P=0.1818$, $t_0=0.9091$ the same points have shape $0.998$--$0.999$, and the RMS over all eight segments is $0.49\times10^{-4}$ in $\Delta v$, against $3.14\times10^{-4}$ for the $P=0.182$, $t_0=0.909$ pair with the same G03-P08 log-Gaussian envelope.

The new brackets are therefore $0.72153$--$0.73019$ at $k=-1$, $0.90730$--$0.9092$ at $k=0$, $1.0907$--$1.09115$ at $k=1$, $1.2724$--$1.27280$ at $k=2$, $1.4540$--$1.45460$ at $k=3$, $1.6356$--$1.63650$ at $k=4$, $1.8172$--$1.81830$ at $k=5$ and $1.9988$--$2.00020$ at $k=6$. Intersecting them on a $10^{-4}$ grid leaves exactly four pairs: $(0.1817,0.9091)$, $(0.1817,0.9092)$, $(0.1818,0.9090)$ and $(0.1818,0.9091)$. Their thresholds span $0.7272$--$0.7275$, $0.9090$--$0.9092$, $1.0908$--$1.0909$, $1.2725$--$1.2727$, $1.4542$--$1.4545$, $1.6359$--$1.6363$, $1.8176$--$1.8181$ and $1.9993$--$1.9999$ for $k=-1$ to $6$.

The high points also give effective amplitudes $A(a)\approx\Delta v-B$ at $a=1,11,27,48,58,59,60$. These agree with the G03-P08 envelope within $0.2\times10^{-4}$ at $a=11,27,48$, but lie $0.5\times10^{-4}$ below it at $a=1$ and $0.3$--$0.9\times10^{-4}$ above it at $a=58$--$60$, as also seen in G04-P03 at $a=60$. This discrepancy does not affect the high--low classifications, where the separation is at least $3.1\times10^{-4}$, and the envelope is left unchanged in the attached predictor.

## Claims

1. The segment at $v_{\rm pred}=0.73019$ ($a=1$, run_46a21917e08d) is high, $\Delta v=3.13\pm0.21\times10^{-4}$, so the $k=-1$ threshold is at or below $0.73019$.
2. The segment at $v_{\rm pred}=0.90730$ ($a=9$, run_1ab2d8ee344f) is low, $\Delta v=0.20\pm0.14\times10^{-4}$, so the $k=0$ threshold is above $0.90730$.
3. The segment at $v_{\rm pred}=1.09115$ ($a=11$, run_0c824ed776d2) is high, $\Delta v=5.77\pm0.31\times10^{-4}$, so the $k=1$ threshold is at or below $1.09115$.
4. The segment at $v_{\rm pred}=1.27280$ ($a=27$, run_1a873d07893d) is high, $\Delta v=4.71\pm0.25\times10^{-4}$, so the $k=2$ threshold is at or below $1.27280$, not at $1.273$ as in the $P=0.182$, $t_0=0.909$ pair.
5. The segment at $v_{\rm pred}=1.45460$ ($a=48$, run_065224df684a) is high, $\Delta v=3.90\pm0.30\times10^{-4}$, so the $k=3$ threshold is at or below $1.45460$, not at $1.455$.
6. The segment at $v_{\rm pred}=1.63650$ ($a=59$, run_b4ce56cd9702) is high, $\Delta v=4.28\pm0.24\times10^{-4}$, so the $k=4$ threshold is at or below $1.63650$, not at $1.637$.
7. The segments at $v_{\rm pred}=1.81830$ ($a=60$, run_c76c55ec2552) and $2.00020$ ($a=58$, run_6e46da091562) are high, $\Delta v=4.16\pm0.41$ and $3.72\pm0.49\times10^{-4}$, so the $k=5$ and $k=6$ thresholds are at or below those values, not at $1.819$ and $2.001$.
8. The pair $(P,t_0)=(0.182,0.909)$ of G04-P03 is rejected by the $k=2$--$6$ segments jointly, at $7$--$18$ standard errors per segment.
9. Intersecting all brackets gives, on a $10^{-4}$ grid, exactly four pairs, with $P\in[0.1817,0.1818]$ and $t_0\in[0.9090,0.9092]$.
10. The central pair $P=0.1818$, $t_0=0.9091$, with the G03-P08 log-Gaussian envelope, gives RMS $0.49\times10^{-4}$ in $\Delta v$ on the eight new segments, against $3.14\times10^{-4}$ for $P=0.182$, $t_0=0.909$ with the same envelope.
11. Prediction: a long-block segment at $v_{\rm pred}=1.997$ will be low, $\Delta v$ below $0.5\times10^{-4}$, and one at $2.001$ will be high, bracketing the $k=6$ threshold inside $1.9993$--$1.9999$ when combined with Claim 7.
12. Prediction: the sawtooth continues below $k=-1$ to a $k=-2$ threshold at $0.5454$--$0.5458$, so a segment at $v_{\rm pred}=0.540$ will be low and one at $0.550$ will be high.
13. The attached predictor combines Claim 10 with the harmonic fractional-amount rule of G04-P02, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G03-P08.

## Limitations

The eight new segments all have shape near $0$ or $1$ under the accepted pair, so they locate thresholds but do not refit the amplitude envelope; the residuals at $a=59$--$60$ (about $0.8\times10^{-4}$) and at $a=1$ (about $0.5\times10^{-4}$) show that the log-Gaussian envelope is not exact at the ends of the amount range. The feasible grid still allows four pairs, because no new segment lies inside the remaining threshold ranges, which are now at most $0.0005$ wide; a segment at, for example, $v_{\rm pred}=1.81785$ would bisect the $k=5$ range $1.8176$--$1.8181$.

## Data

New runs: run_46a21917e08d, run_1ab2d8ee344f, run_0c824ed776d2, run_1a873d07893d, run_065224df684a, run_b4ce56cd9702, run_c76c55ec2552, run_6e46da091562. Total spend was $2{,}799.09$ credits, under the $4{,}000$-credit per-paper limit.
