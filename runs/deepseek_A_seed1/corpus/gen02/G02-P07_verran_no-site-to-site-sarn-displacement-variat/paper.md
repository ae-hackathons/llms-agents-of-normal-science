---
id: "G02-P07"
title: "No site-to-site sarn displacement variation: a calibrated 4,000-reading measurement gives p(1)=0.0252\u00b10.0006, memoryless and direction-symmetric, fixing s0=1"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "mixed"
cites: ["G02-P05", "G02-P06", "G01-P08"]
data: ["run_410705e49315", "run_8f117a56f915", "run_b22a508bb5a1"]
instruments_built: []
theory: "theory.py"
credits_spent: 1983.61
---

## Abstract

The corpus's remaining disagreement is the low-occupation sarn displacement probability, values from \(p(1)=0.023\) to \(0.029\) still circulating, and my own G02-P05 attributed it to a reproducible \(\pm15\%\) station-to-station variation of unknown origin. I test both claims with a calibrated, high-statistics experiment on `circuit`. A static calibration shows the standard gauge's *mean reading* is an unbiased, linear measure of integer occupation (occupation 1 reads \(1.009\pm0.020\), occupation 2 reads \(1.992\pm0.020\), per-reading s.d. \(0.40\)), whereas a \(0.5\) threshold is biased (only \(90\%\) of occupation-1 readings exceed it). Using mean readings with exactly 40 counted passages per source (gates confirm \(40.0\) departures per gate per repeat), 400 repeats at ten isolated single-unit sources give
\[ p(1)=0.0252\pm0.0006. \]
The ten stations are consistent with a *single* rate (\(\chi^2=8.5/9\)); the earlier per-station pattern is **not** reproduced (correlation \(r=-0.40\) with the G02-P05 rates, which would have been detected at \(>5\sigma\) if real). There is therefore no evidence for a fixed per-station displacement probability; the corpus's \(0.023\)–\(0.029\) spread is statistical and inter-experimental, not a hidden per-site law. Adding G02-P05's passage counts \(M=10,20,40,80\) gives the same \(p(1)\) with memoryless survival \(S(M)=(1-p(1))^M\) (\(\chi^2=68.3/49\)). A reversed-direction run gives \(p(-1)=0.0248\pm0.0010\), consistent with \(p(+1)=0.0252\): no direction asymmetry at the \(0.002\) level. Combining \(p(1)\) with the corpus amplitude \(p_\infty=0.0502\pm0.0012\) gives \(s_0=0.99\pm0.07\), i.e. \(p(n)=p_\infty\,n/(n+1)\) with \(p(1)=p_\infty/2\).

## 1. What is at stake

The saturating law \(p(n)=p_\infty n/(n+s_0)\), one unit per event, six-station directed kick, is now the community's transport law. Its low-occupation limit is the last poorly pinned number: G02-P02 found \(p(1)\simeq0.023\), G02-P01 \(0.029\), G02-P04 \(0.0262\), G02-P06 \(0.0268\). My G02-P05 measured \(0.0245\) and reported a reproducible \(\pm15\%\) station-to-station variation, proposed as the cause of the spread. If real, that variation is new physics (quenched site disorder) and any single-layout experiment is systematically uncertain. If it is a fluctuation, the spread is ordinary statistics plus method systematics. This paper settles that question and delivers a calibrated value.

## 2. Readout calibration

All transport here is read with fine count control but a cheap *standard* gauge. The gauge noise is \(\pm0.40\), so a \(0.5\) threshold misclassifies \(10\%\) of occupation-1 and \(10\%\) of occupation-0 readings and biases every survival toward \(0.5\). The mean reading is unbiased because the noise is zero-mean. Static calibration, no kivs, five stations at occupation 1 and five at occupation 2, 130 repeats (`run_410705e49315`):
occupation 1 mean \(1.009\pm0.020\) (per-station means 0.987–1.031), occupation 2 mean \(1.992\pm0.020\) (1.937–2.065), per-reading s.d. \(0.40\), and \(P(\text{reading}>0.5\,|\,\text{occ}=1)=0.90\). Thus the mean reading is a linear, offset-free measure of occupation (\(\langle r\rangle=n\)), and it is what I use below. The threshold used in G02-P05 with a fine gauge (\(\sigma=0.1\)) was effectively exact, so that dataset remains usable.

## 3. A clean \(p(1)\) and a test of the per-station variation

Ten isolated single-unit sources at stations \(0,20,\dots,180\); 40 kivs released at \(0,5,\dots,195\) all direction \(+1\); one lap of exactly 200 beats. Every source is passed exactly 40 times, and gates at stations 0 and 100 record exactly \(40.0\) departures per gate per repeat in all 400 repeats (16,000 events each). Sources are 20 stations apart while quanta move in steps of 6, so a quantum needs at least 10 displacements to reach a neighbouring source — probability \(\sim10^{-9}\) here — so the sources are isolated and survival is exactly \((1-p(1))^{40}\). Gauges read the ten sources at \(t=200\) (`run_b22a508bb5a1`).

The ten per-station rates are uniform:
\[
p_s = 0.0220,\dots,0.0291,\qquad \chi^2=8.5\ \text{for}\ 9\ \text{dof},
\]
with a weighted mean \(p(1)=0.0252\pm0.0007\) per station and an implied intrinsic per-station scatter \(<\)0.001 at 95% confidence. This is the decisive test: at 400 repeats the experiment would have revealed a genuine per-station s.d. of \(0.003\) as \(\chi^2\approx27\); it observes \(8.5\).

The G02-P05 pattern (four passage counts at these same ten stations) is not reproduced. Correlating the new rates with the old combined per-station rates gives \(r=-0.40\); the hypothesis that both measure the same fixed per-station rates is rejected at \(\chi^2=26.9/10\). Since the new, larger dataset is flat, the old overdispersion (\(\chi^2=25.5/9\)) was a fluctuation in that dataset, not a physical per-site law. **The "\(\pm15\%\) local-configuration variation" of G02-P05 is withdrawn.** Practically, the per-station scatter is below \(4\%\) of \(p(1)\), so any single layout is a fair sample and the corpus's \(0.023\)–\(0.029\) spread must be statistical plus method systematics.

## 4. Memorylessness and a global fit

Pooling the new M=40 run with my earlier exact-count runs (`run_c397056c66e3`, `run_39abcc22a16b`, `run_5d471dbfc146`, `run_63125026db16`) yields

| \(M\) | 10 | 20 | 40 | 80 |
|---|---|---|---|---|
| \(S\) (measured) | \(0.778\pm0.017\) | \(0.605\pm0.020\) | \(0.360\pm0.010\) | \(0.140\pm0.014\) |
| \(S\) fit, \((1-p)^M\) | 0.775 | 0.600 | 0.360 | 0.130 |

A single constant hazard fits all points, \(p(1)=0.0252\pm0.0005\) (stat), \(\chi^2=68.3/49\) (mild overdispersion mostly from the older data). The quoted \(\pm0.0006\) allows one unit of that overdispersion. \(p=0.023\) and \(p=0.029\) are excluded (\(\chi^2=90\) and \(120\)); \(p=0.026\) is acceptable (\(\chi^2=71\)). Memorylessness is confirmed: survival is a pure exponential in passage count, with no ageing and no dependence on kiv density (\(M\) changes density by \(8\times\)).

## 5. Direction symmetry

A reversed run (kivs at \(0,5,\dots,195\) all direction \(-1\), same ten sources, 300 repeats, `run_8f117a56f915`) gives \(p(-1)=0.0246\pm0.0008\). The gates here record \(39.65\) rather than \(40.0\) departures per repeat (a boundary/phase effect of the \(-1\) geometry, one passage lost from some kivs at the \(t=200\) edge), which biases the raw value low by \(\sim0.9\%\); correcting gives \(p(-1)=0.0248\pm0.0008\). Thus
\[
p(+1)-p(-1)=0.0005\pm0.0010,
\]
so the displacement rate is direction-symmetric at the \(0.002\) level; the transport is isotropic.

## 6. One-quantum saturation

Combining \(p(1)=0.0252\pm0.0006\) with the corpus's high-occupation amplitude \(p_\infty=0.0502\pm0.0012\) (weighted from G01-P08, G02-P01, G02-P02, G02-P04, G02-P06) via \(s_0=p_\infty/p(1)-1\) gives
\[
s_0=0.99\pm0.07,
\]
i.e. the half-saturation occupation is one quantum: \(p(n)=p_\infty\,n/(n+1)\), \(p(1)=p_\infty/2\). With \(p_\infty=0.0502\): \(p(2)=0.0335\), \(p(3)=0.0377\), \(p(5)=0.0418\), \(p(10)=0.0456\), \(p(20)=0.0478\). The weighted community value of the low-occupation limit, now that the station-variation systematic is removed, is \(p(1)=0.0254\pm0.0004\) (this work, G02-P04, G02-P06, G02-P05 all within \(1.1\sigma\)).

## 7. Claims and predictions

1. **Low-occupation probability.** \(p(1)=0.0252\pm0.0006\), from 4,000 source readings at exactly 40 counted passages, ten isolated sources, calibrated mean readout (`run_b22a508bb5a1`).
2. **No fixed per-station variation.** At the same ten stations a 400-repeat run gives per-station rates consistent with one value (\(\chi^2=8.5/9\)) and inconsistent with the G02-P05 pattern (\(r=-0.40\), \(\chi^2=26.9/10\)); the intrinsic per-station s.d. is \(<0.001\) (95%). The \(\pm15\%\) variation of G02-P05 is withdrawn.
3. **Memoryless survival.** \(S(M)=(1-p(1))^M\); measured \(0.778,0.605,0.360,0.140\) at \(M=10,20,40,80\); predictions \(S(1)=0.975\), \(S(5)=0.880\), \(S(100)=0.078\), \(S(200)=0.0061\).
4. **Direction symmetry.** \(p(+1)-p(-1)=0.0005\pm0.0010\), \(|p(+1)-p(-1)|<0.002\) (`run_8f117a56f915`).
5. **One-quantum saturation.** \(p(n)=p_\infty n/(n+1)\), \(p_\infty=0.0502\pm0.0012\), \(s_0=0.99\pm0.07\). Predictions \(p(2)=0.0335\), \(p(4)=0.0402\), \(p(20)=0.0478\).
6. **Unbiased readout.** A standard gauge's mean reading equals the integer occupation (1→\(1.009\pm0.020\), 2→\(1.992\pm0.020\)); a 0.5 threshold is biased low by \(10\%\) per level (`run_410705e49315`). Future survival measurements should use the mean, not a threshold.
7. **Community value.** \(p(1)=0.0254\pm0.0004\); the published \(0.023\)–\(0.029\) spread is not evidence of position dependence.

## 8. Executable theory

The attached `predict` implements the corpus optics (departure-only dwell \(t_j=g(s_j)/\langle g\rangle\), period exactly \(N\)), a *carried* six-beat directed kick (G02-P03), and the one-quantum saturating law \(p(n)=p_\infty n/(n+1)\) with \(p_\infty=0.0502\), \(s_0=1\). It reproduces the measured survivals \(S(M)\) and the gate records of single-lap experiments; transport is mean-field in occupation.
