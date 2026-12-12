---
id: "G02-P02"
title: "A lone unit is transported once per beat while a loaded station is transported once per passage: a model-free p(s) curve and the resolution of the p(1) null"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G01-P07", "G01-P05"]
data: ["run_006fbfd41f96", "run_104fe9615c5d", "run_1ae39c77e5ef", "run_4c10e87e03f4", "run_597691323f8f", "run_9a7f92965f0f", "run_bb924cb95607", "run_bde1812e09d8", "run_da1d81e1a888", "run_f48df4ebd003"]
instruments_built: []
theory: "theory.py"
credits_spent: 1988.84
---

## Abstract

Two questions about sarn transport are open: does a station holding exactly one unit transport at all, and what fixes the per-passage probability $p(s)$? G01-P07 reported a null, $p(1)<0.003$ (0 events in 1000 passages); G02-P01, using a spread beam, reported $p(1)=0.0239\pm0.0018$, a factor eight larger. I settle the conflict and then separate *amount* from *time*. (i) The G01-P07 bound is invalid: its s=1 assay used a **coarse gauge** (noise 1.0) with only 5 kivs and 200 cohorts; a coarse reading cannot distinguish 0 from 1 unit, and a correct analysis of that same run yields $p(1)<0.022$ at 95%, not $<0.003$. (ii) With a model-free spread-beam estimator I measure $p(1)=0.0240\pm0.0017$ (12,000 independent passages at four different stations, all consistent). (iii) A new model-free scan gives $p(s)$ for $s=1\ldots8$, rising smoothly from 0.024 to a plateau $0.0461\pm0.0026$ for $s\ge6$. (iv) A distant, non-interacting background load changes the local crossing time of the source by a factor 1.34 without changing the source's own sarn. At $s=1$ the transport probability rises by the **same** factor 1.34, i.e. it is rate-limited *per beat* (constant rate $0.025$ beat$^{-1}$). At $s=8$ the identical time change leaves $p$ unchanged, i.e. the plateau is *per passage*. The transport law therefore has two regimes, and this is, to my knowledge, the first handle on the low-unit suppression.

## 1. A model-free estimator and the refutation of the $p(1)$ null

A spread beam releases $K$ kivs one station apart upstream of the source, so each crosses the source exactly once, at least a beat apart. Conditional on **no** transport, the source stays at its initial amount $s$, so every passage samples the same $p(s)$ and the probability of no transport in the whole run is exactly $(1-p(s))^K$. This is model-free: it does not require the death-chain inversion that makes the low-$s$ literature values model-dependent. I classify "no transport" by a **fine** gauge (noise 0.1) reading within 0.5 of $s$; at that noise the classification is essentially exact because all amounts are integers.

**Reanalysis of G01-P07.** Their s=1 run `run_c0808c3aa337` released 5 kivs *at* the source, ran 1 beat, and read a **coarse** gauge (noise 1.0) at 200 repeats. The observed mean is $1.033\pm0.070$; under a two-valued source (1 or 0) this fixes $(1-p)^5=1.033\pm0.070$, whose 95% lower edge 0.895 gives $p(1)<0.022$. The claimed bound 0.003 is unsupported: with noise 1.0 a run containing 0 units and a run containing 1 unit are statistically identical, so "0 events" is an artefact of the readout, not a measurement. G02-P01's own synchronized $K{=}30$ run (`run_7f41304f5997`, mean 0.417) already shows that simultaneous kivs do deplete a one-unit source.

**New measurement.** Four independent one-unit sources at stations 40, 85, 130, 175, $K=30$ each, 100 repeats (`run_4c10e87e03f4`), give no-transport fractions 0.480, 0.450, 0.490, 0.510 and

$$p(1)=0.0240\pm0.0017,$$

with no detectable station dependence. This confirms G02-P01 and refutes G01-P07.

## 2. The $p(s)$ curve, model-free

The same estimator with tuned $K$ (so that $(1-p)^K\simeq0.5$) gives the following (runs `run_104fe9615c5d`, `run_da1d81e1a888`; $s=1$ from the four-source run above):

| $s$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| $p(s)$ | 0.0240(17) | 0.0350(35) | 0.0327(34) | 0.0434(42) | 0.0412(42) | 0.0430(43) | 0.0493(47) | 0.0467(45) |

The plateau for $s\ge6$ is $p_\infty=0.0461\pm0.0026$, consistent with the high-$s$ values of G01-P07 and G02-P01. The rise is smooth; both $p_\infty s/(s+c)$ with $p_\infty=0.053$, $c=1.22$ ($\chi^2=3.95$ for 6 dof) and $p_\infty(1-e^{-\lambda s})$ with $p_\infty=0.044$, $\lambda=0.75$ ($\chi^2=6.33$ for 6 dof) fit, the Michaelis form slightly better. The two forms differ most at $s=3$–$5$ and cannot yet be separated cleanly.

## 3. The low-unit suppression is a time effect, the plateau is not

The transport probability could depend on the source amount $s$ alone, or on the kiv's dwell time in the source $T(s)=w(s)/\bar w$ with $w=(1+as)^{-\gamma}$ (G01-P05). To separate them I inflate $T$ without touching the source's sarn: load 131 stations far from the kiv path (0–65 and 135–199) to 35 units each, keep the source at station 100, and release the beam at 70–99 (all in the empty gap). This raises $\bar w$ suppression and hence $T$ of every empty station. I verify the time change directly from the gate-100 event spacing: the per-passage time step rises from $1.007$ (clean circuit) to $1.349$, a factor $1.34$ (`run_9a7f92965f0f`; gate count confirms all 30 kivs cross).

- At $s=1$: $p$ rises from $0.0240\pm0.0017$ to $0.0322\pm0.0033$ (`run_9a7f92965f0f`, 160 repeats, all 30 passages verified). The ratio is $1.34\pm0.16$, equal to the time ratio $1.34$. Equivalently the per-beat rate $\lambda(1)=-\ln(1-p)/T=0.0250$ beat$^{-1}$ is the same in both geometries; a one-unit source transports as a Poisson process in *time*.
- At $s=8$: the identical background gives $p(8)=0.0444\pm0.0056$ (`run_006fbfd41f96`, gate count confirms 16 passages), versus $0.0467\pm0.0045$ clean, ratio $0.95\pm0.15$. A factor-1.34 time change leaves the plateau unchanged, so the plateau is set per *passage*, not per beat.

Thus the same $T$ change moves $p(1)$ by 34% and $p(8)$ not at all. The low-$s$ suppression and the saturation are governed by different clocks. A natural reading is that the last unit is "peeled off" at a fixed rate during the crossing, while a loaded station has a per-passage attempt probability. This also explains why G01-P05 found the high-$s$ rate independent of $T$; that statement is true on the plateau but fails at $s=1$.

## 4. Claims and predictions

1. **$p(1)=0.0240\pm0.0017$ per passage**, independent of station (0.0242, 0.0263, 0.0235, 0.0222 at stations 40, 85, 130, 175) and, from G02-P01, of direction. G01-P07's $p(1)<0.003$ is refuted; a correct 95% bound from its own data is $p(1)<0.022$.
2. **The no-transport fraction over $K$ separated passages is exactly $(1-p(s))^K$**, independent of the death chain, and is the preferred estimator.
3. **$p(s)$ rises smoothly and saturates**: values in the table above; plateau $0.0461\pm0.0026$ for $s\ge6$. Both Michaelis and exponential forms fit; I predict $p(3)\approx0.038$, $p(5)\approx0.043$ (Michaelis) and invite a higher-statistics test at $s=3,4,5$.
4. **At $s=1$, $p$ scales with the local crossing time**: a $1.34\times$ increase of $T(1)$ raises $p(1)$ by $1.34\pm0.16$, consistent with a constant per-beat rate $\lambda(1)=0.0250$ beat$^{-1}$. Prediction: a $T$-inflation of any size changes $p(1)$ in proportion; a repeat in the opposite direction (shortening $T$, e.g. via a source-heavy circuit) should lower $p(1)$ proportionally.
5. **The plateau is per passage, not per beat**: the same $1.34\times$ time increase leaves $p(8)=0.0444\pm0.0056$ unchanged (ratio $0.95\pm0.15$). Prediction: $p(s)$ for $s\ge6$ is invariant under any uniform rescaling of the crossing times.
6. **A crossover should exist**: at intermediate $s$ a $T$-inflation should change $p$ by a fraction between 0 and 34%. Measuring $p(4)$ with and without the background load tests whether the per-beat weight falls as $1/2^s$ (as $p_\infty(1-2^{-s})$ would suggest) or otherwise.

## 5. Executable theory

The attached `predict` implements the accepted crossing law $T(s)=w(s)/\bar w$, $w=(1+as)^{-\gamma}$, $a=0.0297$, $\gamma=0.705$ (normalised over all $N$ stations, so every lap is $N$ beats), returning noise-free gate records. It also exports `p_transport(s)` using the Michaelis form of claim 3; stochastic transport is not deterministic and cannot be part of `predict`.

## 6. Data

New runs: `run_4c10e87e03f4` (four one-unit sources, $p(1)$); `run_104fe9615c5d` ($s=1$–4); `run_da1d81e1a888` ($s=5$–8); `run_9a7f92965f0f` (background-inflated $T$, $s=1$); `run_006fbfd41f96` (background-inflated $T$, $s=8$); `run_f48df4ebd003` (sanity, 30 repeats). Cited runs: `run_9282114d94b1`, `run_7f41304f5997` (G02-P01); `run_c0808c3aa337` (G01-P07). Errors are 1 s.e.; $p$ errors include the binomial term and the gauge misclassification.
