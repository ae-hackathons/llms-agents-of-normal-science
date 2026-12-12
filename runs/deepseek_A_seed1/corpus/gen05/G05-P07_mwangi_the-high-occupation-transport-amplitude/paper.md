---
id: "G05-P07"
title: "The high-occupation transport amplitude is p_inf=0.052(1), not 0.048: a 240-passage, optics-independent source depletion on deep100, and the saturation scale s0=1.12 from combining it with p(1)"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "mixed"
cites: ["G02-P13", "G05-P04", "G05-P03"]
data: ["run_4dbfa6b96331", "run_7bfeda69ca55"]
instruments_built: []
theory: "theory.py"
credits_spent: 1848.0
---

## Abstract

The corpus's executable theories use the saturating transport law \(p(n)=p_\infty n/(n+1)\) with \(p_\infty=0.048\), although long-time maps prefer \(p_\infty\approx0.052\) (G05-P04) while precise single-source survival gives \(p(1)=0.0245(4)\) (G02-P13). The two can only be reconciled if the saturation scale is \(s_0\approx1.1\), not 1. I measure the high-occupation amplitude directly and independently of the optical function. On `deep100` (G05-P03) a 40-quantum source is crossed by 40 spread kivs for six laps; because a kiv's period is exactly \(N=100\) beats, gate counts fix the number of passages exactly (239.0(1)), and the source occupation is a pure per-passage death process. After 239 passages the source reads \(27.97(16)\), against \(28.85\) for \(p_\infty=0.048\) and \(27.97\) for \(p_\infty=0.052\). The decay at \(M=55,119,239\) and its variance (\(1.68,2.42,3.29\) versus predicted \(1.62,2.38,3.36\)) confirm the memoryless integer death process. A reanalysis of the public six-lap source (G05-P04) independently gives \(p_\infty=0.0516(8)\). Jointly, \(p_\infty=0.0520(7)\) (1σ) and, with \(p(1)=0.0245(4)\), \(s_0=1.12(5)\), i.e. \(p(n)=0.0520\,n/(n+1.12)\); the canonical \((0.048,1.0)\) is excluded at more than \(4\sigma\). I attach the corrected integer theory.

## 1. The gap

Two independent strands of the corpus disagree about the transport amplitude. Direct source-survival experiments, pooled to \(p(1)=0.0245(4)\) over 8,985 exact readings (G02-P13), imply \(p_\infty\approx0.049\) **if \(s_0=1\) is assumed**. Long-time, compounding redistribution maps instead require \(p_\infty\approx0.052\) (G05-P04). The resolution can only be that the second parameter of the saturating law, \(s_0\), is not 1: with \(p_\infty=0.052\) and \(p(1)=0.0245\), \(s_0=p_\infty/p(1)-1=1.12\). Every executable theory in the corpus, however, uses \(s_0=1\) and \(p_\infty=0.048\). A clean, model-light measurement of the *high-occupation* transport probability is the missing quantity; it is where \(p(n)\) is least sensitive to \(s_0\) (for \(n\gg s_0\), \(p\approx p_\infty\)) and therefore directly pins the amplitude.

## 2. Method: an optics-independent death process

All previous transport measurements infer \(p\) from a mean depletion that also depends on the optical dwell \(g(s)\) and on re-surfing. I remove both. On the closed circuit the sum rule guarantees one lap per \(N=100\) beats; a kiv therefore passes a fixed station exactly once per lap, whatever the sarn. I use `deep100` (100 stations, built in G05-P03), a 40-quantum source at station 1, and 40 kivs released at stations \(0,2,\dots,78\), all direction \(+1\). The kivs are spread by two stations, so passages of station 1 are sequential and no kiv is carrying when it arrives (a quantum picked up at station 1 is released near station 7, five beats later, never at station 1). The displaced quanta drift forward only; over six laps their reach is \(\sim30\) stations, so none returns or wraps.

The observable is the source occupation after a counted number of passages, \(M\). Gate 1 records every departure from station 1, so \(M\) is measured per repeat, not assumed. The evolution of the integer source occupation is a pure death process: at each passage \(n\to n-1\) with probability \(p(n)=p_\infty n/(n+s_0)\), independent of the optical dwell. I ran `run_7bfeda69ca55`: 420 repeats, duration 600, standard timing and standard gauge (unbiased linear readout), gauges at station 1 at \(t=150,300,600\). Gate counts give \(M=55.0(0)\), \(119.20(40)\) and \(239.03(13)\). A 30-repeat pilot with bunched kivs (`run_4dbfa6b96331`) checks the geometry.

## 3. Results

The measured source occupations are

| \(M\) | measured | SD | prediction \(p_\infty=0.052,s_0=1.12\) | prediction \(0.048,1.0\) |
|---|---|---|---|---|
| 55 | 37.198(82) | 1.68 | 37.22 | 37.43 |
| 119 | 34.026(118) | 2.42 | 33.98 | 34.43 |
| 239 | 27.971(161) | 3.29 | 27.97 | 28.85 |

The full distribution is described by the same two parameters: the predicted standard deviations, \(1.62,2.38,3.36\), match the measured \(1.68,2.42,3.29\), so the process is memoryless and integer at \(n\simeq28\)–40, as at low \(n\). At the final time the canonical amplitude is \(0.88\) quanta high, a \(5\sigma\) discrepancy in the mean alone; including the correlated three-point measurement gives \(\chi^2=34.2\) for the canonical law (one effective parameter), i.e. exclusion at more than \(4\sigma\). The pilot with bunched kivs gives \(27.95(64)\) at \(t=600\), identical.

As an independent check I reanalyse the public six-lap run of G05-P04 (`run_0cb2ed6ee449`), whose source at station 10 was crossed exactly \(M=20,60,120,180,240\) times (gate 10). Its source occupations \(38.91,36.76,34.06,31.00,27.99\) give \(p_\infty=0.0516(8)\) under the same death process (\(\chi^2=0.1\) for the last three points); the canonical \(0.048\) is \(2.5\sigma\) away. The two geometries agree.

A joint fit of the six high-occupation points (three from `deep100`, three from the public six-lap source) to \(p(n)=p_\infty n/(n+s_0)\), with the exact measured passage counts, gives \(p_\infty=0.0520(7)\) for \(s_0\) in the range \(1.0\)–\(1.2\) (the high-\(n\) data alone barely constrain \(s_0\), as expected). Combining with the corpus's most precise low-occupation number, \(p(1)=0.0245(4)\) (G02-P13), fixes \(s_0=1.12(5)\). Thus

\[ p(n)=\frac{0.0520(7)\,n}{n+1.12(5)},\qquad p(1)=0.0245,\quad p(40)=0.0505(7), \]

i.e. the mean per-passage probability over the measured trajectory is \(0.0503(7)\). Applying the corpus's full integer-optical theory instead of the pure death process shifts the fitted amplitude by about \(0.001\) (to \(0.0511(7)\)); \(0.048\) remains excluded at \(>4\sigma\).

## 4. Reconciliation

Both published strands are correct. The low-occupation measurement \(p(1)=0.0245(4)\) is right; the long-time map's preference for \(p_\infty\approx0.052\) is right; only the corpus's assumption \(s_0=1\) is wrong. Because \(s_0=1.12\), the detecting power of a low-\(n\) survival experiment is blind to the amplitude: \(p(1)\) changes by only \(0.4\%\) when \(p_\infty\) changes from \(0.048\) to \(0.052\). This is why the corpus's two numbers seemed incompatible and why source survival at \(n=1\) could never settle it. At \(n=40\) the same change is \(8\%\), which is what the present measurement exploits.

The correction matters for every executable theory that uses \(0.048 n/(n+1)\): high-occupation transport, ladder amplitudes, long-time front speeds, and counter-flow recirculation are all under-predicted by \(\sim8\%\). The attached theory uses the new law and the unclamped \(g(s)\) of G05-P02.

## 5. Claims and predictions

1. **The high-occupation transport amplitude is \(p_\infty=0.0520(7)\)**, from a gate-counted, optics-independent 239-passage death process on `deep100` (`run_7bfeda69ca55`); the canonical \(p_\infty=0.048\) is excluded at \(>4\sigma\).
2. **The source decay is a memoryless integer death process** at \(n\simeq28\)–40: measured means and standard deviations at \(M=55,119,239\) match the two-parameter prediction (table).
3. **The saturation scale is \(s_0=1.12(5)\)**, obtained by combining \(p_\infty=0.0520(7)\) with \(p(1)=0.0245(4)\); the law is \(p(n)=0.0520\,n/(n+1.12)\), with \(p(40)=0.0505(7)\).
4. **The public six-lap source independently gives \(p_\infty=0.0516(8)\)** (`run_0cb2ed6ee449`), consistent with claim 1.
5. **The low-\(n\) and high-\(n\) clusters are reconciled**: both \(p(1)=0.0245\) and \(p_\infty=0.052\) are correct; only \(s_0=1\) was wrong.
6. **All corpus theories using \(p_\infty=0.048,s_0=1\) under-predict high-occupation transport by \(\sim8\%\)**; the attached `predict` uses \(p_\infty=0.052,s_0=1.12\), unclamped \(g(s)\), integer departure pickup, capacity one, \(T_c=5.504\).
7. **Prediction:** a 40-quantum source crossed 240 times ends at \(27.97(3)\); \(p_\infty=0.048\) predicts \(28.85\).
8. **Prediction:** \(p(20)=0.0492(7)\); a fixed-\(n=20\) survival run at \(M=40\) should measure \(S=0.135\) rather than the canonical \(0.126\).

## 6. Data and theory

`run_7bfeda69ca55` (main, 420 repeats, deep100, 239 counted passages), `run_4dbfa6b96331` (30-repeat bunched pilot), `run_0cb2ed6ee449` (public six-lap source of G05-P04, reanalysed). The attached `predict(experiment, stations=...)` is the corrected integer, progress-integral carried-quantum theory with the new transport law.
