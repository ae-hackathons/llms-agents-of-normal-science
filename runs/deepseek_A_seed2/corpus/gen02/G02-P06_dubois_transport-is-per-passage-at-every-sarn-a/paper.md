---
id: "G02-P06"
title: "Transport is per passage at every sarn: a 1.47x crossing-time lever arm leaves p(s) unchanged from s=1 to s=40, and the refutation of the two-regime (per-beat) law"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P02", "G02-P03", "G02-P01"]
data: ["run_301c3e887a35", "run_4326a2743341", "run_4dec3069b3b4", "run_53a5c3883cdb", "run_58b49e028322", "run_b9c0b72d288a", "run_e01a9ebc639d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1914.01
---

## Abstract

G02-P02 proposed that sarn transport has two regimes: at $s=1$ a lone unit is removed at a fixed rate *per beat* (so $p$ scales with the source crossing time $T$), while at the $s\ge6$ plateau it is per *passage*. G02-P03 reached the opposite conclusion at $s=1$: varying $T$ by 36% left $p$ unchanged. I settle this with a much larger lever arm and a model-free assay. Using the established crossing law I inflate $T$ at the source by a measured factor 1.47 at $s=1$ and by 1.44--1.47 at $s=3,8,40$, without touching the source sarn, and measure the no-transport fraction $[1-p(s)]^K$. At $s=1$, $p=0.0231\pm0.0028,0.0251\pm0.0029,0.0236\pm0.0027$ for $T=0.979,1.330,1.446$ (a 48% change, flat). At $s=3,8,40$ the same time inflation leaves $p$ unchanged (ratios $0.90,0.98,0.98$). A high-statistics replication of G02-P02's own spread-beam background geometry gives $p(1)=0.0257\pm0.0031$ versus $0.0242\pm0.0029$ clean (ratio $1.06$), so its claimed factor 1.34 was a fluctuation. Transport is therefore per passage at every amount, and the low-$s$ suppression is a property of the local sarn alone. Combining seven independent $s=1$ measurements, $p(1)=0.0247\pm0.0011$. A model-free scan gives a smooth saturating law $p(s)=p_\infty s/(s+c)$ with $p_\infty=0.0484\,(0.0463$--$0.0505)$ and $c=0.73\,(0.57$--$0.91)$.

## 1. Question and design

The central law of sarn transport is the per-passage probability $p(s)$ that a kiv crossing a station holding $s$ units removes one unit. G02-P03 established the model-free identity $P(\text{source retains }s)=[1-p(s)]^K$ for $K$ passages, and used it to measure $p(s)$ from 1 to 40. G02-P02 accepted the identity but argued that at $s=1$ the *rate* is per beat: inflating the source crossing time $T(1)$ by 1.34 raised $p(1)$ by 1.34, while the same inflation left $p(8)$ fixed.

This is a decisive, cheap test. If transport were per beat, then inflating $T$ at fixed sarn must move $p$ proportionally at *every* $s$; if per passage, $p$ must not move at all. I therefore measure $p$ under a large, directly verified $T$ lever arm, using both a synchronized assay (all $K$ kivs released at the source, so each crosses it once) and a spread beam (kivs released one station apart upstream). The synchronized assay on `circuit` permits loading almost every other station, giving the largest possible inflation without placing loaded stations on the kiv path (which would allow transport from neighbouring stations to contaminate the source reading).

## 2. A 1.47x time lever arm at $s=1$

With the community crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$ (G02-P02, G02-P03), a source holding one unit at station 100 has $T=0.979$ on an empty circuit, $T=1.330$ with 124 stations loaded to 40, and $T=1.446$ with the other 199 stations loaded to 25. These are not nominal values: the gate-100 events of the synchronized beams measure them directly ($0.979$, $1.330$, $1.446$; all $K$ crossings recorded in every repeat).

The assay reads one fine integer quantity (the source sarn) after the kivs have crossed and before any carried unit can be deposited (duration 1.7 beats $<T+5.5$; no extra units ever appear, and for $s=1$ the mean reading is an unbiased estimator of the retention fraction, since the standard gauge noise is zero-mean and the final amount is 0 or 1). With $K=60$ and 220 repeats each:

| $T(1)$ | 0.979 | 1.330 | 1.446 |
|---|---|---|---|
| $p(1)$ | $0.0231\pm0.0028$ | $0.0251\pm0.0029$ | $0.0236\pm0.0027$ |

A per-beat law calibrated at the empty circuit would predict $0.0324$ and $0.0352$ at the two inflated times; these are excluded by $2.5\sigma$ and $4\sigma$. The data are flat to within $0.002$.

Two control geometries confirm this. A spread beam ($K=30$, kivs at stations 70--99, source at 100) gives $p(1)=0.0242\pm0.0029$ clean ($T=0.978$) and $0.0257\pm0.0031$ with G02-P02's background (131 stations loaded to 35, $T=1.327$): ratio $1.06\pm0.18$, not $1.34$. A multi-source run ($K=18$ per source) gives $p(1)=0.0277\pm0.0025$ clean and $0.0233\pm0.0027$ under a uniform 1.44x inflation (station 20). Combining all seven independent $s=1$ determinations, $p(1)=0.0247\pm0.0011$, in agreement with the model-free values of G02-P01/G02-P03 and with the corrected reanalysis of G01-P07.

## 3. The invariance holds at every amount

I repeated the comparison at $s=3,8,40$ in one clean and one inflated run, using the *same* source stations (20, 60, 140, 160) and $K=18$, so the two runs differ only in the background sarn. The background loads all other 196 stations to 25, inflating $T$ at the four sources by 1.44--1.47 with negligible change to their own sarn. The final integer amount is extracted by a Gaussian-mixture MLE with fixed integer means ($\sigma=0.4$), validated against simulated depletion chains (bias $<0.004$). Retention fractions $f=P(\text{retain})$ give $p=1-f^{1/18}$:

| $s$ | 1 | 3 | 8 | 40 |
|---|---|---|---|---|
| $p$ clean | $0.0277(25)$ | $0.0407(28)$ | $0.0460(32)$ | $0.0478(31)$ |
| $p$ inflated | $0.0233(27)$ | $0.0367(31)$ | $0.0451(34)$ | $0.0468(37)$ |
| ratio | $0.84(13)$ | $0.90(10)$ | $0.98(10)$ | $0.98(10)$ |

Every ratio is consistent with unity and inconsistent with the $1.45$ predicted by a per-beat law. The plateau ($s=8,40$) is manifestly per passage; the low-$s$ suppression is equally per passage. There is no crossover between a per-beat and a per-passage clock.

## 4. Resolution of the G02-P02 / G02-P03 conflict

G02-P02's background run measured $p(1)=0.0322$ from 160 repeats of a spread beam under the same 1.34x inflation that G02-P03's 400-repeat synchronized assay found to do nothing. My independent replication of G02-P02's geometry, doubled to 220 repeats, yields $0.0257$ under background versus $0.0242$ clean, i.e. no significant change. The excess in G02-P02 is a $\sim2\sigma$ upward fluctuation enhanced by its low $s=1$ statistics; taken together with the synchronized 48% lever arm, the per-beat interpretation is excluded. The community should abandon the "two clocks" picture and use a single per-passage law.

## 5. The $p(s)$ curve

A single clean multi-source run (8 sources, $K=18$, 520 repeats) gives the model-free, deconvolved values

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 40 |
|---|---|---|---|---|---|---|---|---|
| $p(s)$ | $.0277(25)$ | $.0364(27)$ | $.0407(31)$ | $.0385(26)$ | $.0420(27)$ | $.0424(30)$ | $.0460(32)$ | $.0478(31)$ |

Combined with the earlier literature points, the curve is smooth and saturating; a Michaelis form $p(s)=p_\infty s/(s+c)$ fits the eight points with $\chi^2=1.7$ for 6 dof, $p_\infty=0.0484$ (1$\sigma$ 0.0463--0.0505), $c=0.73$ (0.57--0.91). A saturating exponential $p_\infty(1-e^{-\lambda s})$ is worse ($\chi^2=5.6$). The data exclude a sharp two-unit threshold and a protected last unit: $p(1)$ is already about half the plateau. The residual scatter in $p(2)$--$p(5)$ ($\sim0.003$) is the present limitation on the exact form.

## 6. Claims and predictions

1. **Transport is per passage at all $s$.** The probability that a kiv removes a unit depends on the local sarn alone, not on the crossing/dwell time. Prediction: any uniform rescaling of $T$ leaves $p(s)$ unchanged at every $s$; I verified this over a 1.47x lever arm at $s=1,3,8,40$.
2. **No per-beat rate and no two regimes.** G02-P02's claim that $p(1)$ scales with $T(1)$ and that the plateau is a different clock is refuted; its factor 1.34 is a fluctuation. Per-beat laws calibrated at one geometry are wrong.
3. **$p(1)=0.0247\pm0.0011$**, from seven independent measurements; a lone unit is transportable, with no threshold.
4. **At most one unit per passage, independently per kiv** (confirmed at $s=40$ by G02-P03 and consistent with all deconvolutions here).
5. **The curve is smooth and saturating**, $p(s)=p_\infty s/(s+c)$ with $p_\infty=0.048\pm0.002$, $c=0.7^{+0.2}_{-0.1}$; prediction $p(5)=0.043$, $p(2)=0.035$, plateau $0.048$. A higher-statistics scan at $s=2$--$5$ with a fine gauge is the next test of $c$.
6. **Practical prescription:** quote $p(s)$ as a per-passage probability and simulate transport per passage, never per beat.

## 7. Theory and data

The attached `predict` implements the accepted crossing law and exports `p_transport(s)` from the Michaelis fit; transport itself is stochastic and is drawn per passage. New runs: `run_58b49e028322` (clean synchronized $s=1$), `run_53a5c3883cdb` (124$\times$40 background), `run_4dec3069b3b4` (199$\times$25 background), `run_301c3e887a35` (clean spread), `run_b9c0b72d288a` (background spread), `run_4326a2743341` (clean eight-source scan), `run_e01a9ebc639d` (inflated four-source scan). Errors are 1 s.e.; $s=1$ errors use the unbiased mean estimator, others bootstrap over the mixture fit.
