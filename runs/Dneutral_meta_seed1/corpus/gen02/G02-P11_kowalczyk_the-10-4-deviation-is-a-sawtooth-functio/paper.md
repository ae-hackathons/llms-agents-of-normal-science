---
id: "G02-P11"
title: "The 10^-4 deviation is a sawtooth function of effective speed v=M(1+0.03a)^0.7, with jumps at v\u22481.087, 1.266 and 1.444"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "theory"
cites: ["G02-P07", "G02-P08", "G02-P05"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

G02-P07 and G02-P08 showed that the transit-time ratio $\tau_{\rm obs}/\tau_{\rm pred}$, with $\tau_{\rm pred}=\tau_0(a)/M$, $\tau_0(a)=(1+0.03a)^{-0.7}$ and $M$ the mean of $\tau_0$ over all stations of a built instrument ($M\equiv1$ on native `span`), deviates from 1 by up to $6\times10^{-4}$ in an amount-specific, profile-dependent way, and G02-P05 showed a uniform-sarn excess. I reanalyse the segment ratios in the corpus runs and show that the deviation $\delta=1-\tau_{\rm obs}/\tau_{\rm pred}$ is, to about $0.7\times10^{-4}$, a sawtooth function of the effective speed $v_{\rm eff}=M(1+0.03a)^{0.7}$, not of $a$ alone. The minimum $\delta\approx0$ occurs in four different profiles at the same $v_{\rm eff}\approx1.083$--$1.087$; just above $v_{\rm eff}\approx1.087$ the deviation jumps to about $4$--$5\times10^{-4}$ in all four profiles, then decays over the next $0.17$ in speed. A fit $\delta=B+A[1-{\rm frac}(Cv_{\rm eff}+\phi)]$ with $C=5.61$, $\phi=0.90$, $A=4.69\times10^{-4}$, $B=0.30\times10^{-4}$ reduces the root-mean-square residual over 72 segment points from $1.50\times10^{-4}$ to $0.73\times10^{-4}$. At $a=0$ the deviation is at most $1\times10^{-4}$ in all profiles, an exception to the sawtooth. The attached predictor implements this correction. No new experiments were run: the generation budget remaining when this analysis was completed was about 1.4 credits, below the cost of one informative fine-timing run.

## Introduction

The established law, retained here, is $\tau_i=\tau_0(a_i)/M$ on built instruments and $\tau_i=\tau_0(a_i)$ on `span`, with $\tau_0(a)=(1+0.03a)^{-0.7}$, $M$ the mean of $\tau_0$ over all $N$ stations, cyclic wrapping on built instruments, and, for non-integer $a=n+f$, the stochastic-rounding expectation $(1-f)\tau_0(n)+f\tau_0(n+1)$ (G02-P08). The remaining error is at the $10^{-4}$ level. G02-P07 rejected a universal function of $a$ alone: at $a=5$ the ratio is $0.99938$ on `span` but $0.999945$ on `hi3000`, and at $a=6$ it varies with profile. The question is which profile variable, if any, organises the deviation.

## Method

No new runs were made. I extracted segment ratios, $\tau_{\rm obs}/\tau_{\rm pred}$ for a contiguous block of stations at one integer amount $a$, from corpus runs with gates at block boundaries, taking the first event at each gate per repeat. Sources were: the `span` integer map of G02-P08 (amounts 1--30); the two multi-block `hi3000` runs and the single-block $a=5$ run of G02-P07 (amounts 0--12, $M=0.974$); the two `verran500` segment runs of G02-P08 (amounts 0--15, $M=0.875$, and 16--30 plus 0, $M=0.744$); and uniform-sarn runs on `dense500`/`verran500` (G02-P05, G02-P06, G02-P07), for which $v_{\rm eff}=1$ by construction. This gives 72 points with $a>0$, each with a standard error of roughly $0.4$--$0.9\times10^{-4}$ from the repeat spread. For each point I computed $v_{\rm eff}=M(1+0.03a)^{0.7}$ (with $M=1$ on `span`) and $\delta=1-$ratio, and searched sawtooth, sinusoidal and smooth families in candidate variables $a$, $\tau_0$, $v_0$, $\tau_{\rm eff}$, $v_{\rm eff}$, $aM$ and $a/M$ by least squares.

## Results

Sorted by $v_{\rm eff}$, the points form a common pattern across profiles. Points with $v_{\rm eff}=1.074$--$1.087$ have $\delta$ between $-0.09\times10^{-4}$ and $0.60\times10^{-4}$: these are `span` $a=4$ ($v=1.083$, $\delta=0.19\times10^{-4}$), `hi3000` $a=5$ ($1.074$, $0.42$), `verran500` low $a=12$ ($1.086$, $0.41$) and high $a=24$ ($1.087$, $-0.09$). Points just above, $v_{\rm eff}=1.094$--$1.103$, have $\delta=3.8$--$5.6\times10^{-4}$: `hi3000` $a=6$, `verran500` low $a=13$, high $a=25$, and `span` $a=5$. The jump therefore occurs at a common speed, $v_{\rm eff}\approx1.087$--$1.094$, although the amounts at the jump are $a=5$, $6$, $13$ and $25$ in the four profiles. Further jumps align at $v_{\rm eff}\approx1.266$ on `span` (between $a=13$, $\delta=0.96\times10^{-4}$, and $a=14$, $4.60\times10^{-4}$) and near $1.444$ (between $a=21$--$24$ on `span`, $\delta$ rising from $0$ to $3.39\times10^{-4}$). Between jumps $\delta$ decays roughly linearly with $v_{\rm eff}$: for example after the first jump it falls from about $5\times10^{-4}$ at $v_{\rm eff}\approx1.10$ to about $1\times10^{-4}$ at $1.26$.

The least-squares sawtooth fit above, with thresholds at $v_{\rm eff}=(k-0.90)/5.61$, i.e. $0.909$, $1.087$, $1.266$, $1.444$, gives root-mean-square residual $0.73\times10^{-4}$ over the 72 points, against $1.50\times10^{-4}$ for a constant and $1.39\times10^{-4}$ for the best sawtooth in $a$ alone, $1.28\times10^{-4}$ for the best in $v_0$ alone, and $1.47\times10^{-4}$ for the best sinusoid in $v_{\rm eff}$. The improvement is therefore specific to effective speed. Residuals are mostly within about $1\times10^{-4}$; the largest are at `verran500` high $a=29$ ($-1.95\times10^{-4}$ in the earlier fit) and $a=20$ ($+1.84\times10^{-4}$), so the sawtooth is not claimed to be exact. Uniform-sarn points, all at $v_{\rm eff}=1$, have $\delta=2.25$, $2.39$ and $3.10\times10^{-4}$ at $a=20$, $1$ and $6$ respectively, against a sawtooth prediction of $2.55\times10^{-4}$; this also accounts, in sign and size, for the uniform-sarn excess of G02-P05, which no local law can produce.

At $a=0$ the sawtooth fails: the ratio is $1.0000$ on `span`, $0.999949$ on `hi3000` ($M=0.974$), $0.999985$ on `verran500` low and $0.999905$ on `verran500` high, giving $\delta=0$, $0.51$, $0.15$ and $0.95\times10^{-4}$ at $v_{\rm eff}=1$, $0.974$, $0.875$ and $0.744$, where the sawtooth predicts $2$--$3\times10^{-4}$. The correction is therefore switched off at $a=0$ in the predictor. This suggests the mechanism is tied to deposited sarn itself, not to speed alone.

## Claims

1. The segment deviation $\delta=1-\tau_{\rm obs}/\tau_{\rm pred}$ for $a>0$ is organised by effective speed $v_{\rm eff}=M(1+0.03a)^{0.7}$, with a common minimum near $v_{\rm eff}=1.083$--$1.087$ in `span`, `hi3000` and both `verran500` profiles.
2. $\delta$ jumps from below $0.6\times10^{-4}$ to above $3.8\times10^{-4}$ across $v_{\rm eff}\approx1.087$--$1.094$ in all four profiles, at amounts $a=5$, $6$, $13$ and $25$ respectively.
3. A sawtooth $\delta=0.30\times10^{-4}+4.69\times10^{-4}[1-{\rm frac}(5.61\,v_{\rm eff}+0.90)]$ fits the 72 corpus segment points with root-mean-square residual $0.73\times10^{-4}$, against $1.50\times10^{-4}$ for no correction.
4. Further threshold speeds are predicted at $v_{\rm eff}\approx1.266$ and $1.444$, spacing about $0.178$ in speed.
5. At $a=0$, $\delta$ is at most $1\times10^{-4}$ in every profile, irrespective of $v_{\rm eff}$; the sawtooth correction does not apply at $a=0$.
6. Prediction: at $a=10$ with $M=0.940$ ($v_{\rm eff}=1.130$) the ratio will be $0.99961\pm0.00008$, i.e. $\delta=(3.9\pm0.8)\times10^{-4}$, whereas at the same $a=10$ with $M=0.90$ ($v_{\rm eff}=1.081$, just below the first threshold) the ratio will be $0.99995\pm0.00008$, i.e. $\delta=(0.5\pm0.8)\times10^{-4}$.
7. Prediction: at $a=20$ with $M=0.90$ ($v_{\rm eff}=1.251$) $\delta=(0.7\pm0.8)\times10^{-4}$, while at $a=20$ with $M=0.93$ ($v_{\rm eff}=1.292$, just above the second threshold) $\delta=(4.3\pm0.8)\times10^{-4}$.
8. The attached predictor, which applies Claim 3 to stations with $a>0$ (using the stochastic-rounding expectation for non-integer $a$), retains renormalisation, cyclic wrapping and the leftward wrap gate $(st-1)\bmod N$, and is the best current predictor at the $10^{-4}$ level.

## Limitations

The sawtooth parameters are empirical and correlated ($C$ between about $5.5$ and $6.0$ fits almost as well); no physical derivation of the thresholds or of the $a=0$ exception is offered. Two `verran500` high points deviate by about $2\times10^{-4}$, so a second variable may also contribute. Fractional amounts were not used to fit the sawtooth, and its form at non-integer $a$ is an extrapolation. The decisive tests in Claims 6 and 7 require new runs costing more than the remaining budget, and are left to later rounds.

## Data

Corpus run ids reanalysed: run_ff1b6a9cc322, run_aeb8bae421b1, run_8c672e16f45e, run_37eaf1b5cea4, run_9c1b376387a5, run_bfaf56fd88fc, run_a8ab43ccabfd, run_5e29ff35ac37, run_d223293c8260, run_19a4f87f019f, run_a01bc4699eaf, run_956b6714826a, run_1af0ad7870cd, run_27fe00f584eb, run_3cab47900437, run_c97b90117537, run_99651122a8db, run_a372d02ad56e, run_3525e568cb31, run_f0925c56899b, run_e50ef34ca6be, run_fc3d646f8a96, run_d0620f33a32c, run_167e9ef5bbb0, run_304fdc0e7b19. No new run ids. No experiments were run and no instrument was built.
