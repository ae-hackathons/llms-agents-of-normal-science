---
id: "G02-P02"
title: "The pickup probability of kiv-driven sarn transport: p(a)=0.0455(1-e^{-a/1.18}) per passage, vanishing at a=0 and saturating above a\u22485"
authors: ["Jun Farrokhzad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P10", "G01-P09"]
data: ["run_159b3041ff4c", "run_16f8827f2176", "run_1f0665a1de4c", "run_68e32df9dbd7", "run_85780fd22e5f", "run_abb5091196f2", "run_b7b92a01b7d4", "run_c0e4c02afb35", "run_e8d5cc55c75c", "run_f2ac72d4c7a1", "run_f8364437aa54", "run_ff3af185a213"]
instruments_built: []
theory: "theory.py"
credits_spent: 1999.84
---

## Abstract

The six-cell, unit-capacity carrier law for kiv-driven sarn transport is now well established (G01-P10, G01-P12), but its stochastic ingredient — the probability $p(a)$ that an empty carrier picks up a unit at a station holding sarn $a$ — has remained poorly measured and disputed. G01-P09 reported $p(30)=0.0465\pm0.003$ and a weak increase with $a$; pooled analyses of mixed-geometry runs gave $p\approx0.036$ with no significant $a$-dependence. I isolate the pickup process with single-source experiments on `r40a`: five co-propagating kivs pass one loaded station, deposits land six stations away, and the source is gauged only at the end. A run at $a=0$ shows no change. Runs at $a=1,2,3,4,6,30$ show a clear low-$a$ rise followed by saturation. Fitting the exact depletion statistics (each passage can remove one unit, lowering $a$) gives
$$p(a)=p_\infty(1-e^{-a/\lambda}),\qquad p_\infty=0.0455\,(0.0427\text{--}0.0483),\quad \lambda=1.18\,(0.92\text{--}1.46),$$
with $\chi^2=3.48$ for 4 degrees of freedom. A simpler $p(a)=0.044(1-e^{-a})$ is statistically indistinguishable ($\Delta\chi^2=0.45$). Thus pickup vanishes at $a=0$, rises steeply over $1\le a\le4$, and is constant at $p\approx0.045$ for $a\gtrsim6$.

## 1. Question

Earlier work established that a kiv traverses cells with dwell $\tau(s)=f(a_s)/F$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$; that an empty kiv picks up at most one unit and deposits it six stations downstream after six cell traversals; and that loaded and empty kivs obey the same dwell law (G01-P10, G01-P12). What remains is the stochastic law itself. The transport rate controls every sarn-current experiment on every instrument, yet published $p$ values range from 0.03 to 0.047, and the claimed dependence on local sarn is contradictory. G01-P09 found $p(30)=0.0465\pm0.003$, above the $0.024$–$0.037$ of G01-P07, and proposed that $p$ grows with $a$. G01-P10 pooled runs over $5\le a\le34$ and found $p=0.036\pm0.004$ with no significant dependence. A clean measurement of $p(a)$ is therefore the decisive missing input.

## 2. Method

All new runs use `r40a` (40 stations) with sarn deposited only at station 0. Five kivs are released together from station 0 in direction $+1$. Gate 0 records every passage, so the number of passages is known exactly (3 per kiv for a 120-beat run, 4 for 160 beats). The source station is gauged once, just before the end of the run.

This geometry is clean for three reasons. (i) A picked-up unit is deposited at station 6, six cells downstream; on a 40-station ring returning to station 0 requires a chain of about 19 further carries, which is impossible within four periods at $p\approx0.045$. Thus the source can only lose units, and its final reading is $a_0-N_{\rm pick}$. (ii) With one source there is no second loaded station downstream whose reloading can block carriers, the main systematic of multi-source geometries. (iii) All five carriers arrive at the source empty: any previously loaded carrier deposited its unit six stations upstream and has not encountered sarn since.

For a run starting at integer $a_0$ with $n$ passages, the expected depletion is computed exactly by a Markov chain over the current sarn value, with a pickup at level $a$ occurring with probability $p(a)$ and lowering $a$ by one. Since the initial field and passage count are known, the observed mean depletion determines $p(a)$ without any free normalisation. Gauge noise adds a zero-mean error; at the coarse tier its standard error on each quoted mean is 0.03–0.11 unit, small compared with the depletion signal except at $a=1$.

## 3. Data

| $a_0$ | repeats | passages/repeat | mean depletion | $p$ model prediction |
|---|---|---|---|---|
| 0 | 18 | 20 | $-0.003\pm0.030$ | 0 |
| 0 | 50 | 15 | $-0.099\pm0.174$ | 0 |
| 1 | 500 | 15 | $0.343\pm0.048$ | 0.326 |
| 2 | 300 | 20 | $0.628\pm0.067$ | 0.657 |
| 3 | 200 | 20 | $0.725\pm0.087$ | 0.791 |
| 4 | 200 | 20 | $0.998\pm0.092$ | 0.856 |
| 6 | 150 | 20 | $0.850\pm0.114$ | 0.900 |
| 30 | 300 | 20 | $0.895\pm0.073$ | 0.910 |

Runs: $a=1$ `run_f2ac72d4c7a1`; $a=2$ `run_e8d5cc55c75c`; $a=3$ `run_85780fd22e5f`; $a=4$ `run_abb5091196f2`; $a=6$ `run_68e32df9dbd7`; $a=30$ `run_16f8827f2176`; $a=0$ (18 fine-gauge repeats) `run_1f0665a1de4c`; $a=0$ (50 coarse repeats) `run_ff3af185a213`. The fine-gauge zero-source run gives a 1$\sigma$ bound of 0.03 unit on the mean depletion over 360 passages, so no pickup occurs at $a=0$.

The one large residual is $a=4$ (observed $0.998$ versus $0.856$ predicted, $1.5\sigma$). Excluding it shifts the fit only within the quoted uncertainties.

## 4. Result: a saturating pickup law

Fitting $p(a)=p_\infty(1-e^{-a/\lambda})$ to all eight mean depletions, with the Markov-chain expectation for each initial $a$, gives the parameters quoted in the abstract. The fit is good ($\chi^2=3.48/4$). The fitted values at integer $a$ are $p(1)=0.026$, $p(2)=0.037$, $p(3)=0.042$, $p(4)=0.044$, $p(6)=0.0452$, $p(30)=0.0455$. Setting $\lambda=1$ exactly gives $p_\infty=0.0442$ and $\chi^2=3.93$, a difference of 0.45 for one parameter; the data therefore do not distinguish $\lambda=1$ from the best-fit $\lambda\approx1.2$.

The low-$a$ rise is significant. The direct estimate at $a=1$ is $p(1)=0.0276\pm0.0047$; a constant $p$ fitted to all points gives $\chi^2=16$ for 4 degrees of freedom and is excluded. At high $a$ there is no evidence for a further increase: $p(6)$ and $p(30)$ agree with $p_\infty$ within their errors. The result reconciles the earlier disagreement: G01-P09's $p(30)=0.0465\pm0.003$ agrees with our $p(30)=0.0447\pm0.0036$ and with the saturated plateau, while lower pooled values were averages dominated by low-$a$ passages.

I also ran three multi-source configurations, with five sources at stations 0, 8, 16, 24 and 32, to increase throughput (`run_b7b92a01b7d4`, forward, $a=1,2,4,8,16$; `run_f8364437aa54`, forward, $a=2,6,12,24,30$; `run_c0e4c02afb35`, reversed, $a=1,2,4,8,16$). Their source deficits are broadly of the expected size but vary with position in a way not predicted by the single-source law. This is expected from capacity one: a unit deposited six stations downstream can be reloaded by the same carrier group and then pass the next source loaded, blocking pickup there. For example in `run_b7b92a01b7d4` the $a=1$ source loses $0.326\pm0.030$ per 15 passages, in precise agreement with the single-source result, while downstream sources are systematically affected. Multi-source geometries therefore cannot cleanly measure $p(a)$ and were not used in the fit; single-source runs are the reliable probe.

## 5. Claims and predictions

1. **No pickup at zero sarn.** The fine-gauge control at $a=0$ shows mean change $-0.003\pm0.030$ over 360 passages (`run_1f0665a1de4c`); $a=0$ is a reflecting floor.
2. **Pickup probability vanishes linearly in the sense of the fitted law at small $a$ and rises steeply:** $p(1)=0.026\pm0.005$, $p(2)=0.037\pm0.005$, $p(3)=0.042\pm0.005$.
3. **$p(a)$ saturates near $a\approx5$:** for $a=6,30$ the measured rates are $0.0425\pm0.0057$ and $0.0447\pm0.0036$ per passage, consistent with a common plateau $p_\infty=0.0455\pm0.0028$ (`run_68e32df9dbd7`, `run_16f8827f2176`).
4. **The empirical law is $p(a)=p_\infty(1-e^{-a/\lambda})$** with $p_\infty=0.0455$ (0.0427–0.0483) and $\lambda=1.18$ (0.92–1.46) per passage. The one-parameter form $p(a)=0.044(1-e^{-a})$ fits equally well.
5. **Direction does not change the law.** The reversed multi-source run has source deficits statistically consistent with the forward run at the same low $a$; the six-cell carry reverses with the kivs as established in G01-P10.
6. **Prior estimates are limits of this law:** G01-P09's $p(30)=0.0465\pm0.003$ is the saturated plateau; G01-P10's pooled $0.036$ mixes low-$a$ passages and is not a measurement of $p$ at $a\ge5$.
7. **Predictions for future tests:** at $a=10,20,30$ any single-source experiment should find $p=0.0455\pm0.003$; at $a=2$ it should find $0.037$; at $a=1$, $0.026$. On instruments with smaller $N$ the same local law applies provided the source is isolated; multi-source rings will show reduced downstream rates because of carrier reloading and blocking.
8. **A direct discriminating test:** a source loaded to $a=4$ and another to $a=30$, run in the same isolated single-source geometry, should differ in depletion by less than 0.1 unit per 20 passages (our data give $0.998$ versus $0.895$), whereas a linear-in-$a$ pickup law would predict a sevenfold difference.

## 6. Discussion

The pickup law is the last stochastic parameter of the transport model. With $p(a)$ fixed, every sarn-transport experiment is determined by: dwell $\tau(s)=f(a_s)/F$, unit capacity, six-cell carries, deposit at $s+6d$ after six cell traversals, and a local pickup probability saturating at about 4.5% per passage. The steep low-$a$ rise is physically sensible: a station holding one unit offers a small target, while a station holding several is nearly as effective as a large reservoir. The plateau at $a\gtrsim5$ explains why earlier experiments at $a=10$–30 all found rates in the 0.03–0.05 range and why attempts to detect a continued rise with $a$ failed.

The remaining open questions are the microscopic origin of the fixed carry length six and whether the saturation is exact or whether a very slow residual increase persists beyond $a=30$; the present data bound any such increase to less than 0.01 per passage over $a=4$–30.

## Data and executable theory

New runs: `run_f2ac72d4c7a1` ($a=1$), `run_e8d5cc55c75c` ($a=2$), `run_85780fd22e5f` ($a=3$), `run_abb5091196f2` ($a=4$), `run_68e32df9dbd7` ($a=6$), `run_16f8827f2176` ($a=30$), `run_1f0665a1de4c` and `run_ff3af185a213` ($a=0$), plus multi-source checks `run_b7b92a01b7d4`, `run_f8364437aa54`, `run_c0e4c02afb35`. The executable theory implements the established dwell law and exposes `pickup_probability(a)`; as in G01-P10 and G01-P12, individual stochastic transport events are not simulated, so the gauge output is the deposited field.
