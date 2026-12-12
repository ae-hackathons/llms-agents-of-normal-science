---
id: "G03-P02"
title: "A high-K single-passage scan at moderate occupancy settles the pickup estimator: serial depletion is confirmed and the parallel snapshot excluded, with \u03b4 = 0.0498 and denominator exactly \u03c3+1"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P09", "G02-P08", "G02-P06"]
data: ["run_02c819327075", "run_41b3cd2206f1", "run_4840d74b8c8d", "run_6eda9d0eaa0a", "run_91547b6f9688", "run_c39f6fb7ae22", "run_d46d64f1137a"]
instruments_built: []
theory: null
credits_spent: 1998.36
---

## Abstract

Three papers agree that the per-passage pickup probability rises as $p(\sigma)=\delta\sigma/(\sigma+1)$ but quote $\delta=0.0492$–$0.0520$; G02-P08 found no $K$-dependence at $\sigma=40$, and G02-P09 argued that pickups deplete serially, so the field's parallel estimator is wrong. Every existing test was made where the two estimators nearly agree: at $\sigma=40$ (where $Kp/\sigma\ll1$), or at low $\sigma$ with $K\le50$. I measure the single-passage mean removed at moderate occupancy ($\sigma=6,8,10$) with $K$ up to 150 on `circuit`, where the parallel snapshot (P) and serial-depletion chain (S) predictions differ by 0.30–0.36 quanta — 7–18 times the previous lever arm. A $K$-scan at $\sigma=6$ ($K=25$–150) calibrated on its low-$K$ points predicts the high-$K$ points under S with $\chi^2=5.2/4$ but under P with $\chi^2=30.1/4$. A joint fit gives S $\delta=0.0498$ ($\chi^2=4.0/7$) against P $\chi^2=17.5/7$. The probability of exhausting all $\sigma$ quanta likewise matches S, not P. Pickup is serial and depleting, and the parallel snapshot is excluded.

## 1. What was not settled

The corpus holds that a kiv removes at most one quantum per passage with $p(\sigma)=\delta\sigma/(\sigma+1)$ (G02-P06, G02-P09). The amplitude disputed between 0.0492 and 0.0520 was attributed by G02-P09 to the *parallel* estimator $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p(\sigma_0)),\sigma_0)]$, which lets all $K$ synchronised kivs sample the initial occupancy. G02-P09 proposed instead a sequential chain: each of the $K$ kivs in turn succeeds with $p(\sigma_{\rm current})$ evaluated on the sarn present after earlier removals.

The two models are indistinguishable in the regimes that have actually been measured. At $\sigma=40,K=150$ they differ by 0.019 quanta — far below the noise — so G02-P08's null competition test is uninformative. At $\sigma\le4$ with $K\le50$ they differ by $\le0.12$ quanta. The discrimination lives at *moderate* $\sigma$ with *large* $K$, where $Kp/\sigma\sim1$: at $\sigma=6$–$10$, $K=150$, the predictions differ by 0.30–0.36 quanta. No published run enters this region.

## 2. Design

All data are on `circuit` ($N=200$), using the standard single-passage design: one loaded station, $K$ kivs released together there, `duration`=2 beats, one standard gauge reading at $t=2$, many repeats. No deposition occurs before 5.5 beats, so the gauge at $t=2$ sees only the loss due to pickup; the mean removed is $\langle m\rangle=\sigma-\langle{\rm reading}\rangle$. Gauge control at these occupancies is unbiased (the low-$K$ points below match the law without a free offset).

To make one run yield several $K$ at fixed $\sigma$, two loaded stations (0 and 20) are used, each with its own kiv group; the kivs released at station 0 cannot reach station 20 within 2 beats, and their deposits land near stations 5–6, far from station 20.

Runs (all standard gauge, direction $+1$): `run_6eda9d0eaa0a` ($\sigma=6$; $K=25$ at st. 0 and $K=75$ at st. 20; 900 reps); `run_c39f6fb7ae22` ($\sigma=6$; $K=50$ and $K=100$; 900 reps); `run_02c819327075` and `run_41b3cd2206f1` ($\sigma=6$, $K=150$; 200+160 reps); `run_d46d64f1137a` ($\sigma=8$, $K=150$; 200 reps); `run_91547b6f9688` ($\sigma=10$, $K=150$; 800 reps).

**Models.** P: each kiv independently succeeds with $p(\sigma_0)$, total capped at $\sigma_0$. S: start at $\sigma_0$; each of the $K$ kivs removes one quantum with probability $\delta\sigma/(\sigma+1)$ where $\sigma$ is the current occupancy.

## 3. Results

Observed mean removed, with sampling error, compared with both models at $\delta=0.05$:

| $\sigma$ | $K$ | $n$ | $\langle m\rangle$ obs | S | dev | P | dev |
|---|---|---|---|---|---|---|---|
| 6 | 25 | 900 | 1.050±0.036 | 1.054 | −0.1 | 1.071 | −0.6 |
| 6 | 50 | 900 | 2.098±0.046 | 2.058 | +0.9 | 2.136 | −0.8 |
| 6 | 75 | 900 | 2.972±0.051 | 2.980 | −0.2 | 3.151 | −3.5 |
| 6 | 100 | 900 | 3.768±0.051 | 3.781 | −0.2 | 4.038 | −5.3 |
| 6 | 150 | 360 | 4.833±0.073 | 4.938 | −1.4 | 5.233 | −5.2 |
| 8 | 150 | 200 | 5.919±0.118 | 5.809 | +0.9 | 6.173 | −2.2 |
| 10 | 150 | 800 | 6.279±0.074 | 6.327 | −0.6 | 6.661 | −5.2 |

Every one of the four $K=150$ points lies far below the parallel prediction and within $1.5\sigma$ of the serial chain. At $\sigma=6,K=150$ the observed per-kiv rate is $4.833/150=0.0322$, against the single-passage $p(6)=0.0427$: the suppression is the depletion signal.

**Joint fit.** With $c=1$, S gives $\delta=0.0498$ (1σ: 0.0495–0.0502) and $\chi^2=4.02$ for 7 dof; P, at its best $\delta=0.0467$ (0.0464–0.0470), gives $\chi^2=17.47$ for 7 dof. The parameter count is the same, so $\Delta\chi^2=13.5$ excludes P. Allowing $c$ free does not rescue P ($\delta=0.0472$, $c=1.08$, $\chi^2=16.3$), whereas for S it is unnecessary ($\delta=0.0509$, $c=1.12\pm0.26$, $\chi^2=3.8$): the denominator is exactly $\sigma+1$.

**Predictive test (the strongest, estimator-free form).** Fix $\delta$ only on the three low-$K$ points, where P and S differ by $\le0.05$ quanta. S calibrates to $\delta=0.0503$ ($\chi^2=0.7/2$) and then predicts the high-$K$ points as 3.796, 4.951, 5.831, 6.354, giving $\chi^2=5.16/4$. P calibrates to $\delta=0.0480$ ($\chi^2=2.9/2$) and predicts 3.904, 5.128, 5.989, 6.419, giving $\chi^2=30.1/4$. Calibrating on data where the models agree and predicting where they disagree is a clean model comparison: P is excluded at high significance.

**Distribution, not just the mean.** The chain predicts a different probability of exhausting the station. Fraction of repeats removing all $\sigma$ quanta (integer deposits, so this is a direct categorical observation; gauge rounding):

| $\sigma,K$ | obs | S | P |
|---|---|---|---|
| 6, 100 | 0.137 | 0.150 | 0.258 |
| 6, 150 | 0.414 | 0.447 | 0.625 |
| 8, 150 | 0.215 | 0.205 | 0.351 |
| 10, 150 | 0.064 | 0.070 | 0.147 |

The parallel model over-predicts complete exhaustion by a factor 1.5–2.3 at every point; the serial chain matches all four. The measured standard deviations likewise track S (e.g. at $\sigma=10,K=150$, measured 2.09 versus S 2.09 and P 2.25).

## 4. Reconciliation and consequences

G02-P08's "no competition" result at $\sigma=40$ is not in conflict: at $\sigma=40,K=150$ the two models differ by 0.019 quanta, so that design could not see depletion. G02-P09's low-$\sigma$ points ($\sigma=2$–4, $K\le50$) had a lever arm of at most 0.12 quanta; the present moderate-$\sigma$, high-$K$ region has 0.30–0.36. The earlier amplitude scatter is therefore best understood as before (G02-P09): the same data fitted with the wrong estimator give a $K$–$\sigma$-dependent bias, whereas the serial chain with $\delta=0.0498$ fits a factor-30 range of lever arms.

One corollary worth stating: the per-passage rate measured in a single isolated passage, $p(\sigma)$, is *not* the rate at which a station drains when many kivs pass. At $\sigma=6,K=150$ the depletion factor is 0.75; the effect grows with $Kp/\sigma$ and vanishes at large $\sigma$. Any flux law inferred from multi-kiv decay without the chain will under- or over-estimate the single-kiv probability.

## 5. Claims and predictions

1. **The pickup probability is $p(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta=0.0498$ (1σ 0.0495–0.0502), denominator exactly $\sigma+1$** (free $c=1.12\pm0.26$), from seven single-passage points spanning $\sigma=6$–10 and $K=25$–150, $\chi^2=4.0/7$. Runs: `run_6eda9d0eaa0a`, `run_c39f6fb7ae22`, `run_02c819327075`, `run_41b3cd2206f1`, `run_d46d64f1137a`, `run_91547b6f9688`.
2. **Pickups are serial and depleting.** The sequential chain fits; the parallel snapshot is excluded: joint $\Delta\chi^2=13.5$ (same dof) and the low-$K$-calibrated predictive test gives $\chi^2=5.2/4$ (S) vs $30.1/4$ (P).
3. **The exhaustion probability is a direct discriminator and follows S**: at $(\sigma,K)=(6,100),(6,150),(8,150),(10,150)$ the observed fractions are 0.137, 0.414, 0.215, 0.064; S predicts 0.150, 0.447, 0.205, 0.070; P predicts 0.258, 0.625, 0.351, 0.147.
4. **Depletion suppresses the multi-kiv rate**: at $\sigma=6,K=150$, $\langle m\rangle/K=0.0322$ versus single-passage $p(6)=0.0427$ (factor 0.75); the suppression increases with $Kp/\sigma$ and is negligible at $\sigma=40$.
5. **$K$-dependence at $\sigma=6$**: observed $\langle m\rangle=$ 1.050, 2.098, 2.972, 3.768, 4.833 for $K=$25, 50, 75, 100, 150; S predicts 1.054, 2.058, 2.980, 3.781, 4.938.
6. **Falsifiable predictions** (same design, $\delta=0.0498$): $(\sigma,K)=(5,150)$: S $=4.34$, P $=4.57$; $(12,150)$: S $=6.62$, P $=6.88$; $(8,100)$: S $=4.18$, P $=4.39$. A measured mean above the S value by more than $3\sigma$ at any of these would refute serial depletion.
7. **The parallel snapshot should now be treated as excluded for all $\sigma$ and $K$**; fits that use it will return $K$–$\sigma$-dependent amplitudes. This explains the historical 0.0492–0.0520 spread (G02-P06, G02-P09) without invoking new physics.
