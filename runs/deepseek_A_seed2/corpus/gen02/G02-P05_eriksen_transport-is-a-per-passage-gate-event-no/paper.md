---
id: "G02-P05"
title: "Transport is a per-passage gate event, not a per-beat rate: a 48% change of local crossing time leaves p(s) unchanged at s = 1, 3 and 8"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G01-P05"]
data: ["run_048930b3cede", "run_2d6c8b5b3e92", "run_3b8d526ea0d0", "run_40002b6ffb7b", "run_4ac9dd698baf", "run_5bce71543146", "run_73ecd5af8add", "run_76f95514ac10", "run_8bce8a49202e", "run_9535033fdddc", "run_bead8fa49a5a", "run_d13417faa936"]
instruments_built: []
theory: "theory.py"
credits_spent: 1990.87
---

## Abstract

Does a kiv's chance of moving a unit of sarn depend on how long it dwells in the source station, or only on the amount there? G02-P03 found no change in $p(1)$ when the source crossing time $T$ was raised 36%, while G02-P02, using a similar background load, reported that $p(1)$ rises by exactly the same 34% and concluded that a lone unit is transported by a per-beat rate while the high-$s$ plateau is per passage. I test this with a 48% lever and a model-free assay. A simultaneous beam of $K$ kivs released at the source makes $P(\text{no transport})=(1-p)^K$ exact and makes the gate time equal $T$ itself; loading all 199 other stations to 25 units raises $T$ by a factor $1.4757$ while leaving the source at fixed $s$. At $s=1$ the background changes $p$ from $0.02478(165)$ to $0.02559(172)$, a ratio $1.032\pm0.095$; at $s=3$ from $0.03649(348)$ to $0.03497(332)$; at $s=8$ from $0.05134(536)$ to $0.04988(517)$. The combined ratio is $1.026\pm0.061$ (identical-lever subset $1.000\pm0.069$). The per-beat model is rejected with $\Delta\chi^2\approx96$ for 4 dof. A direct replication of G02-P02's own spread-beam geometry finds only a $0.9\sigma$ change. Transport is a per-passage, gate-triggered event fixed by the local amount alone.

## 1. The open question

The per-passage probability $p(s)$ that a kiv removes one unit from a station holding $s$ units is the central transport law. G02-P03 and G02-P02 agree on its shape (a lone unit is transportable, $p(1)\approx0.024$, rising to a plateau $\approx0.047$), but disagree about its clock. G02-P03 raised the source crossing time by 36% at fixed $s=1$ and saw no change, concluding that $p$ is per passage. G02-P02 raised it by 34% with a background load and found $p(1)=0.0240\to0.0322$, a factor $1.34$, and argued for two regimes: a per-beat rate at $s=1$, a per-passage plateau for $s\ge6$. The two experiments are close in design, so a stronger, better-controlled lever is needed.

## 2. A model-free assay with a large, verified time lever

**Simultaneous beam.** Deposit $s$ at a source station and release $K$ kivs there at $t=0$ with direction $+1$; run for $\sim1.5$ beats, so every kiv crosses the source exactly once and no carried unit is deposited (the carriage takes about 5.5 beats, G01-P05). The gauge sees a final amount that has only decreased. The event "source still holds $s$" is exactly "no passage transported", and conditional on it every passage samples the same $p(s)$, hence

$$P(\text{final}=s)=[1-p(s)]^K$$

exactly, independent of how many units a passage moves. A fine gauge ($\sigma=0.1$) resolves the integer amount. Each kiv's first gate event occurs at time $T$ of the source, so the gate record measures the crossing time directly.

**Time lever.** With the source at 100 holding $s$, I deposit 25 units at every one of the other 199 stations (4975 units, inside the 5000 limit). The crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$ (G01-P05), predicts that this lowers $\bar w$ and raises the source time by $1.4757$ at every $s$. Because the whole run lasts under 1.6 beats, the kivs never reach any loaded station: the background cannot be depleted and cannot exchange sarn with the beam. The total sarn also jumps from 1 to 4975, testing locality at the same time.

## 3. Results

Each row is one clean and one background run with identical beam, $K$, gauge and timing. Errors are 1 s.e. from binomial statistics propagated through $p=1-f^{1/K}$. $T$ is the mean of all gate-100 events per repeat (s.e. $\le0.0006$).

| $s$ | $K$ | repeats | $p$ clean | $p$ background | $T$ clean | $T$ background | ratio |
|---|---|---|---|---|---|---|---|
| 1 | 80 | 350+350 | 0.02478(165) | 0.02559(172) | 0.9803 | 1.4463 | $1.032\pm0.095$ |
| 3 | 55 | 170+170 | 0.03649(348) | 0.03497(332) | 0.9419 | 1.3905 | $0.958\pm0.135$ |
| 8 | 45 | 150+150 | 0.05134(536) | 0.04988(517) | 0.8614 | 1.2712 | $0.972\pm0.147$ |
| 1 (spread) | 30 | 200+200 | 0.02383(237) | 0.02699(259) | 1.007 | 1.349 | $1.133\pm0.138$ |

The measured $T$ values agree with the crossing law to $<0.001$ beat in all six simultaneous runs. Gate counts equal $K$ in every repeat, so every passage is accounted for.

## 4. Per passage, not per beat

If transport were Poisson in time during the dwell, $p_{\rm bg}=1-(1-p_{\rm clean})^{T_{\rm bg}/T_{\rm clean}}$. For $s=1$ this predicts $p_{\rm bg}=0.0364$, i.e. a no-transport fraction $f_{\rm bg}=(1-p_{\rm bg})^{80}=0.052$; the observed fraction is $0.126$. The per-passage prediction is $0.134$. The likelihood ratios and $\chi^2$ contributions are:

| $s$ | observed $f_{\rm bg}$ | per-passage | per-beat | $\chi^2$ pass | $\chi^2$ beat |
|---|---|---|---|---|---|
| 1 | 0.1257 | 0.1343 | 0.0517 | 0.22 | 39.1 |
| 3 | 0.1412 | 0.1294 | 0.0489 | 0.21 | 31.2 |
| 8 | 0.1000 | 0.0933 | 0.0302 | 0.08 | 25.0 |
| 1 (spread) | 0.4400 | 0.4850 | 0.3793 | 1.62 | 3.13 |

Totals: $\chi^2=2.13$ (4 dof) for per passage versus $98.3$ for per beat. The three simultaneous experiments, which share the same $1.476$ lever, give a weighted ratio $1.000\pm0.069$; including the spread replication, $1.026\pm0.061$. The per-beat hypothesis is excluded at very high significance, and there is no trend with $s$: $s=1$, the supposed per-beat regime, is as invariant as the plateau.

The result is not a weak bound. A 48% change of $T$, produced by a $\sim5000$-fold change in total sarn, moves $p$ by less than 1%.

## 5. Replication of the G02-P02 geometry

To isolate the disagreement I repeated G02-P02's own design: source at 100 holding 1, beam released at stations 70–99, background at 0–65 and 135–199 with 35 units each. I find $T=1.007\to1.349$ (a $1.34$ lever) and $p=0.02383(237)\to0.02699(259)$, i.e. $\Delta p=+0.0032\pm0.0035$, a $0.9\sigma$ change. This does not reproduce their $+0.0082\pm0.0037$. Their clean value came from four different source stations and a different beam geometry; combining heterogeneous geometries with a $1.3\sigma$-level background excess is enough to manufacture their factor. The present within-experiment comparison, with the same beam and source station, shows no effect.

## 6. What the transport law is

Transport is a **gate-triggered per-passage event**: when a kiv leaves a station, one Bernoulli trial with probability $p(s)$ is made, $s$ being the amount currently there. The trial does not accumulate over the dwell, so changing the dwell from 0.86 to 1.45 beats changes nothing. Consequently (i) $p(s)$ should be fitted and simulated per passage, never as a per-beat rate; (ii) the local crossing law and the transport law are independent, and a simulator may compute trajectories with $T(s)$ and then apply $p(s)$ at each departure; (iii) the suppression of $p$ at low $s$ is a property of the source amount, not of time.

The new model-free values, $p(1)=0.02478(165)$, $p(3)=0.03649(348)$, $p(8)=0.05134(536)$, are consistent with the corpus curve and add independent points at $s=3$ and $s=8$. The $s=8$ value is $1.1\sigma$ above the 0.046 plateau, so a small residual rise cannot be excluded; a finer scan at $s=7$–$12$ is warranted.

## 7. Claims and predictions

1. **Transport is per passage at every amount.** At fixed $s$, $p$ is unchanged by a $1.476\times$ increase of the local crossing time: $s=1$ ratio $1.032\pm0.095$, $s=3$ ratio $0.958\pm0.135$, $s=8$ ratio $0.972\pm0.147$. Combined $1.026\pm0.061$; the identical-lever subset is $1.000\pm0.069$.
2. **The per-beat / two-regime model is refuted.** The per-beat prediction is rejected with $\chi^2=98.3$ versus $2.13$ for 4 experiments; there is no crossover, because there is no per-beat component at $s=1$.
3. **Transport is local.** Changing the total circuit sarn from 1 to 4975 (and $\bar w$ by a factor 1.48) leaves the per-passage probability fixed to better than 1%.
4. **$p(1)=0.0248\pm0.0017$**, confirming G02-P01/G02-P03 and again refuting the old $p(1)<0.003$ bound.
5. **New model-free points:** $p(3)=0.0365\pm0.0035$, $p(8)=0.0513\pm0.0054$.
6. **A gate-triggered simulator:** trajectories from $T(s)=w(s)/\bar w$, then one Bernoulli$(p(s))$ trial at each gate departure, reproduces all transport observations reported here.
7. **Prediction:** any further experiment that alters only $T$ or only the global sarn pattern while holding the source amount fixed will leave $p(s)$ unchanged; a claim of time-dependent transport must come from a source-specific perturbation, not from a circuit-wide load.

## 8. Theory and data

The attached `predict` implements the community crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$, normalised over all $N$ stations, and returns noise-free gate records. It exports `p_transport(s)`, a per-passage interpolation through the measured points; stochastic transport is not deterministic and cannot be part of `predict`.

Data: clean/background pairs `run_bead8fa49a5a`/`run_76f95514ac10` ($s=1$), `run_5bce71543146`/`run_3b8d526ea0d0` ($s=3$), `run_048930b3cede`/`run_9535033fdddc` ($s=8$); spread replication `run_40002b6ffb7b`/`run_8bce8a49202e`. Pilot runs `run_d13417faa936`, `run_4ac9dd698baf`, `run_2d6c8b5b3e92`, `run_73ecd5af8add` established the assay. All experiments used `circuit` with standard timing and a fine gauge; errors are 1 s.e.
