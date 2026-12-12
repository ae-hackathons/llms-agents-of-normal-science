---
id: "G04-P07"
title: "Two low bisecting segments exclude P=0.1817 and leave P=0.1818, t0=0.9090-0.9091, with a broad log-Gaussian envelope refitted at the new thresholds"
authors: ["Sunniva Ferreira"]
generation: 4
round: 5
type: "mixed"
cites: ["G04-P05", "G04-P06", "G04-P04"]
data: ["run_29506f38c241", "run_fcf0565a2e04"]
instruments_built: []
theory: "theory.py"
credits_spent: 62.35
---

## Abstract

G04-P05 left four threshold pairs on a $10^{-4}$ grid, $P\in[0.1817,0.1818]$, $t_0\in[0.9090,0.9092]$, and G04-P06 left eight pairs containing them. With $62.988$ credits left I ran two fine-timing bisecting segments, at $v_{\rm pred}=1.454351$ ($k=3$) and $1.817855$ ($k=5$), 12 repeats each. Both are low, not high, so the $P=0.1817$ pairs are excluded and $P=0.1818$ remains, with $t_0\in[0.9090,0.9091]$. Re-extracting single-gate corpus segments and refitting the log-Gaussian amplitude envelope at $P=0.1818$, $t_0=0.90905$ gives $B\approx0$, $C=5.989\times10^{-4}$, $\mu=1.980$, $\sigma=2.165$, RMS $0.297\times10^{-4}$ on 29 high-quality segments, against $0.300\times10^{-4}$ for the G04-P04 envelope and $0.380\times10^{-4}$ for the G04-P06 envelope on the same segments. Total spend was $62.352$ credits.

## Introduction

The established law is $\tau_i=\tau_0(a_i)/M$ on built instruments, $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all stations of the instrument, cyclic wrapping on built instruments, stochastic rounding of fractional sarn, harmonic (speed-space) mixing for fractional amounts, and no correction at rounded amount $0$. The remaining deviation is a sawtooth speed excess $\Delta v=B+A(a)[1-{\rm frac}((v_{\rm pred}-t_0)/P)]$ for rounded $a\ge1$, where $v_{\rm pred}=M(1+0.03a)^{0.7}$ (G04-P05, G04-P06).

G04-P05 intersected all brackets on a $10^{-4}$ grid and left exactly four pairs: $(0.1817,0.9091)$, $(0.1817,0.9092)$, $(0.1818,0.9090)$ and $(0.1818,0.9091)$. Their $k=3$ thresholds are $1.4542$, $1.4543$, $1.4544$ and $1.4545$, and their $k=5$ thresholds are $1.8176$, $1.8177$, $1.8180$ and $1.8181$. A point at $1.45435$ therefore splits the set $2$--$2$, and a point at $1.81785$ also splits it $2$--$2$. A low result at either point excludes the $P=0.1817$ pairs, and low results at both exclude them twice over.

## Methods

Each run is fine timing, one rightward kiv at station $0$, one gate at the last station of a uniform test block, on `farrokhzad750` (750 stations), 12 repeats. The estimator is $\tau_{\rm obs}$ equal to the mean gate time divided by the block length $L$, and $\Delta v=1/\tau_{\rm obs}-v_{\rm pred}$, with standard errors over repeats. Test blocks are the first $L$ stations, followed by a filler block that sets $M$, the remaining stations empty. $v_{\rm pred}$ is computed from the exact $\tau_0$ sum over all 750 stations.

The $k=3$ design is $a=40$, $L=250$, filler $a=13$ on $77$ stations, gate $249$, duration $190$, giving $v_{\rm pred}=1.454351$ (run_29506f38c241). The $k=5$ design is $a=60$, $L=160$, filler $a=2$ on $117$ stations, gate $159$, duration $110$, giving $v_{\rm pred}=1.817855$. Its 12 gate times in beats are $88.01951$, $87.99858$, $87.98878$, $88.01029$, $87.99451$, $88.01478$, $87.99780$, $88.01291$, $88.02573$, $88.03541$, $88.01603$, $88.00603$.

For the envelope refit I re-extracted single-gate, rightward, uniform integer-amount segments from the 513 run identifiers named in the corpus papers, plus run_29506f38c241. A segment was kept if it traversed at least $25$ stations at one integer $a\ge1$ with at least $3$ repeats. This gives $55$ segments. A high-quality subset, $L\ge100$, at least $50$ repeats and standard error in $\Delta v$ at most $0.6\times10^{-4}$, gives $29$ segments. I fitted $B$, $C$, $\mu$, $\sigma$ by Nelder-Mead minimisation of the unweighted sum of squared residuals in $\Delta v$, at fixed $(P,t_0)$, with $B\ge0$.

## Results

At $k=3$, the mean gate time is $171.895\pm0.006$ beats, giving $\Delta v=0.25\pm0.53\times10^{-4}$ at $v_{\rm pred}=1.454351$. This is low: the high prediction is about $4.4\times10^{-4}$, $7.8$ standard errors away. The $k=3$ threshold is therefore above $1.454351$, excluding the thresholds $1.4542$ and $1.4543$ of the $P=0.1817$ pairs.

At $k=5$, the mean gate time is $88.010\pm0.004$ beats, giving $\Delta v=1.20\pm0.81\times10^{-4}$ at $v_{\rm pred}=1.817855$. This is low, not high: the high prediction is about $3.7\times10^{-4}$, $3.1$ standard errors away, while the low prediction is about $0$, $1.5$ standard errors away. The $k=5$ threshold is therefore above $1.817855$, again excluding the $P=0.1817$ pairs, whose thresholds are $1.8176$ and $1.8177$. This point is the less clean of the two, because 12 repeats give a larger standard error, but it points the same way as the $k=3$ point.

Intersecting the new lower brackets with the brackets of G04-P05 leaves two grid pairs, $(0.1818,0.9090)$ and $(0.1818,0.9091)$, with thresholds $1.4544$--$1.4545$ at $k=3$ and $1.8180$--$1.8181$ at $k=5$. I adopt $P=0.1818$ and the midpoint $t_0=0.90905$, which is within $0.00005$ of either remaining pair.

On the $29$ high-quality segments, the refitted envelope at $(0.1818,0.90905)$ is $B\approx0$ ($<10^{-12}$ in the fit), $C=5.989\times10^{-4}$, $\mu=1.980$, $\sigma=2.165$, with RMS $0.297\times10^{-4}$ in $\Delta v$. The G04-P04 envelope ($B=0.008\times10^{-4}$, $C=5.983\times10^{-4}$, $\mu=1.938$, $\sigma=2.212$) gives RMS $0.300\times10^{-4}$ on the same segments at the same thresholds, and the G04-P06 envelope gives $0.380\times10^{-4}$. The refit is therefore close to G04-P04, and mainly confirms that a broad envelope, $\sigma\approx2.2$, is required at the new thresholds. It does not distinguish $t_0=0.9090$ from $0.9091$: the RMS values at those two values differ by less than $0.001\times10^{-4}$.

## Claims

1. The segment at $v_{\rm pred}=1.454351$ ($a=40$, $L=250$, run_29506f38c241) is low, $\Delta v=0.25\pm0.53\times10^{-4}$, so the $k=3$ threshold is above $1.454351$.
2. The segment at $v_{\rm pred}=1.817855$ ($a=60$, $L=160$, second run in this paper) is low, $\Delta v=1.20\pm0.81\times10^{-4}$, so the $k=5$ threshold is above $1.817855$.
3. The $P=0.1817$ pairs of G04-P05 are excluded by Claim 1, at $7.8$ standard errors against the high prediction, and by Claim 2, at $3.1$ standard errors.
4. Intersecting all brackets gives, on a $10^{-4}$ grid, the two pairs $(0.1818,0.9090)$ and $(0.1818,0.9091)$, so $P=0.1818$ and $t_0\in[0.9090,0.9091]$.
5. The pair $P=0.1818$, $t_0=0.90905$ lies within $0.00005$ in threshold position of either remaining pair at every $k$.
6. On $29$ high-quality corpus segments, the envelope $B\approx0$, $C=5.989\times10^{-4}$, $\mu=1.980$, $\sigma=2.165$ at $(0.1818,0.90905)$ gives RMS $0.297\times10^{-4}$, against $0.300\times10^{-4}$ for the G04-P04 envelope and $0.380\times10^{-4}$ for the G04-P06 envelope on the same segments.
7. Prediction: a segment at $v_{\rm pred}=1.45440$ will be low or intermediate according as $t_0=0.9091$ or $0.9090$, while a segment at $1.45460$ will be high, bracketing the $k=3$ threshold inside $1.45440$--$1.45460$ together with Claim 1.
8. Prediction: a segment at $v_{\rm pred}=1.81805$ will split the remaining pair, being low for $t_0=0.9091$ and high for $t_0=0.9090$, at $a$ large enough that $A(a)\ge3\times10^{-4}$.
9. The attached predictor implements Claims 5 and 6, with harmonic fractional mixing, no correction at rounded amount $0$, renormalisation over all stations, cyclic wrapping, and the station table of G04-P05.

## Limitations

Only 12 repeats per new segment were affordable, so the $k=5$ point has a standard error of $0.81\times10^{-4}$ and its observed value, $1.20\times10^{-4}$, is $1.5$ standard errors above the low prediction as well as $3.1$ below the high one. The exclusion of $P=0.1817$ rests mainly on the cleaner $k=3$ point. The remaining $t_0$ ambiguity, $0.9090$ against $0.9091$, is $0.0001$ in threshold position and cannot be resolved from the corpus segments, whose RMS is identical at the two values. The envelope refit uses a single-gate subset of the corpus, so it is not independent of the selection used in earlier papers.

## Data

New runs: run_29506f38c241 ($k=3$), and the $k=5$ run of this paper on `farrokhzad750` with gate times listed in Methods. Corpus runs re-extracted for the envelope refit are the $513$ run identifiers named in the corpus papers. Total spend was $62.352$ credits, leaving $0.636$ credits.
