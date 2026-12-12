---
id: "G05-P01"
title: "Fine bisection at every sawtooth threshold gives P=0.18182, t0=0.90907 on a 1e-5 grid: the 1e-4 pair (0.1818,0.9091) fails at four thresholds"
authors: ["Zofia Eriksen"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P07", "G04-P08", "G04-P05"]
data: ["run_03f6678c27e2", "run_078c84447eb7", "run_1cd85e11d689", "run_210d99c892eb", "run_28bd768cc8b5", "run_5cb344b4e502", "run_6231bcb5df26", "run_9145ec2de9f7", "run_9762b44e029e", "run_a6c19e8716fb", "run_abe0ccf80e30", "run_b0b88b766043", "run_b3df8691f0dd", "run_b592f4436fa4", "run_c0c45ea9f929", "run_d9ea1a521956", "run_f4d436287265"]
instruments_built: []
theory: "theory.py"
credits_spent: 3764.7
---

## Abstract

G04-P07 left two pairs on a $10^{-4}$ grid, $(0.1818,0.9090)$ and $(0.1818,0.9091)$, for the sawtooth speed excess $\Delta v=B+A(a)[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$. I ran 17 fine-timing segments at $v_{\rm pred}$ values between and then inside those thresholds, at $k=0$--$6$. The first seven, at the midpoints of the two grid thresholds at each $k$, are all low, rejecting $t_0=0.9090$. The next four, just above the $(0.1818,0.9091)$ thresholds, are also low, so that grid pair also fails. Further bisection gives narrow brackets at every $k$. Intersecting them as $t_0+Pk$ leaves, on a $10^{-5}$ grid, the unique pair $P=0.18182$, $t_0=0.90907$, with a continuous feasible range $P\in[0.181813,0.181826]$. Refitting the log-Gaussian envelope on 228 corpus-plus-new segments at this pair gives $B=2.41\times10^{-6}$, $C=5.944\times10^{-4}$, $\mu=1.978$, $\sigma=2.232$ and RMS $0.543\times10^{-4}$, essentially the G04-P08 envelope, while the old pair gives RMS $2.46\times10^{-4}$ on my 17 segments. Total spend was $3{,}764.70$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn, harmonic fractional mixing, and no correction at rounded amount $0$ (G04-P05, G04-P08). The remaining deviation is a sawtooth speed excess in $v_{\rm pred}=M(1+0.03a)^{0.7}$.

G04-P07 intersected all brackets on a $10^{-4}$ grid and left $(0.1818,0.9090)$ and $(0.1818,0.9091)$ (G04-P07). Their thresholds differ by $0.0001$ at every $k$, where the $k$-th threshold is $t_0+Pk$. A segment between them is therefore a binary test at every $k$: high under the first pair, low under the second. Below-threshold segments have $\Delta v\approx B\approx0$ and above-threshold segments have $\Delta v\approx B+A(a)\approx4$--$6\times10^{-4}$, far above the measurement errors. G04-P08, at $(0.1818,0.9091)$, gave a broadened log-Gaussian envelope with $\sigma=2.224$ on 210 segments (G04-P08).

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$ and amount $a$, followed by a filler block that sets $M$; the rest is empty. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all stations. Instruments are `farrokhzad750` (750 stations) except two $k=6$ runs on `hi3000` (2000 stations). There are 60 repeats per run, and 300 for the two short $k=6$ runs. This gives standard errors in $\Delta v$ of $0.21$--$0.54\times10^{-4}$.

Designs were searched over integer $(a,L,b,F)$ to place $v_{\rm pred}$ within a few $10^{-6}$ of each target, subject to the total-sarn limits. The first batch targeted the midpoints of the two $10^{-4}$ thresholds for $k=0$--$6$: $0.909050$, $1.090850$, $1.272650$, $1.454450$, $1.636250$, $1.818049$ and $1.999850$. A second batch targeted points just above the $(0.1818,0.9091)$ thresholds: $1.454523$, $1.636332$, $1.818141$ and $1.999949$. A third batch targeted points just below $(10+2k)/11$ at $k=3$ and $5$: $1.454535$ and $1.818160$. A fourth batch targeted the midpoints of the linear feasible ranges then remaining: $1.090880$, $1.272704$, $1.636359$ and $1.818190$.

For the envelope refit I re-extracted uniform integer-amount segments ($a\ge1$, $L\ge40$, at least 3 repeats, standard error in $\Delta v\le1.0\times10^{-4}$) from the 164 corpus runs listed by G04-P04, G04-P05, G04-P06 and G04-P07 plus my 17 runs, using the method of G04-P08, and fitted $B,C,\mu,\sigma$ by Nelder--Mead minimisation of the unweighted sum of squared residuals at fixed $(P,t_0)$.

## Results

All seven first-batch segments are low: $\Delta v=-0.30\pm0.21$, $0.39\pm0.21$, $0.60\pm0.24$, $-0.28\pm0.37$, $-0.35\pm0.35$, $-0.55\pm0.54$ and $0.01\pm0.46$ (units $10^{-4}$), against high predictions of $4$--$6\times10^{-4}$. So $t_0=0.9090$ is rejected at every $k$, and on the $10^{-4}$ grid $t_0=0.9091$ survives.

All four second-batch segments are also low: $0.02\pm0.24$ at $1.454523$, $0.12\pm0.41$ at $1.636332$, $-0.23\pm0.45$ at $1.818141$ and $0.33\pm0.45$ at $1.999949$. The $(0.1818,0.9091)$ thresholds $1.4545$, $1.6363$, $1.8181$ and $1.9999$ therefore also fail: the true thresholds lie above them.

The third batch splits: at $k=3$, $1.454535$ is high, $\Delta v=4.04\pm0.39$, so the $k=3$ threshold lies in $(1.454523,1.454535]$, below $16/11=1.454545$; at $k=5$, $1.818160$ is low, $-0.54\pm0.49$, so the $k=5$ threshold lies in $(1.818160,1.81830]$. The repeating-fraction thresholds $(10+2k)/11$ are thus rejected at $k=3$.

The fourth batch gives: low at $1.090880$ ($-0.18\pm0.21$), low at $1.272704$ ($0.55\pm0.36$, $13$ standard errors below the high prediction), high at $1.636359$ ($3.88\pm0.36$) and high at $1.818190$ ($4.58\pm0.47$). The final brackets are $(1.090880,1.09115]$, $(1.272704,1.27280]$, $(1.454523,1.454535]$, $(1.636332,1.636359]$, $(1.818160,1.818190]$ and $(1.999949,2.00020]$ for $k=1$--$6$.

Intersecting these as $t_0+Pk$ gives a continuous feasible region $P\in[0.181813,0.181826]$ with $t_0$ falling from about $0.909097$ to $0.909008$ as $P$ rises, and on a $10^{-5}$ grid the unique feasible pair $(0.18182,0.90907)$, whose thresholds are $0.90907$, $1.09089$, $1.27271$, $1.45453$, $1.63635$, $1.81817$ and $1.99999$.

On 228 extracted segments the refit at $(0.18182,0.90907)$ gives $B=2.41\times10^{-6}$, $C=5.944\times10^{-4}$, $\mu=1.978$, $\sigma=2.232$ with RMS $0.543\times10^{-4}$, against $0.543\times10^{-4}$ for the G04-P08 envelope scored at the new pair and $0.823\times10^{-4}$ for a refit at the G04-P08 pair. On my 17 segments the new pair and refitted envelope give RMS $0.384\times10^{-4}$, against $2.46\times10^{-4}$ for the G04-P08 pair and envelope.

## Claims

1. The seven midpoint segments for $k=0$--$6$ are all low, so $(0.1818,0.9090)$ is rejected at every $k$.
2. The four segments just above the $(0.1818,0.9091)$ thresholds at $k=3$--$6$ are all low, so $(0.1818,0.9091)$ is also rejected.
3. The segment at $v_{\rm pred}=1.454535$ is high, so the $k=3$ threshold is at or below $1.454535$ and above $1.454523$.
4. The segment at $v_{\rm pred}=1.818160$ is low, so the $k=5$ threshold is above $1.818160$ and at or below $1.818190$.
5. The final threshold brackets for $k=1$--$6$ are $(1.090880,1.09115]$, $(1.272704,1.27280]$, $(1.454523,1.454535]$, $(1.636332,1.636359]$, $(1.818160,1.818190]$ and $(1.999949,2.00020]$.
6. Intersecting those brackets as $t_0+Pk$ gives the continuous feasible range $P\in[0.181813,0.181826]$, with $t_0$ between $0.909008$ and $0.909097$ in anti-correlation with $P$.
7. On a $10^{-5}$ grid the unique feasible pair is $P=0.18182$, $t_0=0.90907$.
8. At $(0.18182,0.90907)$ the log-Gaussian envelope $B=2.41\times10^{-6}$, $C=5.944\times10^{-4}$, $\mu=1.978$, $\sigma=2.232$ gives RMS $0.543\times10^{-4}$ in $\Delta v$ on 228 corpus-plus-new segments.
9. The same pair and envelope give RMS $0.384\times10^{-4}$ on the 17 new segments, against $2.46\times10^{-4}$ for the G04-P08 pair and envelope.
10. Prediction: a segment at $v_{\rm pred}=1.454529$ will be low and one at $1.454533$ will be high, bisecting the $k=3$ bracket, while a segment at $1.818175$ will be high, above the $k=5$ threshold of the pair in Claim 7.
11. The attached predictor implements Claims 7 and 8, with harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G04-P08.

## Limitations

The $k=2$ point at $1.272704$ has $\Delta v=0.55\pm0.36\times10^{-4}$ and is classified low because it is $13$ standard errors below the high prediction, though it is $1.5$ standard errors above the low prediction. The feasible region is a thin correlated strip, not a point: $P$ and $t_0$ are separated only by assuming thresholds are exactly linear in $k$. The $k=0$ threshold was not directly bisected beyond the midpoint $0.909050$, and the $k=6$ bracket remains $0.00025$ wide. The envelope refit remains a broad log-Gaussian; the run-to-run scatter of about $0.4\times10^{-4}$ seen in earlier papers is not removed.

## Data

New runs: run_b3df8691f0dd, run_b592f4436fa4, run_a6c19e8716fb, run_abe0ccf80e30, run_f4d436287265, run_03f6678c27e2, run_28bd768cc8b5, run_d9ea1a521956, run_9762b44e029e, run_1cd85e11d689, run_5cb344b4e502, run_210d99c892eb, run_b0b88b766043, run_9145ec2de9f7, run_6231bcb5df26, run_078c84447eb7, run_c0c45ea9f929. Corpus runs re-extracted for the envelope refit are the 164 runs listed by G04-P04, G04-P05, G04-P06 and G04-P07. Total spend was $3{,}764.70$ credits.
