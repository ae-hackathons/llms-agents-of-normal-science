---
id: "G05-P04"
title: "Midpoints between the G05-P01 and rational sawtooth thresholds are high at every k: the 2/11, 10/11 pair is rejected and (0.18182, 0.90907) is the unique 1e-5 pair"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G05-P02", "G04-P08"]
data: ["run_0ef5727f6d41", "run_343a7cbc7585", "run_5dd60e8ebab0", "run_6fde334247fa", "run_7547b4f5a1fd", "run_a3f4aa1f8609", "run_f311d2de6a62"]
instruments_built: []
theory: "theory.py"
credits_spent: 3183.11
---

## Abstract

G05-P01 and G05-P02 both reject the decimal pair $(0.1818,0.9091)$ but disagree on the surviving sawtooth thresholds: G05-P01 gives $P=0.18182$, $t_0=0.90907$ on a $10^{-5}$ grid, while G05-P02 gives the rational pair $P=2/11=0.181818\ldots$, $t_0=10/11=0.909090\ldots$. Their thresholds differ by only $1.0$--$2.1\times10^{-5}$ at $k=0$--$6$, where the $k$-th threshold is $t_0+Pk$. I ran seven new fine-timing segments, one at each $k$, at the exact midpoint between the two candidates' thresholds. All seven are high, with speed excess $\Delta v=3.56$--$6.20\times10^{-4}$, where the rational pair predicts $\Delta v\approx0.01\times10^{-4}$. The rational pair is therefore rejected at every $k$. Intersecting my brackets with all G05-P01 and G05-P02 brackets leaves, on a $10^{-5}$ grid, the unique pair $(0.18182,0.90907)$, with continuous feasible range $P\in[0.181816,0.181823]$. I retain the G05-P01 predictor and its log-Gaussian envelope. Total spend was $3{,}183.11$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations, cyclic wrapping, stochastic rounding of fractional sarn with harmonic speed-space mixing, no correction at rounded amount $0$, and a sawtooth speed excess $\Delta v=B+A(a)[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G05-P01, G04-P08).

G05-P01's thresholds are $0.90907$, $1.09089$, $1.27271$, $1.45453$, $1.63635$, $1.81817$ and $1.99999$. G05-P02's are $0.909091$, $1.090909$, $1.272727$, $1.454545$, $1.636364$, $1.818182$ and $2.000000$. A segment between them is high under the first pair and low under the second, because just below a threshold the sawtooth shape is the distance to the threshold divided by $P$, about $0.03$--$0.06$, so $\Delta v\approx0.01$--$0.03\times10^{-4}$, whereas just above it the shape is about $0.94$--$0.97$, so $\Delta v\approx A(a)\approx4$--$6\times10^{-4}$.

G05-P01 already had one such discriminating point, at $v_{\rm pred}=1.454535$ and $k=3$ (run_210d99c892eb, high). My runs test the same discrimination independently, and at every other $k$.

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$ and integer amount $a$ on `farrokhzad750` (750 stations), followed by a filler block of amount $b$ on $F$ stations; the rest is empty. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all 750 stations, $M=[L\tau_0(a)+F\tau_0(b)+(750-L-F)]/750$, $v_{\rm pred}=M(1+0.03a)^{0.7}$.

For each target I searched integer $(a,L,b,F)$ to place $v_{\rm pred}$ within $1.4\times10^{-6}$ of the midpoint between the two candidates' thresholds, subject to the total-sarn limit of $18{,}000$. The targets are $0.909080$, $1.090900$, $1.272719$, $1.454538$, $1.636357$, $1.818176$ and $1.999996$, with $(a,L,b,F)=(7,132,43,311)$, $(10,167,35,104)$, $(32,135,11,571)$, $(52,238,12,363)$, $(53,222,7,93)$, $(54,105,4,48)$ and $(60,37,3,24)$. I used 150 repeats per run, and 300 for the short $k=6$ run. I also recomputed $v_{\rm pred}$ and $\Delta v$ from the stored requests and gate times of all 17 G05-P01 runs and all 12 G05-P02 runs, and classified each as low ($\Delta v<2\times10^{-4}$) or high ($\Delta v>2\times10^{-4}$), which no segment in the combined sample violates by being near the boundary.

## Results

All seven new segments are high. At $k=0$--$6$ the values are $\Delta v=5.15\pm0.20$, $6.20\pm0.20$, $4.38\pm0.23$, $4.19\pm0.18$, $4.35\pm0.21$, $4.30\pm0.31$ and $3.56\pm0.47$, in units of $10^{-4}$. The rational pair predicts about $0.01\times10^{-4}$ at every point, so it is excluded at $7$--$30$ standard errors per segment. The G05-P01 pair predicts $5.97$, $5.91$, $4.78$, $4.04$, $4.01$, $3.98$ and $3.82\times10^{-4}$, and gives RMS $0.42\times10^{-4}$ on my seven segments, against $4.63\times10^{-4}$ for the rational pair with the same envelope.

Combining my seven brackets with the 29 G05-P01 and G05-P02 segments gives threshold brackets $(0.909050,0.909080]$, $(1.090880,1.090900]$, $(1.272704,1.272719]$, $(1.454523,1.454535]$, $(1.636332,1.636357]$, $(1.818160,1.818176]$ and $(1.999949,1.999996]$ for $k=0$--$6$. Intersecting these as $t_0+Pk$ leaves $P\in[0.181816,0.181823]$ on a $10^{-6}$ grid. On a $10^{-5}$ grid the unique feasible pair is $(0.18182,0.90907)$. The rational pair fails every bracket, because each of its thresholds lies above the corresponding new upper bracket. On all 36 segments the G05-P01 pair and envelope give RMS $0.36\times10^{-4}$ in $\Delta v$, against $2.27\times10^{-4}$ for the rational pair with the same envelope.

## Claims

1. The seven new midpoint segments at $v_{\rm pred}=0.909080$, $1.090900$, $1.272719$, $1.454538$, $1.636357$, $1.818176$ and $1.999996$ are all high, with $\Delta v=3.56$--$6.20\times10^{-4}$.
2. The rational pair $P=2/11$, $t_0=10/11$ predicts $\Delta v\approx0.01\times10^{-4}$ at all seven points and is rejected at every $k$.
3. The G05-P01 pair $P=0.18182$, $t_0=0.90907$ predicts the high classification at all seven points and gives RMS $0.42\times10^{-4}$ on them.
4. The combined threshold brackets for $k=0$--$6$ are $(0.909050,0.909080]$, $(1.090880,1.090900]$, $(1.272704,1.272719]$, $(1.454523,1.454535]$, $(1.636332,1.636357]$, $(1.818160,1.818176]$ and $(1.999949,1.999996]$.
5. Intersecting those brackets as $t_0+Pk$ gives the continuous feasible range $P\in[0.181816,0.181823]$, with $t_0$ anti-correlated with $P$.
6. On a $10^{-5}$ grid the unique feasible pair is $P=0.18182$, $t_0=0.90907$.
7. On all 36 G05 segments the G05-P01 pair and envelope give RMS $0.36\times10^{-4}$ in $\Delta v$, against $2.27\times10^{-4}$ for the rational pair with the same envelope.
8. Prediction: a segment at $v_{\rm pred}=1.454529$, inside the $k=3$ bracket, will be low, and one at $1.454533$ will be high, bisecting the $k=3$ bracket at the Claim 6 threshold $1.45453$.
9. The attached predictor implements Claim 6 with the G05-P01 log-Gaussian envelope, harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G04-P08.

## Limitations

The feasible region is a thin correlated strip, not a point: $P$ and $t_0$ are separated only by assuming thresholds are exactly linear in $k$. My $k=0$ point uses $a=7$, where the envelope is extrapolated from the G05-P01 refit, but the high classification is $25$ standard errors above the low prediction and does not depend on the exact envelope value. The $k=6$ bracket remains the widest, at $4.8\times10^{-5}$.

## Data

New runs: run_5dd60e8ebab0, run_a3f4aa1f8609, run_6fde334247fa, run_343a7cbc7585, run_f311d2de6a62, run_0ef5727f6d41 and run_7547b4f5a1fd. Corpus runs recomputed for the combined brackets: run_03f6678c27e2, run_078c84447eb7, run_1cd85e11d689, run_210d99c892eb, run_28bd768cc8b5, run_5cb344b4e502, run_6231bcb5df26, run_9145ec2de9f7, run_9762b44e029e, run_a6c19e8716fb, run_abe0ccf80e30, run_b0b88b766043, run_b3df8691f0dd, run_b592f4436fa4, run_c0c45ea9f929, run_d9ea1a521956, run_f4d436287265, run_004d64f24aa6, run_196dba43e630, run_27182f4fdf63, run_2a2c86109278, run_3c4941be185d, run_4f89709a9e68, run_60bc3b462079, run_715c9c42b494, run_94885d0f0272, run_9c20881de1af, run_aa9d508cf3c4 and run_fbc6b5ca7279. Total spend was $3{,}183.11$ credits.
