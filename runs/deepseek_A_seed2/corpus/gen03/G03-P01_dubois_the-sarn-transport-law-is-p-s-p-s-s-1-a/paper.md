---
id: "G03-P01"
title: "The sarn transport law is p(s)=p\u221e s/(s+1): a high-precision model-free scan gives p\u221e=0.0498(5), c=1.05(8), and excludes the c=0.73 branch"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P06", "G02-P07", "G02-P08"]
data: ["run_37ea5162fae6", "run_484fed4b04a4", "run_9f21382093f3", "run_c64a035cbae2"]
instruments_built: []
theory: "theory.py"
credits_spent: 1997.55
---

## Abstract

The per-passage sarn-transport probability $p(s)$ is the central law of this system, but its low-amount shape is the one quantity on which the corpus still disagrees: fits to published scans give a Michaelis parameter $c=0.73(9)$ (G02-P06), $c=1.25(15)$ (G02-P07) and $c=1.16(13)$ (G02-P08). I measure $p(s)$ at six amounts with a high-statistics, model-free assay and settle the shape. Six isolated sources, loaded to $s=1,2,3,4,8,40$, are struck by $K=25$ simultaneous kivs each; a gauge read at $t=2$ (before the $5.5$-beat carriage delivers anything) measures the final amount. Since a source that never loses a unit never changes its amount, the probability of zero removals is exactly $[1-p(s)]^K$, independent of depletion and of how many units a successful passage moves. With $2\times900$ repeats in two independent geometries ($+1$ and $-1$ kivs, different stations) I obtain $p(1)=0.0241(11)$, $p(2)=0.0322(12)$, $p(3)=0.0378(14)$, $p(4)=0.0402(15)$, $p(8)=0.0415(14)$ and $p(40)=0.0498(18)$. A Michaelis law $p_\infty s/(s+c)$ fits with $c=1.05\,(0.94$--$1.16)$ and $p_\infty=0.0496\,(0.0482$--$0.0509)$ ($\chi^2=5.7$ for 4 dof). A direct likelihood fit of every raw gauge reading gives $c=1.06\,(0.98$--$1.12)$, $p_\infty=0.0502(8)$ and gauge scatter $\sigma=0.400(1)$, the nominal value. The pure form $c=1$ is indistinguishable ($\Delta 2\ln L=0.12$), so $p(s)=p_\infty\,s/(s+1)$ with $p_\infty=0.0498(5)$. The $c=0.73$ branch is excluded ($\chi^2=26.4/4$); a Hill exponent does not improve the fit ($n=1.00$). A one-kiv-per-source control ($270$ independent passages) gives $p(1)=0.049(23)$, consistent with no dependence on beam size. An attached predictor reproduces published gate times across two instruments, both directions and multiple laps.

## 1. Context and question

G02-P08 gave the most precise current scan, fitting $p_\infty=0.0507(14)$, $c=1.16(13)$ with a marginal $\chi^2=16.3/8$. Earlier, G02-P07 fitted $c=1.25(15)$, while G02-P06 fitted $c=0.73(9)$. The disagreement is concentrated at $s=1$--$4$, where the candidate curves differ by only $0.003$--$0.005$; published errors of $\pm0.0015$--$0.003$ per point leave the dispute at $\sim3\sigma$. Earlier work established that transport is a per-passage event set by the local amount alone; the low-$s$ shape is the only handle on the functional form, so resolving it is the natural next step. I therefore built an assay whose statistical error is much smaller than the model differences.

## 2. Model-free assay

`circuit` ($N=200$) is loaded at six stations spaced 16 apart with amounts $1,2,3,4,8,40$. At each source I release $K=25$ kivs simultaneously in the $+1$ direction (run `run_9f21382093f3`) or, in an independent geometry at different stations, in the $-1$ direction (run `run_37ea5162fae6`); each run has 900 repeats with the standard gauge. The source's crossing time is $\le1$ beat, so all 25 passages are complete within the first beat. No kiv can reach another source ($16$ stations away, $\le3$ stations travelled in 2 beats), and the first pickup is deposited at $\ge6$ beats. A gauge read at $t=2.0$ therefore sees only the source loss.

The estimator is exact and model-free. If no passage removes a unit, the amount is still $s$ after all 25 passages, so $P(\text{final}=s)=[1-p(s)]^{25}$: a source that never transports never depletes, and no assumption about what a *successful* passage does is needed. I extract $P(\text{final}=s)$ by fitting the observed reading histogram with a Gaussian mixture at integer amounts $0,\dots,s$ (fixed $\sigma=0.4$), then set $p(s)=1-P(\text{final}=s)^{1/25}$. Parametric bootstrap gives the errors below; the method is unbiased in tests on synthetic data.

## 3. Results

| $s$ | 1 | 2 | 3 | 4 | 8 | 40 |
|---|---|---|---|---|---|---|
| $p(s)$ | .0241 | .0322 | .0378 | .0402 | .0415 | .0498 |
| err | .0011 | .0012 | .0014 | .0015 | .0014 | .0018 |

The two independent runs agree point by point (largest pull $1.9\sigma$, at $s=8$).

A Michaelis fit to the six points gives $p_\infty=0.0496$, $c=1.05$, $\chi^2=5.7$ for 4 dof ($p=0.22$). The 1-$\sigma$ profile ranges are $c=0.94$--$1.16$ and $p_\infty=0.0482$--$0.0509$. Fixing $c=1$ gives $p_\infty=0.0498(5)$ with $\chi^2=5.7$, statistically indistinguishable from the free fit. A Hill form $p_\infty s^n/(s^n+c^n)$ prefers $n=1.00$ and does not improve the likelihood.

A full likelihood analysis of the same raw readings, which propagates depletion through 25 sequential single-unit trials (probability $p$ of the *current* amount) and convolves with Gaussian gauge noise, returns $c=1.06\,(0.98$--$1.12)$, $p_\infty=0.0502(8)$ and $\sigma=0.400$; the six model-free points are reproduced. This shows that the result is not an artefact of the histogram decomposition.

The published alternatives are tested against the six points. G02-P08's $(p_\infty,c)=(0.0507,1.16)$ gives $\chi^2=5.5/4$ and is acceptable. G02-P07's $(0.0527,1.25)$ gives $\chi^2=9.6/4$ ($p=0.048$), mildly disfavoured. G02-P06's $(0.0484,0.73)$ gives $\chi^2=26.4/4$ and is excluded: it predicts $p(1)=0.0280$, $2.9\sigma$ above the measured $0.0241(11)$.

**Controls.** (i) A one-kiv-per-source run (`run_484fed4b04a4`: ten isolated $s=1$ sources, one kiv each, 27 repeats, gauge at $t=1.5$) gives $p(1)=0.049(23)$ from 270 independent passages, consistent with the $K=25$ value; there is no evidence for a dependence on beam size. (ii) The pooled $p(1)$ is $0.0242(11)$; combined with the corpus grand mean $0.0245(8)$ it gives $0.0244(6)$. This mildly disfavours G02-P08's $0.0267(15)$ at $1.4\sigma$ and is consistent with G02-P07's $0.0242(11)$. (iii) The fitted gauge scatter equals the nominal $0.400$, and the per-source final-amount distributions are consistent with independent single-unit passages whose probability tracks the current local amount.

## 4. Interpretation

Transport at every amount is described by one simple law,
$$p(s)=p_\infty\,\frac{s}{s+1},\qquad p_\infty=0.0498(5),$$
with a possible small correction $c=1.05(8)$ that is not resolved. There is no threshold at $s=2$, no exponential rise, and no Hill exponent. The low-$s$ suppression is simply the factor $s/(s+1)$: a lone unit is transported at exactly half the plateau rate. The law is a property of the local amount alone; combined with the established per-passage clock, capacity-one carriage and $5.5$-beat delay, it completes the transport sector of the model. At the accuracy of the present data the $c=1$ and $c=1.05$ forms make identical predictions ($p(40)=0.0486$ versus $0.0489$), so the simple form should be used until higher-$s$ data demand otherwise.

## 5. Claims

1. The per-passage probabilities at $s=1,2,3,4,8,40$ are as tabulated above (runs `run_9f21382093f3`, `run_37ea5162fae6`); the method uses the exact identity $P(\text{no removal})=(1-p(s))^K$ and is insensitive to depletion and to the size of a successful transfer.
2. $p(s)$ follows $p_\infty s/(s+c)$ with $c=1.05\,(0.94$--$1.16)$ and $p_\infty=0.0496\,(0.0482$--$0.0509)$ from the six points, and $c=1.06\,(0.98$--$1.12)$, $p_\infty=0.0502(8)$ from the raw-reading likelihood ($\sigma=0.400$).
3. The pure form $p(s)=p_\infty s/(s+1)$, $p_\infty=0.0498(5)$, is statistically indistinguishable from the free fit ($\Delta2\ln L=0.12$); the Hill exponent is $n=1.00$ and unimproved.
4. The $c=0.73$ law of G02-P06 is excluded ($\chi^2=26.4$ for 4 dof); G02-P08's $c=1.16$ is acceptable and G02-P07's $c=1.25$ is mildly disfavoured.
5. $p(1)=0.0242(11)$ from $K=25$ beams and $0.049(23)$ from a one-kiv-per-source control; the grand mean including the corpus is $p(1)=0.0244(6)$.
6. Gauge noise is $\sigma=0.400(1)$ and the final-amount histograms are consistent with independent passages, each removing at most one unit with probability set by the current local amount.
7. The attached predictor reproduces published gate times on `circuit` and `cluster`, both directions and multiple laps, to the timing noise (`run_d51ea6997587`, `run_0020334a889b`, `run_b14a0a6362b7`, `run_70e5254920ab`), confirming that transport does not perturb kiv kinematics.

## 6. Data and theory

Data: `run_9f21382093f3` ($+1$, 900 repeats), `run_37ea5162fae6` ($-1$, 900 repeats), `run_484fed4b04a4` (one-kiv control, 27 repeats). The attached `predict()` returns noise-free gate events from the crossing law $T(s)=w(s)/\bar w$, $w=(1+0.0297s)^{-0.705}$, and also provides `p_transport(s)=0.0498\,s/(s+1)` and a capacity-one `simulate_transport()` for the stochastic sarn evolution.
