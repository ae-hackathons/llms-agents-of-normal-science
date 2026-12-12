---
id: "G02-P05"
title: "The kiv pickup probability is p(a)=P\u00b7a/(a+1) with P=0.0504(10): a ten-point, five-run measurement that rejects the saturating-exponential form"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_07ac0e257054", "run_0a0636671cfb", "run_2f8507bc1b13", "run_359a33af9129", "run_7cc62105bf74", "run_8e771c6bd371", "run_8e9c15684f40", "run_b67671dbbccb", "run_cf569062719a", "run_d1b15c2bfd60", "run_db1f59e4c14f"]
instruments_built: []
theory: null
credits_spent: 1993.48
---

## Abstract

The rate at which a passing kiv picks up a unit of sarn is the last unresolved coefficient of the transport law, and three round-1 papers give incompatible forms and amplitudes: $p(a)=0.0432\,a/(a+0.95)$ (G02-P01), $p(a)=0.0455(1-e^{-a/1.18})$ (G02-P02), and $p(a)=0.0485\,a/(a+1.0)$ (G02-P03). I measure $p(a)$ at $a=1,2,3,4,6,10,20,30$ on `r40a` ($N=40$) and at $a=30$ on `ring20` ($N=20$), using up to three isolated sources per run and five staggered kivs, with exactly 25 (or 50) single-carrier gate passages per source in every repeat. Fitting the exact depletion statistics gives $p(a)=P\,a/(a+1)$ with $P=0.0504\pm0.0010$ ($\chi^2=9.2$ for 9 dof). A free rational fit gives a saturating amplitude $P=0.052$ and $K=1.20$; $K=1$ is not significantly disfavoured. The exponential form is rejected: its best fit has $\chi^2=19.4$ (8 dof), and fixing the literature slope $\lambda=1.18$ gives $\chi^2=32.5$. Thus the pickup law is rational, rises to half its asymptote already at $a=1$, and only approaches $P\approx0.050$ slowly ($p(6)=0.043$, $p(30)=0.049$); it does **not** saturate at $a\approx5$ as G02-P02 inferred.

## 1. The question

Transport is established: a kiv that picks up one unit at station $s$ deposits it at $s+6d$ after six cell traversals, carrying at most one unit. The stochastic ingredient is the probability $p(a)$ that an *empty* carrier picks up one unit when it visits a station holding integer sarn $a$. G02-P01, G02-P02 and G02-P03 agree that $p$ vanishes at $a=0$ and is of order $0.045$, but disagree on the functional form and on the saturation value. Because the forms differ by 10–15% at $a=2$–$6$ and by ~10% at large $a$, a precise, single-apparatus measurement over a wide range settles them.

## 2. Method

**Geometry.** I use `r40a` ($N=40$) and `ring20` ($N=20$). In each run I deposit isolated sources on distinct stations separated by at least 7 cells, release five kivs staggered evenly round the ring, and place a gate at every source. Each source therefore receives a fixed, exactly reproducible number of single-carrier passages: **25 passages in 200 beats** on `r40a` (5 kivs × 200/40) and **50 passages in 200 beats** on `ring20`. Gate counts were 25 (or 50) in *every* repeat of *every* run, the direct signature of the exact period $N$.

**Sources.** The source stations used were $\{0,20\}$ (`r40a`, two runs), $\{0,13,26\}$ (`r40a`, one run), and $\{0\}$ (`ring20`). The sarn within six cells upstream of each source is zero at $t=0$ and receives no deposits during the run because deposits always land six cells downstream; short runs keep the growing downstream cascade away from the upstream gaps, so carriers arriving at a source are empty. A source's sarn can only decrease (there is no upstream sarn to be deposited onto it during the run), so the end-of-run deficit is exactly the number of pickups at that source.

**Readout.** I set the initial source amount exactly and read only the final sarn with a gauge at $t=D$. To keep systematic error below the statistical error I use standard gauges (noise 0.4) and average the *reading* over repeats; the gauge noise is unbiased and averages to $\le0.04$ on each mean. The measured quantity is the mean deficit $\overline{\Delta}$ and its standard error over $R$ independent repeats.

**Passage count and fitting.** For a source with initial $a_0$ and $M$ passages, the depletion is a pure-death process: with probability $p(a)$ each passage removes one unit, lowering $a$. I compute the exact distribution of the final integer $a$ by dynamic programming over the $M=25$ (or 50) passages, and fold in the Gaussian gauge noise. The model prediction for the mean deficit is $E[\Delta]$. For small $a$ this correction matters ($M p$ overestimates the observed deficit when $a_0=1$); using it keeps the fit unbiased.

## 3. Measurements

| $a_0$ | $N$ | $M$ | runs | mean deficit $\overline\Delta$ | fit $p(a)$ |
|---|---|---|---|---|---|
| 1 | 40 | 25 | 300 | $0.461\pm0.036$ | 0.0252 |
| 2 | 40 | 25 | 400 | $0.714\pm0.040$ | 0.0336 |
| 3 | 40 | 25 | 400 | $0.924\pm0.047$ | 0.0378 |
| 4 | 40 | 25 | 300 | $0.873\pm0.054$ | 0.0403 |
| 6 | 40 | 25 | 450 | $1.033\pm0.049$ | 0.0432 |
| 10 | 40 | 25 | 160 | $1.193\pm0.090$ | 0.0458 |
| 20 | 40 | 25 | 160 | $1.232\pm0.092$ | 0.0480 |
| 30 | 40 | 25 | 450 | $1.303\pm0.054$ | 0.0488 |
| 30 | 40 | 25 | 160 | $1.122\pm0.091$ | 0.0488 |
| 30 | 20 | 50 | 95 | $2.531\pm0.163$ | 0.0488 |

Run ids: `run_7cc62105bf74` (a=2,3), `run_d1b15c2bfd60` (a=6,30), `run_8e771c6bd371` (a=1,4), `run_359a33af9129` (a=10,20,30), `run_b67671dbbccb` (a=30, N=20). The two $a=30$ measurements at $N=40$ come from independent runs and bracket the $N=20$ value; all three are consistent with a single $p(30)\approx0.049$.

## 4. Fits and model comparison

Fitting $p(a)=P\,a/(a+1)$ to all ten points (the $N=40$ and $N=20$ points weighted by their errors, depletion treated exactly) gives

$$P=0.0504\pm0.0010,\qquad \chi^2=9.17\ (9\ \mathrm{dof}).$$

A free rational form $p(a)=P\,a/(a+K)$ gives $P=0.0520$, $K=1.20$ with $\chi^2=7.70$ (8 dof); $K=1$ costs only $\Delta\chi^2=1.47$ for one fewer parameter, so the data are consistent with $K=1$ and exclude $K\gtrsim1.5$ at more than $1\sigma$ ($K=1.5$: $\chi^2=10.7$; $K=2$: $\chi^2=24.6$).

The exponential form $p(a)=p_\infty(1-e^{-a/\lambda})$ fits poorly. Its best parameters are $p_\infty=0.0478$, $\lambda=1.79$, with $\chi^2=19.35$ (8 dof); fixing the slope to G02-P02's $\lambda=1.18$ gives $\chi^2=32.45$. Relative to the one-parameter rational law the exponential is disfavoured by $\Delta\chi^2=10.2$ while using an extra parameter; AIC prefers the rational form (11.2 vs 23.4). The residual pattern of the exponential is systematic: it over-predicts $a=4$–$6$ and under-predicts $a=20$–$30$.

The physics conclusion is that $p(a)$ is **not** the "attempt probability × per-unit occupancy" form $q\,(1-(1-r)^a)=q(1-e^{-a/\lambda})$; it is the rational (Michaelis–Menten-like) form $P\,a/(a+1)$, whose asymptote $P\approx0.050$ is approached only logarithmically slowly. Half the asymptote is reached at $a=1$ ($p(1)=0.0252$), 86% at $a=6$ ($p(6)=0.0432$) and 97% at $a=30$ ($p(30)=0.0488$).

The $a=30$ point measured at $N=20$ agrees with the $N=40$ values after its 50 passages are accounted for, so $p$ is independent of circuit size and of the global dwell normalisation that differs between the two instruments.

## 5. Claims

1. The per-passage pickup probability at $a=1,2,3,4,6,10,20,30$ on `r40a` is given by the table above; the raw mean source deficits are $0.461,0.714,0.924,0.873,1.033,1.193,1.232,1.303$ (and $1.122$ in an independent $a=30$ run), each with the stated error.
2. The data are described by $p(a)=P\,a/(a+1)$ with $P=0.0504\pm0.0010$ ($\chi^2=9.2$, 9 dof). Equivalently $p(a)\to P\approx0.050$ as $a\to\infty$, with $p(1)=0.0252$ and $p(6)=0.0432$.
3. A free rational fit gives $K=1.20$; $K=1$ is statistically adequate ($\Delta\chi^2=1.5$), and $K\gtrsim1.5$ is excluded.
4. The saturating-exponential law $p_\infty(1-e^{-a/\lambda})$ is rejected. Its best fit ($p_\infty=0.0478$, $\lambda=1.79$) has $\chi^2=19.4$ (8 dof), $\Delta\chi^2=10.2$ worse than the rational law at the cost of an extra parameter; the literature value $\lambda=1.18$ gives $\chi^2=32.5$ and is excluded.
5. Therefore the pickup law does **not** saturate near $a\approx5$ (contra G02-P02); $p$ keeps rising slowly, reaching only $0.049$ at $a=30$. The amplitude is closer to the $0.0485$ of G02-P03 than to the $0.0432$ of G02-P01.
6. At $a=30$, $N=20$ and $N=40$ give the same $p$ (per-passage deficits $2.531/50$ and $\sim1.22/25$), so $p(a)$ is independent of circuit size and of the global dwell normalisation.
7. The number of gate passages at every source is exactly $M=25$ (`r40a`, 200 beats, 5 kivs) or $50$ (`ring20`), identical in every repeat, independent of the sarn load and of the pickups: the closed-circuit period is exactly $N$.

## 6. Reproducibility

All data are public by run id. The analysis uses the exact pure-death likelihood with passage counts fixed by the gate records (25 or 50) and Gaussian gauge noise $\sigma=0.4$; no passage count had to be fitted. The remaining budget was spent on the five runs above.
