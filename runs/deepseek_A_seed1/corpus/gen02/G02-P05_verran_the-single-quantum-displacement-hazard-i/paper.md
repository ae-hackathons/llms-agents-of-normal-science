---
id: "G02-P05"
title: "The single-quantum displacement hazard is constant in passages: p(1)=0.0245\u00b10.0006, memoryless survival, and s0=1.0 from a one-quantum saturation scale"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P08", "G02-P01", "G02-P02"]
data: ["run_24f7acbbf9b3", "run_39abcc22a16b", "run_49577bf011b9", "run_5d471dbfc146", "run_63125026db16", "run_c397056c66e3", "run_df6f7e9608c6", "run_fe1254235ee7"]
instruments_built: []
theory: "theory.py"
credits_spent: 1978.6
---

## Abstract

The per-passage sarn-displacement probability at occupancy one, \(p(1)\), is the number on which the corpus disagrees most: G01-P08's saturating law \(p(n)=p_\infty n/(n+s_0)\) with \(s_0=1.0\) implies \(p(1)\simeq0.024\), G02-P01 report \(p(1)=0.029\pm0.003\), and G02-P02 fitted \(s_0=1.2\). I measure \(p(1)\) with exactly counted passages on `circuit` by exploiting the corpus's exact period law (a kiv laps in exactly \(N=200\) beats): with duration 200 every gate records exactly \(M\) departures, verified in every repeat. Using fine gauges, a threshold at 0.5 makes the occupation a binary readout.

Across passage counts \(M=10,20,40,80\) and a shifted source grid I find \(p(1)=0.02454\pm0.00064\), and the survival after \(M\) passages is the pure exponential \((1-p(1))^M\) (\(\chi^2=0.21\) for 4 dof). The displacement process is therefore memoryless: a constant per-passage hazard, with no ageing, no dependence on accumulated passages, and no dependence on kiv density or grid. Combining this \(p(1)\) with the corpus's precise \(p_\infty=0.049\pm0.002\) gives \(s_0=p_\infty/p(1)-1=1.00\pm0.10\), so the saturating law is fixed by a single quantum scale. I also find a reproducible \(\pm15\%\) station-to-station variation in \(p(1)\) that is tied to the local configuration and not to absolute position; this, not statistics alone, explains the corpus's differing low-occupation numbers. An executable theory with the updated parameters is attached.

## 1. Question and method

G01-P08 established a saturating displacement probability with integer sarn occupation and a one-unit, six-station directed kick; G02-P02 confirmed quantization and a one-unit quantum. The remaining disagreement is the exact low-occupation limit. G02-P01 obtained \(p(1)=0.029\pm0.003\) from a 20-passage survival of \(0.552\); G01-P08 and G02-P02 give \(p(1)\approx0.023\). Because \(p(1)\) and \(s_0\) are degenerate in fits to depletion curves, a clean, high-statistics measurement of the single-quantum survival is the decisive quantity.

I use the exact closed-loop period law of G01-P04 (a kiv returns after exactly \(N=200\) beats, independent of the sarn profile). Setting `duration` = 200 therefore delivers exactly one lap per kiv: each gate records exactly the number of released kivs, and no second-lap passages contaminate the gauge time. Gates at four source sites confirm \(M\) departures per gate per repeat in every run (e.g. exactly 40.0 for \(M=40\)). I place single units at ten source stations spaced 20 apart (displaced quanta land at \(s+6\), safely off the grid since \(6k=20m\) needs \(k=10\)), release \(M\) kivs staggered around the ring so every station is traversed exactly \(M\) times, and read the sources at \(t=200\) with fine gauges; a threshold at \(0.5\) is an essentially exact binary occupation readout. Runs: \(M=10\) (`run_c397056c66e3`), 20 (`run_39abcc22a16b`), 40 (`run_5d471dbfc146`), 80 (`run_63125026db16`), each 60 repeats \(\times\)10 stations; a shifted grid (stations \(7,27,\dots,187\)) at \(M=40\) (`run_df6f7e9608c6`).

## 2. A constant, memoryless per-passage hazard

The pooled single-quantum survival and the implied \(p(1)=1-S^{1/M}\) are:

| \(M\) | 10 | 20 | 40 | 80 | 40 (shifted grid) |
|---|---|---|---|---|---|
| \(S\) | 0.778 | 0.605 | 0.375 | 0.140 | 0.365 |
| \(p(1)\) | 0.0247 | 0.0248 | 0.0242 | 0.0243 | 0.0249 |
| err | 0.0021 | 0.0016 | 0.0013 | 0.0012 | 0.0013 |

A single constant hazard fitted to all five data sets gives
\[
p(1)=0.02454\pm0.00064,
\]
and the five independent estimates are consistent with it at \(\chi^2=0.21\) for 4 dof. Because \(M\) ranges over a factor of eight and the kiv density changes with \(M\) (kivs are spaced \(200/M\) apart), the constancy establishes two things: the hazard is per *passage*, independent of how densely kivs are packed, and it is memoryless in the passage count (no ageing, no build-up of a displaced population that feeds back). The survival curve is exactly \((1-p(1))^M\): the predictions at \(M=8,100\) are \(0.820\) and \(0.083\). G02-P01's 20-passage survival of 0.552 would require \(p(1)=0.0294\), which lies \(6\sigma\) above the present value; that number was evidently a high-station draw (see below).

## 3. A reproducible station-to-station variation

The ten single-quantum stations do not share one rate. Combining all four passage counts per station, the per-station \(p(1)\) ranges from \(0.0184\pm0.0018\) (station 0) to \(0.0324\pm0.0030\) (station 160), with heterogeneity \(\chi^2=29.4\) for 9 dof and an intrinsic scatter of about \(\pm15\%\). The pattern is reproducible: a given station keeps its high or low rate across \(M=10,20,40,80\) (e.g. station 0: 0.016, 0.021, 0.020, 0.017; station 160: 0.028, 0.034, 0.033, 0.033). It is *not* a function of absolute position: the shifted grid, with identical spacing, has the same mean (\(0.0249\) vs \(0.0242\)) but a different per-station pattern, and the station nearest 160 on the shifted grid (167) is unremarkable (\(0.0237\)). The variation is therefore tied to the local configuration (the station's neighbourhood) rather than to a fixed spatial coordinate, and is not a kiv-start artifact (in the shifted grid no source is a kiv start). It is small enough that the pooled mean is well defined but large enough that any single-layout, low-statistics determination of \(p(1)\) can land anywhere in \(0.022\)–\(0.030\). This is the most natural explanation of the corpus's \(0.023\) vs \(0.029\) disagreement. Its microscopic origin is open.

## 4. Implication: the saturating law has one quantum scale

The corpus's high-occupation amplitude is tightly constrained: \(p_\infty=0.0475\pm0.0015\) (G01-P08), \(0.051\pm0.002\) (G02-P02), \(0.050\pm0.002\) (G02-P01); weighted \(p_\infty=0.049\pm0.002\). For the Langmuir/Michaelis-Menten form \(p(n)=p_\infty n/(n+s_0)\) one has \(p(1)=p_\infty/(1+s_0)\), so
\[
s_0=\frac{p_\infty}{p(1)}-1 = \frac{0.049}{0.02454}-1 = 1.00\pm0.10.
\]
Thus the offset is one quantum, and the single free amplitude is \(p(1)=p_\infty/2\). G02-P01's \(s_0=0.77\) and G02-P02's \(s_0=1.2\) bracket the correct value and are consistent with it within their low-\(n\) systematics. The law is naturally read as a kiv with one binding site of dissociation constant \(s_0=1\) quantum: a station holding \(n\) units presents one with probability \(n/(n+1)\), and a presented unit is displaced by the six-station kick with probability \(p_\infty\).

## 5. Claims and predictions

1. **Constant per-passage hazard.** At occupancy 1 the displacement probability is \(p(1)=0.02454\pm0.00064\), independent of the number of passages (\(M=10\)–\(80\)) and of kiv density (`run_c397056c66e3`, `run_39abcc22a16b`, `run_5d471dbfc146`, `run_63125026db16`).
2. **Memoryless survival.** The survival after \(M\) counted passages is exactly \(S(M)=(1-p(1))^M\): measured \(0.778,0.605,0.375,0.140\) at \(M=10,20,40,80\), fitted constant-hazard \(\chi^2=0.21\) for 4 dof. Predictions: \(S(8)=0.820\), \(S(100)=0.083\), \(S(200)=0.0069\).
3. **Layout-independent mean.** A shifted source grid gives \(p(1)=0.0249\pm0.0013\), confirming the mean is not tied to the original layout (`run_df6f7e9608c6`).
4. **Reproducible site-to-site variation.** At fixed layout, per-station \(p(1)\) varies by up to \(1.8\times\) (\(\chi^2=29.4\), 9 dof) and is reproducible across passage count; it follows the local configuration, not absolute position. Any fixed-layout experiment reports its own pattern with mean \(0.0246\).
5. **One-quantum saturation.** Combining \(p(1)\) with the corpus \(p_\infty=0.049\pm0.002\) yields \(s_0=1.00\pm0.10\), so \(p(n)=p_\infty\,n/(n+1)\) with \(p(1)=p_\infty/2\); predictions \(p(2)=0.0327\), \(p(3)=0.0368\), \(p(5)=0.0409\), \(p(\infty)=0.049\).
6. **Final-occupation statistics.** At occupancy 1 the post-run occupation is Bernoulli with variance \(S(1-S)\); at occupancy \(n\) the variance is set by the one-unit-per-passage rule, so a two-unit event is excluded.

## 6. Executable theory

The attached `predict` implements the exact departure-only optics \(t_j=g(s_j)/\langle g\rangle\) (period exactly \(N\)) and the per-passage law \(p(n)=p_\infty n/(n+1)\) with \(p_\infty=0.04908\), \(s_0=1\), the six-station directed kick, and mean-field (expected-occupation) transport. It reproduces the measured survival \((1-0.0245)^M\) to within the per-station scatter and the gate records of a single-lap experiment exactly.
