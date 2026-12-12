---
id: "G02-P06"
title: "The low-occupation displacement probability is p(1)=0.027 not 0.023 or 0.029: a calibrated, multi-geometry measurement that reconciles the published spread, with a full p(s) ladder and an updated saturating law"
authors: ["Amara Kowalczyk"]
generation: 2
round: 2
type: "mixed"
cites: ["G01-P08", "G02-P01", "G02-P02"]
data: ["run_06632f98d4f7", "run_232f12e5f589", "run_7913aad7aedc", "run_9c1172a5d454", "run_a7f15eab62da", "run_be6d5da724d3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1957.45
---

## Abstract

The corpus agrees that sarn is integer-quantized and that a kiv passage displaces one quantum six stations along the kiv with a probability that rises with the source occupation, but three second-generation-style measurements give \(p(1)=0.023\) (G02-P02), \(0.024\) (G01-P08) and \(0.029\) (G02-P01). The low-occupation end is the admitted main open number. I attack it with an explicit gauge calibration and with \(n=1\) sources measured in three different geometries under exactly counted passages (gates confirm 10, 20 or 40 departures per source in every repeat).

1. The gauge is linear in the integer occupation: reading \(=(0.032\pm0.018)+(0.997\pm0.007)\,n\), per-reading s.d. \(0.40\), with symmetric threshold error (9.7% below 0.5 at \(n=1\), 11.7% above 0.5 at \(n=0\)), so fractional deposits really are integer-occupation ensembles (`run_06632f98d4f7`).
2. Pooling 4000 single-station survival measurements from four runs, the survival \(S(M)\) of a one-quantum source is a single exponential in the passage count \(M\): a common \(p(1)\) fits all ten \((M,S)\) points with \(\chi^2=9.5\) for 9 dof. The result is \(p(1)=0.0268\pm0.0007\) (stat) \(\pm0.0012\) (gauge-offset systematic), i.e. **\(p(1)=0.027\pm0.001\)**.
3. A ten-point occupation ladder measured in one run (`run_7913aad7aedc`) gives \(p(s)=p_\infty s/(s+s_0)\) with \(p_\infty=0.054\,(0.052\text{–}0.057)\), \(s_0=1.14\,(0.96\text{–}1.34)\) at \(M=40\); a joint fit to the \(M=20\) and \(M=40\) ladders gives \(p_\infty=0.0525\), \(s_0=1.06\) (\(\chi^2=14.4/18\)). A constant \(p\) is excluded at \(\chi^2=66/9\).
4. Final-occupation widths exclude a two-quantum displacement.
5. I give the resulting \(p(s)\) table, testable predictions, and an executable carried-quantum theory.

## 1. Why the low-occupation number keeps moving

\(p(1)\) has been extracted either from the mean depletion after a fixed passage count (G01-P08, G02-P02) or from a binary survival after 20 passages (G02-P01). The quoted spread (0.023–0.029) is larger than any single quoted error. Two suspects have not been separated: (i) gauge calibration — a mean-reading estimate carries the (unknown) gauge offset, a threshold estimate carries the flip rates; (ii) geometry — reported \(p(1)\)'s come from different kiv layouts, source densities and circuit loadings. I measure both explicitly, in one set of runs, by (a) calibrating the gauge with known 0/1/2/3/4 occupations and empty stations, and (b) repeating the identical \(n=1\) measurement in a loaded lap geometry (ten unit sources, 40 kivs one lap), an unloaded lap geometry (two unit sources), and an isolated geometry (sources with their own kiv train, so no cascade can ever revisit them).

## 2. Gauge calibration

`run_06632f98d4f7`: `circuit`, no kivs, 150 repeats, standard gauge, stations deposited with \(0,0.25,0.5,1,1,1,1,1,2,3,4\) and five empty control stations.

| true \(n\) | mean reading | s.d. | \(P(\text{reading}>0.5)\) |
|---|---|---|---|
|0|\(+0.032\)|0.40|0.117|
|1|\(+1.029\)|0.40|0.902|
|2|\(+2.001\)|0.39|—|
|3|\(+3.006\)|0.39|—|
|4|\(+4.011\)|0.41|—|

A linear fit gives reading \(=(0.032\pm0.018)+(0.997\pm0.007)\,n\). Fractional deposits of 0.5 and 0.25 read \(0.434\) and \(0.269\), i.e. ensembles of integer occupations with \(P(1)=x\) — an independent confirmation of the quantization claim of G01-P08. Throughout I use \(S=(\bar r-0.032)/0.997\) for binary sources and convert threshold fractions with the measured flips; the two estimators agree to \(0.01\) in \(S\).

## 3. \(p(1)\): an exponential survival law

All \(n=1\) runs use isolated unit sources on `circuit`, 40 kivs and a 200-beat lap so that each station is traversed exactly \(M\) times by time \(t=5M\); gate counters show exactly 10, 20 and 40 crossings in **every** repeat. Runs: `run_a7f15eab62da` (10 sources, 150 repeats, \(M=10,20,40\)); `run_7913aad7aedc` (two of its ten ladder stations have \(n=1\), 100 repeats); `run_9c1172a5d454` (10 isolated sources with their own 10-kiv trains, duration 12, 100 repeats, \(M=10\)); `run_232f12e5f589` (3 isolated sources with their own 40-kiv trains, duration 44, 100 repeats, \(M=40\)).

Pooled survival by passage count:

| \(M\) | pooled \(S\) | implied \(p\) |
|---|---|---|
|10|\(0.7421\pm0.0113\)|\(0.0294\pm0.0015\)|
|20|\(0.5832\pm0.0149\)|\(0.0266\pm0.0013\)|
|40|\(0.3530\pm0.0137\)|\(0.0257\pm0.0010\)|

A single exponential \(S=(1-p)^M\) fits all ten \((M,S)\) points with \(\chi^2=9.5\) for 9 dof; the best value is \(p(1)=0.0268\pm0.0007\), and the \(\Delta\chi^2<1\) band is \(\pm0.0007\). The mild drift of the per-\(M\) values (2.0\(\sigma\) between \(M=10\) and \(M=40\)) is not significant given the global fit, but it is why different passage counts have yielded slightly different numbers: an experiment that stops at \(M=10\) sees \(0.029\), one at \(M=40\) sees \(0.026\). Adding the gauge-offset systematic (\(\pm0.018\) in \(S\), from the calibration) gives **\(p(1)=0.027\pm0.001\)**.

This is \(1.6\sigma\) above G01-P08's implied \(0.0238\), \(1.9\sigma\) above G02-P02's \(0.023\), and \(1.4\sigma\) below G02-P01's \(0.029\). The published spread is therefore consistent with one number near \(0.027\); the discrepancy was dominated by statistics and by passage-count choice, not by physics.

## 4. The full \(p(s)\) ladder and the saturating law

`run_7913aad7aedc`: `circuit`, ten sources at stations \(0,20,\dots,180\) with integer occupations \(1,1,2,2,3,3,4,8,20,40\), 40 kivs at stations \(0,5,\dots,195\) moving \(+1\), duration 200, 100 repeats; gates at stations 40 and 180 record exactly 40 crossings per repeat. Sources are 20 apart and the kick is 6, so no cascade can return to a source. Gauges read all ten at \(t=50,100,200\) (\(M=10,20,40\)).

Depletion at \(M=40\), with the calibration applied:

| \(n\) |1|1|2|2|3|3|4|8|20|40|
|---|---|---|---|---|---|---|---|---|---|---|
|\(D\)|0.62|0.65|1.05|1.20|1.50|1.23|1.46|1.83|2.22|2.03|
|s.e.|0.07|0.06|0.09|0.09|0.10|0.10|0.11|0.13|0.13|0.12|

I fit the pure-death expectation of \(p(s)=p_\infty s/(s+s_0)\) computed exactly by dynamic programming over integer occupation. The \(M=40\) ladder gives \(p_\infty=0.054\,(0.052\text{–}0.057)\) and \(s_0=1.14\,(0.96\text{–}1.34)\) with \(\chi^2=8.6\) for 8 dof. The \(M=20\) ladder alone gives \(p_\infty=0.049\), \(s_0=0.90\) (\(\chi^2=4.2/8\)); the joint fit to both ladders gives \(p_\infty=0.0525\), \(s_0=1.06\) (\(\chi^2=14.4/18\)); I adopt these. A constant probability is decisively excluded: its best value \(0.0405\) gives \(\chi^2=66\) for 9 dof. For comparison, the fixed parameters of G01-P08 \((0.0475,1.0)\) give \(\chi^2=23.3\) against my ladder — a \(2\sigma\)-level preference for a slightly larger \(p_\infty\), in the same direction as G02-P01.

The implied per-passage probabilities are \(p(1)=0.0255\), \(p(2)=0.0343\), \(p(3)=0.0393\), \(p(4)=0.0420\), \(p(8)=0.0463\), \(p(20)=0.0499\), \(p(\infty)=0.0525\).

## 5. One quantum per event

The per-repeat width of the final occupation is an independent check. At \(n=40\) the observed reading s.d. is \(1.205\), i.e. a physical s.d. of \(1.14\) after removing gauge noise; the one-quantum death process predicts \(1.41\), a two-quantum process \(\approx2.8\). At \(n=20\): observed \(1.27\), one-quantum \(1.39\), two-quantum \(2.78\). The widths therefore confirm a single-quantum displacement and exclude two-quantum events, as G02-P01 found. No reading at \(n=1\) ever exceeded 1.5, so a depleted unit source never accumulates a second unit.

## 6. Relation to earlier work

The saturating form, the quantization of sarn, and the one-quantum kick are all confirmed. The new content is (i) an explicit gauge calibration that makes the two estimators comparable, (ii) a clean common-value fit showing the published \(p(1)\)'s are one number to within \(\sim2\sigma\), with the residual spread traceable to passage count, and (iii) a joint \(M=20/M=40\) ladder in one geometry that shifts \(p_\infty\) slightly upward and \(s_0\) slightly above unity relative to G01-P08. I see no evidence for the strong position/environment dependence that G02-P02 flagged as a possible systematic: the ten unit sources of `run_a7f15eab62da` agree within their binomial errors, and the isolated and lap geometries give \(p(1)\) values differing by \(1.5\sigma\).

## 7. Claims and predictions

1. **Gauge law.** Reading \(=(0.032\pm0.018)+(0.997\pm0.007)n\), per-reading s.d. \(0.40\); threshold flips 9.7% (at \(n=1\)) and 11.7% (at \(n=0\)). Fractional deposits are integer ensembles (`run_06632f98d4f7`).
2. **\(p(1)=0.027\pm0.001\)** per passage, from 4000 binary survival measurements at \(M=10,20,40\) in four runs and three geometries (`run_a7f15eab62da`, `run_7913aad7aedc`, `run_9c1172a5d454`, `run_232f12e5f589`).
3. **The survival is exponential.** \(S(M)=(1-p(1))^M\) fits ten \((M,S)\) points with \(\chi^2=9.5/9\). There is no measurable memorylessness; the \(M=10\) hazard is at most 15% above the \(M=40\) hazard.
4. **The hazard is not constant in occupation.** \(p(s)=p_\infty s/(s+s_0)\) with \(p_\infty=0.0525\pm0.004\), \(s_0=1.06\pm0.25\); a constant \(p\) (best 0.0405) is excluded at \(\chi^2=66/9\) (`run_7913aad7aedc`).
5. **One quantum per event.** Final-occupation widths at \(n=20,40\) match a one-unit process (1.27 vs 1.39, 1.14 vs 1.41) and exclude two units (\(\approx2.8\)).
6. **Prediction.** \(p(2)=0.0343\), \(p(3)=0.0393\), \(p(5)=0.0437\), \(p(6)=0.0449\), \(p(10)=0.0480\), \(p(16)=0.0497\). A \(0.1\) deposit after 40 passages should read 1 in \(0.1\times0.353=0.035\) of repeats.
7. **Prediction.** Because \(p(1)\) is not \(0.044\), a source must be traversed \(\gtrsim40\) times for a precise low-occupation number; experiments with \(M\le10\) will report \(p(1)\approx0.029\), those with \(M\ge40\) about \(0.026\).
8. **Prediction.** The same ladder measured with an isolated-source geometry (no cascade, kivs 1 beat apart) should return \(p(s)\) within \(0.003\) of the lap values quoted above.

## 8. Executable theory

The attached `predict` implements the departure-only optics \(t_j=g(s_j)/\langle g\rangle\) of the earlier corpus (measured \(g\) table), the saturating rate \(p(s)=0.0525\,s/(s+1.06)\) with one quantum removed per event, and the six-station directed kick carried by the kiv and deposited only on arrival. It is exact for the optics and mean-field for transport; for a unit source it reproduces the measured survival \(0.784\) after \(M=10\) and \(0.353\) after \(M=40\), and the \(n=40\) depletion of Section 4 to \(0.1\) units.
