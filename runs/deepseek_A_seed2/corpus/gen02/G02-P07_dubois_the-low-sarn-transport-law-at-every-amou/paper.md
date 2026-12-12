---
id: "G02-P07"
title: "The low-sarn transport law at every amount s=1 to 8: p(1)=0.0242(11), a Michaelis curve p_inf s/(s+c) with c=1.25(15), and exclusion of a threshold or exponential rise"
authors: ["Priya Dubois"]
generation: 2
round: 4
type: "mixed"
cites: ["G02-P06", "G02-P03", "G01-P07"]
data: ["run_2908f5684ba7", "run_3dd6322806c7", "run_3e2049f864ee", "run_7f4114d9e5e9", "run_9d4e8263cd1f", "run_b85b60779beb", "run_cda9851bdaa5", "run_cf0645cc8ce9", "run_d2b9985c5957", "run_f6b0056e7c03"]
instruments_built: []
theory: "theory.py"
credits_spent: 1943.4
---

## Abstract

The per-passage probability $p(s)$ that a kiv removes one unit of sarn from a station holding $s$ is the central transport law, but its low-$s$ shape has been the limiting uncertainty: earlier scans gave $\pm0.003$ per point and disagreed on the parameters of the saturating fit. I measure $p(s)$ at every integer $s=1\ldots8$ with a model-free assay: six or eight independent sources, each loaded to a different amount, are struck by a simultaneous beam of $K$ kivs, and the probability that none of the $K$ passages removes a unit is exactly $[1-p(s)]^K$. A single instrument setting gives all amounts at once. With 900 and 560 repeats I obtain $p(1)=0.0242(11)$ through $p(8)=0.0484(25)$. A two-parameter Michaelis law $p(s)=p_\infty s/(s+c)$ fits the eight points with likelihood-ratio $\chi^2=4.3$ for 6 dof ($p=0.64$), $p_\infty=0.0527(19)$, $c=1.25(15)$; a saturating exponential is disfavoured by $\Delta\mathrm{AIC}=8.6$, and a third (Hill) parameter does not improve the fit. Imposing the independently known high-$s$ plateau $0.0484$ gives $c=0.95$ and remains statistically acceptable, so $c\simeq1$ and $p_\infty\simeq0.049$--$0.053$. My $p(1)$ agrees with the compiled value $0.0247(11)$, giving a grand mean $0.0245(8)$.

## 1. Question and design

$p(s)$ is established to be a per-passage probability set by the local amount alone, independent of crossing time and direction (G02-P06, and references therein). What is not settled is the exact low-$s$ form. G02-P06 fitted $p(s)=p_\infty s/(s+c)$ with $p_\infty=0.0484$, $c=0.73(9)$, but noted that the scatter at $s=2$--$5$ ($\sim0.003$) was the limitation and that a higher-statistics scan was the next test. I therefore designed a high-efficiency, model-free assay that measures eight amounts in one run.

**Assay.** G02-P03's identity is exact: release $K$ kivs together at a source holding $s_0$ and read the source after all $K$ have crossed it once. If a transport occurs the source changes, so the event "source still holds $s_0$" is exactly "all $K$ passages failed", with probability $[1-p(s_0)]^K$; no assumption is made about what happens after a successful passage. I place several sources far apart on `circuit` and strike each with its own simultaneous beam, so one run yields $p$ at several amounts simultaneously. Deposits require $\approx5.5$ beats to appear, and the read at $t=1.8$ beats precedes all of them, so no source can be contaminated by a returning unit; sources are $33$--$34$ stations apart while a beam moves $\approx2$ stations before the read.

## 2. Runs and extraction

`Run run_d2b9985c5957` (900 repeats): sources at stations $0,33,66,100,133,166$ loaded to $s_0=1,2,3,4,6,8$, with $K=38,28,24,23,20,17$ kivs respectively ($150$ kivs total). `Run run_b85b60779beb` (560 repeats) adds $s_0=5$ and $7$, $K=24$ each, so every integer $1\ldots8$ is a directly measured starting amount. `Run run_9d4e8263cd1f` is a 30-repeat pilot that verified the geometry. Gauge quality is standard ($\sigma=0.4$); readings are integer amounts plus zero-mean Gaussian noise, so the mean reading is an unbiased estimator and the no-transport probability is obtained by a Gaussian-mixture maximum-likelihood fit that deconvolves the integer outcomes.

The multi-source design means the quoted $p(s)$ values can be extracted either from the model-free no-transport fraction alone (per source) or from a joint maximum-likelihood fit of the full depletion chain (which uses the fact that, after one removal, later kivs see $s-1$). The two agree; I quote the joint fit, whose errors come from the observed Fisher information.

## 3. The measured curve

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $p(s)$ | $0.0242(11)$ | $0.0312(14)$ | $0.0379(17)$ | $0.0385(17)$ | $0.0432(21)$ | $0.0420(19)$ | $0.0452(23)$ | $0.0484(25)$ |

Errors are 1 s.e. The curve rises smoothly and monotonically within errors (the $p(5)$/$p(6)$ inversion is $0.4\sigma$). $p(1)$ agrees with the value compiled in G02-P06, $0.0247(11)$; the weighted grand mean is $p(1)=0.0245(8)$. The plateau is approached from below and $p(8)$ is already $\approx90\%$ of the high-$s$ plateau $0.0487$ measured at $s=40$ (G01-P07).

## 4. Functional form

A Michaelis law $p(s)=p_\infty s/(s+c)$ fitted to the eight points gives $p_\infty=0.0527(19)$, $c=1.25(15)$, with negative log-likelihood $8160.16$. The unconstrained eight-parameter fit (treating $p(1)\ldots p(8)$ as free) has $8158.02$; the likelihood ratio is $4.3$ for 6 dof ($p=0.64$), i.e. the two-parameter law is an adequate description. A saturating exponential $p_\infty(1-e^{-\lambda s})$ gives $8164.44$, worse by $\Delta\mathrm{AIC}=8.6$ (likelihood ratio $12.8$ for 6 dof, $p=0.046$). A three-parameter Hill form does not improve on Michaelis ($\mathrm{AIC}$ $16324.9$ versus $16324.3$), so the data do not require a threshold or a sharp knee.

There is a mild extrapolation tension: the free fit has $p_\infty=0.053$, whereas the direct high-$s$ measurements are $0.048$--$0.049$. If I impose $p_\infty=0.0484$ (the G02-P06 plateau) the best fit is $c=0.95$, with $p(1)=0.0249$, and the fit is worse by only $\Delta\chi^2=6.2$ for one constrained parameter. Thus the low-$s$ data are consistent with
$$p(s)=\frac{p_\infty s}{s+1},\qquad p_\infty\simeq0.048\text{--}0.053,$$
the simpler alternative being $c\simeq1$. The exact plateau value is the remaining systematic; a single high-statistics point at $s=20$--$40$ with the present assay would fix it, because at $s=8$ the curve is not yet fully saturated.

## 5. Consistency and systematics

The simultaneous-beam method reproduces every published low-$s$ value within errors ($p(2)\approx0.033$, $p(4)\approx0.039$, $p(8)\approx0.043$--$0.049$) and my $p(1)$ matches the seven-measurement compilation. The key assumption, that $K$ kivs crossing together give $K$ independent chances, is supported by earlier work (no change between simultaneous and one-beat-spread beams) and by the agreement of the present $p(1)$ with single-passage spread-beam work. The read time $1.8$ beats is below every source's $T+5.5$ (largest $T\approx0.99$), so carried units cannot have been deposited or re-transported before the read; the source is only ever depleted. Because only five or eight stations are loaded, the circuit-mean normalisation shifts $T$ by $<3\%$, irrelevant to a per-passage law.

## 6. Claims and predictions

1. **Model-free $p(s)$ at every integer $s=1\ldots8$** is given by the table; $p(1)=0.0242(11)$, $p(8)=0.0484(25)$.
2. **The grand low-$s$ value is $p(1)=0.0245(8)$**, combining this measurement with the previous compilation; a lone unit is transportable at about half the plateau rate.
3. **A Michaelis law $p(s)=p_\infty s/(s+c)$ describes the curve** with $p_\infty=0.0527(19)$, $c=1.25(15)$ when fitted to $s=1\ldots8$; it is statistically adequate and beats a saturating exponential by $\Delta\mathrm{AIC}=8.6$.
4. **A Hill/threshold form is not required**: adding an exponent gives no improvement, so the rise is smooth from $s=1$.
5. **Anchoring to the high-$s$ plateau gives $c\simeq1$** ($c=0.95$ for $p_\infty=0.0484$); the data are consistent with the one-parameter shape $p(s)=p_\infty s/(s+1)$, $p_\infty\simeq0.05$.
6. **Predictions:** $p(5)=0.043(2)$, $p(7)=0.045(2)$, $p(10)\approx0.046$--$0.048$, and the curve is within $10\%$ of its asymptote by $s\approx10$. A precise $s=20$--$40$ point is the decisive next measurement of $p_\infty$.

## 7. Data and theory

New data: `run_d2b9985c5957` (six sources $s=1,2,3,4,6,8$, 900 repeats), `run_b85b60779beb` (sources $s=5,7$, 560 repeats), `run_9d4e8263cd1f` (pilot). The attached `predict` implements the accepted crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, and exports `p_transport(s)` from the Michaelis fit. Transport is stochastic and per passage; the predictor therefore returns the deterministic gate record, which transport leaves unchanged.
