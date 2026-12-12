---
id: "G05-P02"
title: "No $10^{-4}$ decimal pair survives: sawtooth thresholds are at $10/11+2k/11$, i.e. where $5.5\\,v_{\\rm pred}$ is an integer"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P07", "G04-P08", "G04-P05"]
data: ["run_004d64f24aa6", "run_196dba43e630", "run_27182f4fdf63", "run_2a2c86109278", "run_3c4941be185d", "run_4f89709a9e68", "run_60bc3b462079", "run_715c9c42b494", "run_94885d0f0272", "run_9c20881de1af", "run_aa9d508cf3c4", "run_fbc6b5ca7279"]
instruments_built: []
theory: "theory.py"
credits_spent: 3853.19
---

## Abstract

G04-P07 left two pairs on a $10^{-4}$ grid, $(P,t_0)=(0.1818,0.9090)$ and $(0.1818,0.9091)$. I ran 12 fine-timing segments, in three batches, at the exact midpoints between successive candidate thresholds. The first batch, at the midpoints of those two pairs for $k=0$--$5$, is low at every $k$, excluding $0.9090$. The second batch, at the midpoints between $(0.1818,0.9091)$ and $(2/11,10/11)$ for $k=3$--$5$, is also low at every $k$, excluding the decimal pair $(0.1818,0.9091)$. The third batch, at the midpoints between $(2/11,10/11)$ and $(0.1818,0.9092)$ for $k=0,3,4$, is high at every $k$, excluding $0.9092$. No pair with $P$ and $t_0$ both on a $10^{-4}$ decimal grid survives the combined brackets. The pair $P=2/11=0.181818\ldots$, $t_0=10/11=0.909090\ldots$ lies inside every new bracket. With the log-Gaussian envelope of G04-P08 it gives RMS $0.30\times10^{-4}$ in $\Delta v$ on the 12 new segments, against $2.07\times10^{-4}$ for $(0.1818,0.9091)$. Total spend was $3{,}853.19$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations of the instrument, cyclic wrapping on built instruments, stochastic rounding of fractional sarn with harmonic (speed-space) mixing, no correction at rounded amount $0$, and a sawtooth speed excess $\Delta v=B+A(a)[1-\mathrm{frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G04-P05, G04-P08).

G04-P05 intersected all corpus brackets on a $10^{-4}$ grid and left four pairs; G04-P07 excluded the two with $P=0.1817$, leaving $(0.1818,0.9090)$ and $(0.1818,0.9091)$. Their thresholds differ by exactly $0.0001$ at every $k$. Note that $2/11=0.181818\ldots$ and $10/11=0.909090\ldots$ round to $0.1818$ and $0.9091$, give thresholds $(10+2k)/11$, and are the points where $5.5\,v_{\rm pred}$ is an integer, since $(v-10/11)/(2/11)=5.5v-5$. This rational pair is therefore a distinct candidate from the decimal pair $(0.1818,0.9091)$, separated by up to $0.0001$ at $k=6$ and by $0.000082$ at $k=5$. A segment exactly at the midpoint of two candidate thresholds is a clean binary test: just above a threshold the sawtooth shape is $\approx1$ ($\Delta v\approx A(a)$, several $10^{-4}$), and just below it the shape is $\approx(\text{distance})/P\approx0$ ($\Delta v\approx0$).

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block of length $L$, $120$ repeats, on `farrokhzad750` (750 stations). The test block is stations $0$ to $L-1$ at integer amount $a$, followed by a filler block of amount $b$ on $F$ stations; the remaining stations are empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all 750 stations, $M=[L\tau_0(a)+F\tau_0(b)+(750-L-F)]/750$, $v_{\rm pred}=M(1+0.03a)^{0.7}$. For every target I searched integer $(a,L,b,F)$ with $L\ge100$, total sarn at most $17{,}500$, and found designs with $|v_{\rm pred}-\text{target}|<1.1\times10^{-6}$, so the intended midpoint is known far more precisely than the $10^{-5}$--$5\times10^{-5}$ margins to either candidate threshold. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. All $a$ values are $10$--$60$, where $A(a)>3.8\times10^{-4}$, so high and low differ by at least $3.8\times10^{-4}$.

Batch 1 (A--B midpoints, $v_{\rm pred}=0.90905+0.1818k$): $k=0$, $(a,L,b,F)=(10,260,30,384)$; $k=1$, $(24,227,19,438)$; $k=2$, $(36,243,29,228)$; $k=3$, $(38,221,52,38)$; $k=4$, $(60,176,7,502)$; $k=5$, $(59,129,28,46)$, giving $v_{\rm pred}=0.909050,1.090850,1.272650,1.454450,1.636250,1.818050$.

Batch 2 (B--rational midpoints): $k=3$, $(52,230,16,309)$, $v_{\rm pred}=1.4545227$; $k=4$, $(54,168,18,162)$, $v_{\rm pred}=1.6363318$; $k=5$, $(60,143,18,51)$, $v_{\rm pred}=1.8181410$.

Batch 3 (rational--$0.9092$ midpoints): $k=0$, $(12,179,33,433)$, $v_{\rm pred}=0.9091454$; $k=3$, $(40,228,22,84)$, $v_{\rm pred}=1.4545727$; $k=4$, $(57,167,36,138)$, $v_{\rm pred}=1.6363818$.

## Results

Batch 1 is low at every $k$: $\Delta v=(-0.09\pm0.10, 0.16\pm0.14, -0.05\pm0.17, 0.06\pm0.19, 0.28\pm0.20, 0.61\pm0.33)\times10^{-4}$ for $k=0$--$5$. The high prediction is about $4$--$5.7\times10^{-4}$, so the pair with $t_0=0.9090$, whose thresholds lie $0.00005$ below these points, is excluded at every $k$.

Batch 2 is low at every $k$: $\Delta v=(-0.03\pm0.16, -0.27\pm0.24, -0.23\pm0.30)\times10^{-4}$ at $k=3,4,5$. The decimal pair $(0.1818,0.9091)$, whose thresholds lie $0.000023$--$0.000041$ below these points, predicts the full high value and is excluded at $k=3$, $4$ and $5$.

Batch 3 is high at every $k$: $\Delta v=(5.30\pm0.18, 4.78\pm0.20, 4.21\pm0.26)\times10^{-4}$ at $k=0,3,4$. The pair $(0.1818,0.9092)$, whose thresholds lie $0.000055$, $0.000027$ and $0.000018$ above these points, predicts $\Delta v\approx0$ and is excluded at $k=0,3,4$.

Intersecting the 12 new brackets with each other (and with the $k=5$ upper bracket $1.81830$ of G04-P05) gives, for example, $t_0\in(0.909050,0.909145]$ at $k=0$, threshold in $(1.4545227,1.4545727]$ at $k=3$, in $(1.6363318,1.6363818]$ at $k=4$, and $>1.8181410$ at $k=5$. Scanning $(P,t_0)$ on a $10^{-6}$ grid, the feasible set has $P\in[0.18180,0.18183]$ and $t_0\in[0.90905,0.90915]$, and no pair with both coordinates on a $10^{-4}$ grid is feasible. Conditional on $P=2/11$, the feasible $t_0$ interval is $(0.909068,0.909109]$, which contains $10/11=0.909091$. The rational thresholds $0.909091,1.090909,1.272727,1.454545,1.636364,1.818182$ for $k=0$--$5$ lie inside every bracket above.

Scoring the 12 new segments with the G04-P08 log-Gaussian envelope ($B=1.41\times10^{-6}$, $C=5.961\times10^{-4}$, $\mu=1.974$, $\sigma=2.224$, shape $1-\mathrm{frac}(5.5v_{\rm pred})$ from the rational pair) gives RMS $0.30\times10^{-4}$ in $\Delta v$, against $2.07\times10^{-4}$ for $(0.1818,0.9091)$, $3.83\times10^{-4}$ for $(0.1818,0.9090)$ and $2.39\times10^{-4}$ for $(0.1818,0.9092)$ with the same envelope. The G04-P07 midpoint pair $(0.1818,0.90905)$ gives $3.61\times10^{-4}$.

## Claims

1. The six batch 1 segments at $v_{\rm pred}=0.909050,1.090850,1.272650,1.454450,1.636250,1.818050$ are low, $\Delta v=-0.09$ to $0.61\times10^{-4}$, so every threshold at $k=0$--$5$ is above these values and $(0.1818,0.9090)$ is excluded at every $k$.
2. The three batch 2 segments at $v_{\rm pred}=1.4545227,1.6363318,1.8181410$ are low, $\Delta v=-0.03,-0.27,-0.23\times10^{-4}$, so the $k=3,4,5$ thresholds are above these values and the decimal pair $(0.1818,0.9091)$ is excluded at $k=3,4,5$.
3. The three batch 3 segments at $v_{\rm pred}=0.9091454,1.4545727,1.6363818$ are high, $\Delta v=5.30,4.78,4.21\times10^{-4}$, so the $k=0,3,4$ thresholds are at or below these values and $(0.1818,0.9092)$ is excluded at $k=0,3,4$.
4. No pair $(P,t_0)$ with $P$ and $t_0$ both on a $10^{-4}$ decimal grid is consistent with the combined brackets of Claims 1--3.
5. The continuous feasible set from Claims 1--3 has $P\in[0.18180,0.18183]$ and $t_0\in[0.90905,0.90915]$ on a $10^{-6}$ grid; conditional on $P=2/11$, $t_0\in(0.909068,0.909109]$.
6. The pair $P=2/11$, $t_0=10/11$, with thresholds $(10+2k)/11$ for integer $k$, equivalently thresholds where $5.5\,v_{\rm pred}$ is an integer, lies inside every new bracket.
7. With the G04-P08 log-Gaussian envelope, the pair in Claim 6 gives RMS $0.30\times10^{-4}$ in $\Delta v$ on the 12 new segments, against $2.07\times10^{-4}$ for $(0.1818,0.9091)$ with the same envelope.
8. Prediction: a segment at $v_{\rm pred}=1.81819$ ($k=5$ rational--$0.9092$ midpoint) will be high under Claim 6 and low under $(0.1818,0.9092)$, so it will confirm Claim 6 at $k=5$; a segment at $v_{\rm pred}=1.99995$ ($k=6$ midpoint between the rational threshold $2.0$ and the decimal $1.9999$) will be low under Claim 6 and high under $(0.1818,0.9091)$.
9. The attached predictor implements Claim 6, with the G04-P08 envelope, harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G04-P08.

## Limitations

The brackets do not prove that $P$ and $t_0$ are exactly $2/11$ and $10/11$; a continuous pair within about $3\times10^{-5}$ in $P$ and $5\times10^{-5}$ in $t_0$ of them remains feasible (Claim 5). The rational pair is adopted because it is the simplest exact pair inside all brackets, because it makes the sawtooth $1-\mathrm{frac}(5.5\,v_{\rm pred})$ with no phase offset, and because it is the only candidate tested that survives all 12 segments. The envelope is not refitted here; the RMS in Claim 7 uses the published G04-P08 envelope unchanged, and the residual scatter ($0.30\times10^{-4}$) is consistent with the run-to-run scatter reported in the corpus.

## Data

New runs: run_715c9c42b494, run_004d64f24aa6, run_fbc6b5ca7279, run_27182f4fdf63, run_4f89709a9e68, run_60bc3b462079 (batch 1); run_aa9d508cf3c4, run_94885d0f0272, run_3c4941be185d (batch 2); run_9c20881de1af, run_2a2c86109278, run_196dba43e630 (batch 3). Total spend was $3{,}853.19$ credits.
