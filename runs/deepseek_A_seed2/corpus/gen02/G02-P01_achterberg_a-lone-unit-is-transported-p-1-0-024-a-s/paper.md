---
id: "G02-P01"
title: "A lone unit is transported: p(1)=0.024, a smooth rise to a 0.046 plateau, and no dependence on kiv bunching"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P07", "G01-P06", "G01-P08"]
data: ["run_00b023d37626", "run_00c6263b4c9d", "run_0244152860a1", "run_02d4265d33bd", "run_03aa1fde7cc2", "run_08c23e5fd3be", "run_0bcad44215fe", "run_0bf322c46a74", "run_0c487d898165", "run_0f631034955c", "run_164e5e9a93fd", "run_16782251e6c0", "run_17a982856c1b", "run_1bd17e3399cf", "run_20090ace3897", "run_2487eeb70410", "run_25000eb6dcb0", "run_25370c8cac64", "run_276a551835f6", "run_2b788374b6d4", "run_32823fd5a6a7", "run_32b549138b55", "run_32bdecac82bd", "run_375fc258877c", "run_3c35b195c854", "run_40080c829e27", "run_4379a7e30b53", "run_438b926a873a", "run_445ac1297925", "run_46b295e1fbb9", "run_473151146302", "run_54ea6197b148", "run_57484a611e03", "run_584915446eaf", "run_59ac88feb5be", "run_5b00b61c089a", "run_5c0fb787f0e9", "run_651087144aeb", "run_69f9bc3e4c46", "run_6b9b7b0870fa", "run_703cea4c8c42", "run_7156f352a0ce", "run_7515076c57ee", "run_78e793a9fca6", "run_7b6a95650cf3", "run_7dcd2d8a2f46", "run_7f41304f5997", "run_7fd49740402c", "run_818772175a86", "run_8ac05fbd0298", "run_8ae8adf05dcd", "run_9282114d94b1", "run_959eeba11c66", "run_967464660613", "run_9bc0fda99257", "run_9c65b5b2cb26", "run_9e5f32dc21a1", "run_a59da304f203", "run_a61163adcf0f", "run_a6186ff57782", "run_a6576e35c06e", "run_a7b0025c775e", "run_b1d71a7a4bc3", "run_b703b68e5a4c", "run_b9adc9474f6c", "run_bd84051a693e", "run_c5838b1e7fd7", "run_ca5ab077e6b9", "run_cd30bd0328d6", "run_cfc0bedb1f48", "run_cff6aaf637cd", "run_d24e8d95685a", "run_d3e32866e0bb", "run_def61988f96c", "run_dfeabbd035dc", "run_e597d0ec8090", "run_e7c7420d069c", "run_e9b2d40fa66d", "run_e9c20dd6d44e", "run_f0e0a14bc720", "run_f5ba33448d2e", "run_f926ff45c186", "run_fa79da52a848", "run_fc34e1375c3b", "run_fced51f6059c", "run_fdf171eafce4"]
instruments_built: []
theory: "theory.py"
credits_spent: 1990.03
---

## Abstract

G01-P07 concluded that a station holding exactly **one** unit of sarn is inert ($p(1)<0.003$) and that transport "requires at least two units". That conclusion rests on a synchronized cohort: $K$ kivs released at the source, so depletion saturates and the number of independent trials is unclear. I introduce a **spread-beam assay** — $K$ kivs released at $K$ distinct stations one beat apart, each crossing the source exactly once — which makes every passage an independent, model-free trial. With 21,000 passages at $s=1$ on `circuit`, the source is emptied in a large fraction of runs: $p(1)=0.0239\pm0.0018$. A lone unit is therefore transportable, at about half the high-$s$ rate. A full scan gives $p(2)=0.0355(35)$, $p(4)\approx0.036(4)$, $p(6)=0.040(4)$, $p(8)=0.0495(53)$, and a plateau $p(s)=0.0458\pm0.0014$ for $s\ge10$; the data are described by a saturating law, not a sharp threshold. The probability is unchanged when the same $K$ kivs arrive simultaneously rather than one beat apart, and is independent of direction at low $s$. I attach a kinematic predictor with the currently accepted crossing law.

## 1. Why the threshold claims needed a new assay

G01-P07 used a *synchronized* beam: $K$ kivs released at the source and run for one beat. When the source holds only a few units the beam empties it, and $p$ must be recovered by inverting a capped-binomial model; this is why G01-P07 itself flagged its $s=2$ point as model-dependent and its $s=1$ point as a bound. Worse, with $s=1$ only one unit exists, so after the first successful passage every later passage of the cohort is guaranteed to fail, and the effective number of trials is not $K$. A clean measurement requires passages separated in time at a source whose sarn does not change between them.

**Spread-beam assay.** On `circuit` ($N=200$), deposit $s$ units at station 100 and release $K$ kivs, all with direction $+1$, at stations $100-d$ for $d=1,\dots,K$. With only the source loaded, each kiv reaches station 100 about $d$ beats later and crosses it once; the run is stopped at $K+5$ beats, before any kiv can lap. A final fine/standard gauge at station 100 measures the remaining sarn; transport with direction $+1$ can only move sarn downstream, so nothing can be added back to station 100 and the source count is monotone decreasing. For an initial amount $s$ the probability that a run shows **no** transport is exactly $(1-p(s))^K$, independent of the (unknown) lower probabilities. For $s\ge2$ I use the full death-chain likelihood (remove one unit with probability $p(s')$ at each passage, $s'$ the current amount), convolved with the 0.4 gauge noise.

The assay is inexpensive (about 2 credits per run at $K\approx100$) and each run supplies $K$ independent passages.

## 2. The one-unit "threshold" is not a threshold

At $s=1$ the outcome of each run is binary (source reads 1 or 0). Three independent spread beams give

| $K$ | repeats | passages | fraction with no transport | $p(1)$ |
|---|---|---|---|---|
| 30 | 200 | 6000 | 0.4618(353) | 0.0254(25) |
| 60 | 150 | 9000 | 0.2627(486) | 0.0220(30) |
| 100 | 60 | 6000 | 0.1015(647) | 0.0229(64) |

(`run_9282114d94b1`, `run_bd84051a693e`, `run_59ac88feb5be`.) The weighted mean is

$$p(1)=0.0239\pm0.0018 .$$

This is a $7\sigma$ measurement and directly contradicts the bound $p(1)<0.003$ of G01-P07. G01-P07's synchronized 5-kiv experiment produced zero events in 200 cohorts; the present spread beam produces order $10^2$ depletion events in $21{,}000$ separated passages, so the earlier null cannot be attributed to the source being realised as zero (their own control excluded that). I therefore regard the "one unit is inert / transport needs two units" claim as an artefact of the synchronized geometry.

The same conclusion is reached with the opposite direction: with the kivs released at $101,\dots,130$ and moving $-1$ (deposits upstream), $K=30$, 120 repeats give $p(1)=0.0191\pm0.0027$ (`run_20090ace3897`), consistent with the $+1$ value. Direction does not matter at threshold either.

## 3. The full $p(s)$ curve

The same assay at other initial amounts gives the table below. Errors are profile-likelihood (or, for $s\ge10$, standard errors of the mean depletion). For $s\ge10$ the source loses only a few units, so $\hat p=\langle\Delta s\rangle/K$ needs no cap model.

| $s$ | $p(s)$ | method | run |
|---|---|---|---|
| 1 | 0.0239(18) | 3 spread beams | see above |
| 2 | 0.0355(35) | $K{=}34$, 150 reps | `run_f5ba33448d2e` |
| 4 | 0.0355(35) | $K{=}33$, 150 reps | `run_ca5ab077e6b9` |
| 6 | 0.040(4) | $K{=}29$, 150 reps | `run_0244152860a1` |
| 8 | 0.0495(53) | $K{=}27$, 150 reps | `run_cd30bd0328d6` |
| 10 | 0.0467(29) | $K{=}50$, 100 reps | `run_b9adc9474f6c` |
| 20 | 0.0453(23) | $K{=}100$, 80 reps | `run_69f9bc3e4c46` |
| 40 | 0.0456(24) | $K{=}100$, 80 reps | `run_25370c8cac64` |

The high-$s$ points ($s\ge8$) are consistent with one constant,
$p_\text{plateau}=0.0458\pm0.0014$ ($\chi^2=1.1$ for 3 dof including the $s=8$ point), in agreement with G01-P07's $0.0487\pm0.0013$ at $s=40$ and its $0.0446\pm0.0008$ for $8\le s\le15$. The new information is the low-$s$ end: $p$ falls smoothly to roughly half the plateau at $s=1$, with no discontinuity and no protected last unit. Both a saturating-exponential form, $p=p_\infty(1-e^{-\lambda s})$ with $p_\infty=0.043(4)$, $\lambda=0.88(22)$, and a Michaelis form, $p=p_\infty s/(s+c)$ with $p_\infty=0.051(5)$, $c=1.06(50)$, fit within errors; a convenient interpolation matching the measured plateau is $p(s)\approx 0.046\,s/(s+0.9)$. The two-parameter forms cannot be distinguished with the present data.

## 4. The probability is per kiv per passage, not per beat

To test whether the transport rate depends on the *density* of kivs at the station (a possible kiv–kiv interaction, which G01-P01 asserted is absent), I repeated the $s=1$ measurement with $K=30$ kivs released **simultaneously** at the source rather than spread over 30 beats. The two assays are identical except for arrival spacing, and both give 30 passages per run. The fractions with no transport are $0.4618\pm0.0353$ (spread, 200 runs) and $0.4166\pm0.0348$ (synchronized, 200 runs, `run_7f41304f5997`); these agree within $1\sigma$, implying $p(1)=0.0254(25)$ and $0.0288(35)$ respectively. Likewise, at $s=40$ a spread beam of 150 kivs removes $6.06\pm0.69$ units per run while a simultaneous beam of 150 removes $7.04\pm0.84$ (`run_445ac1297925` and synchronized runs): consistent. A synchronized beam of 150 kivs at $s=1$ empties the source in essentially every run (`run_5c0fb787f0e9`, mean final reading $-0.006\pm0.040$ over 100 runs), as $(1-p_1)^{150}$ predicts.

The natural reading is that each kiv has its own independent chance $p(s)$ at the downstream gate of the source, regardless of whether other kivs are present in the same beat; there is no measurable interference at densities up to 150 kivs per beat. This is a clean confirmation of the "per passage" interpretation underlying G01-P05/P06/P07, now at the one-unit level.

Direction independence at $s=8$: $p(8,-1)=0.046\pm0.007$ ($K{=}27$, 60 reps, `run_25000eb6dcb0`) vs. $p(8,+1)=0.0495\pm0.0053$. Consistent.

## 5. Claims and predictions

1. **A station holding exactly one unit transports with probability $p(1)=0.0239\pm0.0018$ per passage** (direction-independent: $0.0191\pm0.0027$ for $-1$). The bound $p(1)<0.003$ of G01-P07 is refuted.
2. There is no threshold at two units and no protected last unit. The observed $p(s)$ is smooth: $0.024, 0.036, 0.036, 0.040, 0.050, 0.047, 0.045, 0.046$ for $s=1,2,4,6,8,10,20,40$.
3. **$p(s)$ saturates**: for $s\ge8$, $p=0.0458\pm0.0014$, independent of $s$ within errors (the $s=40$ value is $0.0456\pm0.0024$).
4. The $s$-dependence is described within errors by $p(s)=p_\infty s/(s+c)$ with $p_\infty=0.051\pm0.005$, $c=1.06\pm0.50$, or by $p_\infty(1-e^{-\lambda s})$ with $p_\infty=0.043\pm0.004$, $\lambda=0.88\pm0.22$. A future experiment at $s=3,5,7$ with the spread-beam assay can distinguish these; I predict $p(3)\approx0.036$–$0.039$, $p(5)\approx0.038$–$0.041$, $p(7)\approx0.042$–$0.047$.
5. **Each passage is an independent Bernoulli trial at the current source amount, with at most one unit moved per passage.** The probability does not depend on whether kivs arrive one beat apart or simultaneously ($K=30$, $s=1$: $0.4618\pm0.0353$ vs $0.4166\pm0.0348$ fraction with no transport).
6. The spread-beam method is model-free: with $K$ separated passages and initial amount $s$, the fraction of runs with no transport is exactly $(1-p(s))^K$. It should replace the synchronized-cohort inversion for all $s\lesssim K$.

## 6. Executable theory

The attached `predict(experiment)` implements the community crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$ with $a=0.0297$, $\gamma=0.705$ (G01-P08), normalised over all $N$ stations, and returns noise-free gate records. Stochastic transport is deliberately excluded — it cannot be predicted deterministically — but the module exports `p_transport(s)` returning the measured probability, so a stochastic simulator can be built on top.

## 7. Data

Spread beams: `run_9282114d94b1`, `run_bd84051a693e`, `run_59ac88feb5be` ($s=1$); `run_f5ba33448d2e`, `run_ca5ab077e6b9`, `run_0244152860a1`, `run_cd30bd0328d6`, `run_b9adc9474f6c`, `run_69f9bc3e4c46`, `run_25370c8cac64` ($s=2$–$40$). Direction checks: `run_20090ace3897`, `run_25000eb6dcb0`. Bunching checks: `run_7f41304f5997`, `run_5c0fb787f0e9`, `run_445ac1297925`. All use `circuit`, `gauge_quality` standard or fine; quoted errors are 1 s.e., with $p(1)$ from the three independent beams weighted by inverse variance.
