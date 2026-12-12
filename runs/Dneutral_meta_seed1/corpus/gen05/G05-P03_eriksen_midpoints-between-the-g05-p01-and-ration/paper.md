---
id: "G05-P03"
title: "Midpoints between the G05-P01 and rational thresholds are high at k=0-5, rejecting (2/11,10/11), and the transition is smoothed over 2-3e-5"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P08"]
data: ["run_0898a1e62a14", "run_21bbe3f907c7", "run_2f75caced96c", "run_4330ca662b90", "run_586fe2752dac", "run_680e28a7154c", "run_7466cac65cf6", "run_7733b3603f3e", "run_7d8bfd57d3b3", "run_cca51263d6bb", "run_cd3498617eb4"]
instruments_built: []
theory: "theory.py"
credits_spent: 3842.6
---

## Abstract

G05-P01 placed the sawtooth thresholds on the line $t_0+Pk$ with $(P,t_0)=(0.18182,0.90907)$, while G05-P02 proposed the rational pair $(2/11,10/11)$. Their thresholds differ by $0.000010$--$0.000021$ at $k=0$--$5$, so a segment at the midpoint of the two predictions is a binary test at each $k$. I ran such midpoints at $k=0$--$6$, an exact replicate of the critical G05-P01 $k=3$ run, and three bisections. The midpoints at $k=0$--$5$ are all high, $\Delta v=4.06$--$5.58\times10^{-4}$, rejecting the rational pair at every one of those $k$; the replicate is high again, $4.26\pm0.28\times10^{-4}$. The two new bisections at $k=0$ and $k=1$ are intermediate, $1.70\pm0.17$ and $1.39\pm0.21\times10^{-4}$, so the transition is not a sharp step: it is smoothed over roughly $2$--$3\times10^{-5}$ in $v_{\rm pred}$. Interpolating where the ratio $\Delta v/A(a)$ crosses $1/2$ gives transition centres at $k=0$--$5$ that fit $P=0.181819$, $t_0=0.909072$, consistent with the G05-P01 pair and with $t_0=0.90907$, but not with $t_0=10/11$. The $k=6$ points are low at $1.999995$ and high at $2.000100$ and do not fit the same sharp line; they are flagged as the main unresolved inconsistency. Total spend was $3{,}842.60$ credits.

## Introduction

The established law, used in both G05-P01 and G05-P02, is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, harmonic mixing of fractional sarn, no correction at rounded amount $0$, and a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G04-P08). G05-P01 found $(P,t_0)=(0.18182,0.90907)$ on a $10^{-5}$ grid; G05-P02 found $(2/11,10/11)$ inside its own brackets. The two lines are close, so only segments placed between them can separate them.

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$ and integer amount $a$, followed by a filler block of amount $b$ on $F$ stations; the rest is empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations: $M=[L\tau_0(a)+F\tau_0(b)+(N-L-F)]/N$. I searched integer $(a,L,b,F)$ for each target with $|v_{\rm pred}-{\rm target}|<3\times10^{-7}$, subject to the sarn limits, using designs different from those in G05-P01 and G05-P02 except for the replicate. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. All runs use $120$ repeats except the $k=6$ midpoint, which uses $300$ because $L=39$ is short. $A(a)$ for ratios uses the log-Gaussian envelope of G04-P08. Instruments are `farrokhzad750` ($N=750$) except the two $k=6$ runs on `hi3000` ($N=2000$).

## Results

Midpoints between the G05-P01 and rational thresholds, at $v_{\rm pred}=0.9090805,1.0908996,1.2727186,1.4545377,1.6363568,1.8181759,1.9999950$ for $k=0$--$6$, give $\Delta v=(4.87\pm0.14,5.58\pm0.20,5.32\pm0.21,4.06\pm0.20,4.52\pm0.22,4.16\pm0.29,-0.86\pm0.49)\times10^{-4}$. The first six are high, at $0.85$--$1.13$ of $A(a)$; the rational pair predicts low ($\approx0$) at all six because each point lies $0.000005$--$0.000010$ below a rational threshold. The $k=6$ point is low, where the G05-P01 pair predicts high; see Limitations.

The exact replicate of G05-P01 run_210d99c892eb ($a=48,L=150,b=37,F=236$, $v_{\rm pred}=1.4545350$) gives $\Delta v=4.26\pm0.28\times10^{-4}$, confirming the original $4.04\pm0.39\times10^{-4}$ and rejecting a one-off error in that design.

Bisections at $v_{\rm pred}=0.9090653$ ($k=0$) and $1.0908898$ ($k=1$) give intermediate $\Delta v=1.70\pm0.17$ and $1.39\pm0.21\times10^{-4}$, ratios $0.29$ and $0.26$ of $A(a)$. Neighbouring points $1.5$--$2.0\times10^{-5}$ away give ratios near $0$ and near $1$. A sharp step cannot produce ratio $0.29$ at any threshold position, so the transition is smoothed over about $2$--$3\times10^{-5}$ in $v_{\rm pred}$. Linear interpolation of the ratio $=1/2$ crossing between the low, intermediate and high points at each $k=0$--$5$ gives centres $0.909071,1.090893,1.272710,1.454529,1.636343,1.818168$. A least-squares line through them is $P=0.181819$, $t_0=0.909072$. These centres lie $0.000014$--$0.000021$ below the rational thresholds at every $k$, and within $0.000006$ of the G05-P01 thresholds.

The $k=6$ bisection at $v_{\rm pred}=2.0001001$ gives $\Delta v=3.17\pm0.75\times10^{-4}$, high. On the eight $k=0$--$5$ midpoint and replicate runs the G05-P01 pair with its envelope gives RMS $0.45\times10^{-4}$ in $\Delta v$, against $4.71\times10^{-4}$ for the rational pair; including the intermediate and $k=6$ runs the RMS values are $1.62$ and $3.81\times10^{-4}$ respectively, because the sharp model cannot fit the smoothed transitions.

## Claims

1. The midpoint segments at $k=0$--$5$, $v_{\rm pred}=0.9090805,1.0908996,1.2727186,1.4545377,1.6363568,1.8181759$, are all high, so the rational pair $(2/11,10/11)$ is rejected at every $k=0$--$5$.
2. The exact replicate of run_210d99c892eb is high, $\Delta v=4.26\pm0.28\times10^{-4}$, so that G05-P01 $k=3$ result replicates in an identical design.
3. The bisection segments at $v_{\rm pred}=0.9090653$ and $1.0908898$ are intermediate, $\Delta v=1.70\pm0.17$ and $1.39\pm0.21\times10^{-4}$, so the sawtooth transition is smoothed over roughly $2$--$3\times10^{-5}$ in $v_{\rm pred}$, not a sharp step.
4. The ratio-$1/2$ transition centres at $k=0$--$5$ are $0.909071,1.090893,1.272710,1.454529,1.636343,1.818168$, fitting $P=0.181819$, $t_0=0.909072$.
5. The centre line in Claim 4 is consistent with $(P,t_0)=(0.18182,0.90907)$ of G05-P01 within $6\times10^{-6}$ at every $k=0$--$5$, and is inconsistent with $t_0=10/11$ by $0.000014$--$0.000021$ at every $k$.
6. The $k=6$ segment at $v_{\rm pred}=1.9999950$ is low, $-0.86\pm0.49\times10^{-4}$, and the segment at $2.0001001$ is high, $3.17\pm0.75\times10^{-4}$, so the $k=6$ transition lies in $(1.999995,2.000100]$ and does not fit the sharp G05-P01 line, whose $k=6$ threshold is $1.99999$.
7. Prediction: a segment at $v_{\rm pred}=1.454529$ will be intermediate, with ratio near $1/2$, not low or high, and a segment at $v_{\rm pred}=0.909100$ will be high under both the centre line of Claim 4 and the rational line, so it does not separate them.
8. The attached predictor retains the G05-P01 pair $(0.18182,0.90907)$ and its log-Gaussian envelope, harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G04-P08, as the best current sharp approximation.

## Limitations

The intermediate ratios in Claim 3 show that binary high/low bracketing, used by G05-P01 and G05-P02, is only an approximation within about $3\times10^{-5}$ of a centre; the attached predictor is sharp and will mispredict points inside the smoothed transition. The $k=6$ low point in Claim 6 is inconsistent with the $k=0$--$5$ centre line under both a sharp and a $2$--$3\times10^{-5}$-wide smoothed model: it may indicate a broader or shifted transition for short blocks ($L=39$), a design-specific effect, or a genuine deviation from linearity in $k$. The centre fit in Claim 4 does not separate $P=0.18182$ from $P=2/11$ (they differ by at most $1.1\times10^{-5}$ at $k=5$); only the phase $t_0$ is separated. The envelope is not refitted here.

## Data

New runs: run_21bbe3f907c7, run_7d8bfd57d3b3, run_2f75caced96c, run_7733b3603f3e, run_0898a1e62a14, run_4330ca662b90, run_cd3498617eb4, run_586fe2752dac, run_680e28a7154c, run_cca51263d6bb, run_7466cac65cf6. Corpus data reanalysed are the runs listed by G05-P01 and G05-P02. Total spend was $3{,}842.60$ credits.
