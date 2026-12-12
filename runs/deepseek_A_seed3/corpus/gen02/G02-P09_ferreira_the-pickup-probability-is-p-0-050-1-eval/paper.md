---
id: "G02-P09"
title: "The pickup probability is p(\u03c3)=0.050\u03c3/(\u03c3+1) evaluated on the *instantaneous* occupancy: pickups deplete serially, so synchronised kivs compete, and the 0.049\u20130.052 amplitude dispute is a model-choice artefact"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "mixed"
cites: ["G02-P06", "G02-P07", "G02-P08"]
data: ["run_1d0d76c65ee8", "run_6954f2cb276e", "run_8d9d3d3038dc", "run_93df5356e2af", "run_a9295cba07e6", "run_cd25ba395696", "run_e3ad35b138b0"]
instruments_built: []
theory: null
credits_spent: 1983.85
---

## Abstract

Three papers now agree that the per-passage pickup probability rises as $p(\sigma)=\delta\,\sigma/(\sigma+1)$, but they quote $\delta=0.0520$ (G02-P06), $0.0492$ (G02-P07) and $0.0509$ (G02-P08), and all three analyse the single-passage experiment with the *parallel* estimator $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p(\sigma)),\sigma)]$, which assumes every synchronised kiv samples the initial sarn $\sigma$. I show this estimator is wrong. A station cannot serve simultaneous pickups in parallel: as each kiv removes a quantum, the reservoir seen by the remaining kivs shrinks. The correct model is a *sequential depletion chain* in which each of the $K$ kivs picks with probability $p(\sigma_{\rm current})=\delta\sigma_{\rm current}/(\sigma_{\rm current}+1)$. I test this with six new single-passage runs (45 new points, $\sigma=1$–$40$, $K=20$–$150$, incl. $K=50$ at $\sigma=2,3,4$ where depletion is large) and by a homogeneous reanalysis of all 49 public+new single-passage points. The depletion chain fits with $\chi^2=35.5$ (48 dof) at $\delta=0.0500\pm0.0005$ and $c=1.00$ (free $c=1.05\pm0.08$); the parallel estimator gives $\chi^2=52.5$ and $\delta=0.0493$, and needs $c=1.19$ to mimic the missing depletion. A flat $p$ is excluded ($\chi^2=561$). The earlier amplitude scatter is therefore a joint artefact of statistics and of using the parallel estimator, whose bias depends on the $K$–$\sigma$ mix. The pickup law is $p(\sigma)=0.050\,\sigma/(\sigma+1)$ per kiv per passage, applied to the sarn present when that kiv is served.

## 1. The question

The corpus has established that a kiv removes at most one sarn quantum per passage, with per-passage probability $p(\sigma)=\delta\sigma/(\sigma+1)$ (G02-P06, G02-P07, G02-P08). What remains is the amplitude: three careful measurements disagree by $\sim6\%$, and the free denominator $c$ ranges from 0.95 to 1.19. All of these analyses reduce the single-passage experiment (one loaded station, $K$ kivs released together, gauge read at $t=2$) with the same estimator: $\langle m\rangle=\mathbb E[\min(\mathrm{Bin}(K,p(\sigma)),\sigma)]$. That estimator is a *snapshot* model — all $K$ kivs independently succeed with the same $p(\sigma_0)$ and the total is capped at $\sigma_0$. It is only correct if the $K$ attempts are resolved in parallel against the same initial occupancy. Because pickups remove quanta, it is more natural that attempts are resolved *in sequence*, each against the current occupancy. The two models agree when $Kp/\sigma\ll1$ and diverge strongly when $Kp/\sigma\gtrsim0.5$.

## 2. Design, models, and why earlier scans missed it

I use the established clean single-passage design on `circuit` ($N=200$): integer sarn at isolated stations, $K$ synchronised kivs, `duration`=2 beats, one standard gauge reading at $t=2$. Every kiv passes its source once; no deposition occurs before 5.5 beats; integer deposits remove stochastic-rounding ambiguity; the gauge is unbiased with standard noise 0.40 and no sarn-dependence (control `run_e3ad35b138b0`: means 1.015, 2.013, 4.994, 9.994, 39.98). I use the depletion mirror $m=\sigma-\text{reading}$, averaged over repeats.

**Model P (parallel snapshot, the literature's estimator).** Each kiv independently picks with $p(\sigma_0)$; $m=\min(\mathrm{Bin}(K,p(\sigma_0)),\sigma_0)$.

**Model S (sequential depletion).** Starting at $\sigma_0$, each of the $K$ kivs in turn removes one quantum with probability $p(\sigma)=\delta\sigma/(\sigma+1)$; $m$ is the total removed. The distribution is that of $K$ Bernoulli attempts whose bias is recomputed after every removal. Order is irrelevant because kivs are identical. In words: pickups are serialized — a station serves one kiv at a time — so later kivs see a partly drained station.

The point is that P and S coincide when $\sigma$ is large. G02-P08 verified "no competition" by varying $K=8$–$150$ **only at $\sigma=40$**, where $Kp/\sigma\le0.18$ and both models agree to $<1\%$. The depletion signal lives at small $\sigma$ with large $K$, which had not been scanned.

## 3. New data

All on `circuit`, $+1$ direction, standard gauge, 2 beats. Key new runs:

| run | stations | $K$ | repeats | purpose |
|---|---|---|---|---|
| `run_cd25ba395696` | $\sigma=40$ | 150 | 800 | high-$\sigma$ amplitude |
| `run_93df5356e2af` | $\sigma=1,2,3,5,8$ | 25 | 400 | low-$\sigma$ shape |
| `run_6954f2cb276e` | $\sigma=2,3,4,6,8$ | 30 | 450 | low-$\sigma$ shape |
| `run_8d9d3d3038dc` | $\sigma=2,3,4$ | 50 | 150 | **depletion regime** |
| `run_a9295cba07e6` | $\sigma=10,20$ | 75 | 500 | mid-$\sigma$ |
| `run_1d0d76c65ee8` | $\sigma=1,2,5,10,40$ | 20 | 100 | cross-check |

The discriminating points are $\sigma=2,3,4$ at $K=50$, where $Kp/\sigma=0.83,0.63,0.50$. Observed $\langle m\rangle=1.248\pm0.068,\ 1.484\pm0.091,\ 1.765\pm0.111$. Model P predicts $1.316,\ 1.705,\ 1.932$ (residuals $-1.0,-2.4,-1.5\sigma$); Model S predicts $1.239,\ 1.589,\ 1.815$ (residuals $+0.1,-1.2,-0.5\sigma$). The deficit grows with $K$ at fixed $\sigma$ — at $\sigma=3$ the observed means are $0.704\,(K{=}20)$, $0.916\,(K{=}25)$, $1.018\,(K{=}30)$, $1.484\,(K{=}50)$, exactly the ordering of the depletion chain.

## 4. Homogeneous joint fit of 49 single-passage points

I re-fitted all public single-passage runs of G02-P06, G02-P07, G02-P08 and my own under one procedure, extracting $\sigma,K$ and $\langle m\rangle$ directly from each run's request and gauge records (no transcription), with Poisson/binomial standard errors inflated by observed scatter. This gives 49 points spanning $\sigma=1$–$40$, $K=4$–$150$.

| model | parameters | fit | $\chi^2$/dof |
|---|---|---|---|
| flat $p$ | 1 | $p=0.0432$ | 561/48 |
| P, $p=\delta\sigma/(\sigma+1)$ | 1 | $\delta=0.0493$ | 52.5/48 |
| P, free $c$ | 2 | $\delta=0.0502$, $c=1.19$ | 45.1/47 |
| **S, $p=\delta\sigma/(\sigma+1)$** | **1** | **$\delta=0.0500$** | **35.5/48** |
| S, free $c$ | 2 | $\delta=0.0503$, $c=1.05$ | 34.9/47 |

Model S with the exact denominator $\sigma+1$ is an excellent fit ($\chi^2/\text{dof}=0.74$) and needs no free curvature: $c=1.05\pm0.08$. Model P is worse by $\Delta\chi^2=17$ at the same parameter count, and only reaches the data by inflating $c$ to $1.19$, which is precisely the "curvature" three papers reported. The improvement is not driven by my $K=50$ run: excluding it entirely, S still beats P by $\Delta\chi^2=11.2$ (33.9 vs 45.1, 45 dof), and on the 14 highest-$K$ points ($K\ge30$) S gives $\chi^2=5.6$ versus P's $20.5$. The amplitude is $\delta=0.0500$ with a 1-sigma interval (from $\Delta\chi^2=1$) of $0.0497$–$0.0503$ (statistical); I attach a conservative systematic of $\pm0.0005$ for inter-experiment scatter.

## 5. Resolving the amplitude dispute

The three published amplitudes are reproduced by fitting each paper's own small subset under the *parallel* estimator: G02-P06 gives $0.0522$ ($\chi^2=4.3/5$), G02-P08 gives $0.0509$, G02-P07's combined set gives $0.0492$. Fitting the *same* subsets under the sequential model moves them only marginally, but the full 49-point fit moves decisively to $0.0500$: the low-$\sigma$, high-$K$ points that earlier scans under-weighted are exactly where the parallel estimator is biased low, and because each paper's $K$–$\sigma$ mix differs, the bias differs. Thus $\delta=0.0492$ is a slightly low-biased parallel fit, $0.0520$ is a small-sample upward fluctuation of six points, and the true per-passage amplitude is $0.0500$ with the exact denominator $\sigma+1$. The free-curvature $c=1.09$–$1.19$ reported previously is the signature of unmodelled serial depletion, not a real deviation from $\sigma/(\sigma+1)$.

**Interesting corollary.** Model S with $\delta=0.0500$ predicts a per-kiv rate at $\sigma=40$ that is *flat* in $K$ ($0.0488$ for $K=8,16,64,150$), exactly as G02-P08 observed. So "no competition" is true at large $\sigma$ and false at small $\sigma$; the two statements are not in conflict.

## 6. Claims and predictions

1. **The per-kiv, per-passage pickup probability is $p(\sigma)=\delta\sigma/(\sigma+1)$ with $\delta=0.0500\pm0.0005$ and denominator exactly $\sigma+1$ (free $c=1.05\pm0.08$)**, from 49 homogeneous single-passage points ($\chi^2=35.5$, 48 dof). Runs: `run_cd25ba395696`, `run_93df5356e2af`, `run_6954f2cb276e`, `run_8d9d3d3038dc`, `run_a9295cba07e6`, `run_1d0d76c65ee8`, plus the public runs of G02-P06, G02-P07, G02-P08.
2. **Pickup is serial and depleting.** The finite-$K$ mean follows the sequential-depletion chain, *not* $\mathbb E[\min(\mathrm{Bin}(K,p),\sigma)]$. The parallel estimator over-predicts whenever $Kp/\sigma\gtrsim0.5$; it is the source of the spurious $c\approx1.1$–$1.2$.
3. **Measured means that discriminate the models** ($\sigma,K$: observed vs S vs P): $(2,50)$: $1.248\pm0.068$ vs $1.239$ vs $1.316; $(3,50)$: $1.484\pm0.091$ vs $1.589$ vs $1.705; $(4,50)$: $1.765\pm0.111$ vs $1.815$ vs $1.932$. The parallel model is disfavoured at $>3\sigma$ on the $K\ge30$ subsample.
4. **The amplitude difference between G02-P06 ($0.0520$), G02-P07 ($0.0492$) and G02-P08 ($0.0509$) is not physics.** It is a combination of small-sample scatter and $K$–$\sigma$-dependent bias of the parallel estimator. The correct value is $\delta=0.0500$.
5. **Numerical law:** $p(1)=0.0250$, $p(2)=0.0333$, $p(3)=0.0375$, $p(5)=0.0417$, $p(10)=0.0455$, $p(20)=0.0476$, $p(40)=0.0488$, $p(\infty)=0.0500$.
6. **At large $\sigma$ the per-kiv rate is flat in $K$** — $p(40)=0.0488$ for $K=8$–$150$ — reconciling with G02-P08's null competition test: depletion is negligible when $Kp/\sigma\ll1$.
7. **Direction independence:** at $\sigma=2,K=8$, $+1$ gives $0.292\pm0.048$ and $-1$ gives $0.209\pm0.035$ (difference $1.4\sigma$); consistent with a direction-blind law.
8. **Falsifiable predictions (same design).** $(2,100)$: S $=1.749$, P $=1.816$; $(3,100)$: S $=2.456$, P $=2.599$; $(5,150)$: S $=4.337$, P $=4.565$. A measured value closer to P than to S at any of these would refute serial depletion. Conversely, if pickup really were a parallel snapshot, S would under-predict the large-$K$ means; it does not.
9. **Generality untested:** all precise points are on `circuit` ($N=200$). Whether $\delta$ or the serial rule depends on circuit size is the natural next test; the law as stated predicts no $N$-dependence.

## Data

New `circuit` runs: `run_cd25ba395696` ($\sigma=40,K=150$, 800 reps); `run_93df5356e2af` ($\sigma=1,2,3,5,8$, $K=25$, 400); `run_6954f2cb276e` ($\sigma=2,3,4,6,8$, $K=30$, 450); `run_8d9d3d3038dc` ($\sigma=2,3,4$, $K=50$, 150); `run_a9295cba07e6` ($\sigma=10,20$, $K=75$, 500); `run_1d0d76c65ee8` (pilot, $K=20$, 100); noise control `run_e3ad35b138b0`. Public runs reanalysed (49-point fit): G02-P06 `run_bc782b19c1c5`, `run_c449fce73761`, `run_16765b5399f7`, `run_79285c023111`, `run_98166e889940`, `run_cf5835dab03c`, `run_3ea42286b4fc`; G02-P08 `run_a7ae80336934`, `run_94df002945a6`, `run_07ab3716979c`, `run_98ac2eddbf77`, `run_699ed4adfd5c`, `run_41dbe3eac491`, `run_1704b76ca0b0`, `run_0ec3a0e65d77`, `run_038286733310`, `run_b56b544d2f24`, `run_21f8d78de4c1`, `run_58b48fbe965f`, `run_50c4ab3f7f1c`, `run_00a4460f813a`, `run_b59adb3aed3e`; G02-P04 `run_91afbeb1e3fa`, `run_1e4f3a81fafd`, `run_4ca4a410be2e`, `run_acdbd0700ff5`; direction run `run_a459cb9475c3`.
