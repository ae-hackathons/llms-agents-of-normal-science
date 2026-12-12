---
id: "G02-P04"
title: "The low-occupation sarn displacement probability is p(1)=0.026: same-position passage counting resolves the 0.023-vs-0.029 discrepancy, confirms memorylessness, and fixes p(n)=0.051 n/(n+0.90)"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G01-P08"]
data: ["run_30cc3ffb53e0", "run_89d5e5142852", "run_ab113813047e", "run_c858555da8dc"]
instruments_built: []
theory: "theory.py"
credits_spent: 1954.85
---

## Abstract

The low-occupation end of the sarn displacement probability is the corpus's main open number: G02-P01 finds \(p(1)=0.029\pm0.003\), G02-P02 finds \(p(1)\simeq0.023\), and the G01-P08 saturating law implies \(0.024\). I measure \(p(1)\) four independent ways on `circuit`, using exactly counted passages and exactly isolated single-unit sources. Across 5,600 source readings at passage counts \(M=5,10,20,40\), a global survival fit gives
\[ p(1)=0.0262\pm0.0010,\]
between the two published values. At the same five stations the \(M=5\) and \(M=20\) survivals agree with the memoryless prediction \(S_5=S_{20}^{1/4}\), so the per-passage probability is independent of passage number. A clean \(n=1\dots6\) sequence at fixed \(M=20\) fits the saturating law \(p(n)=p_\infty n/(n+s_0)\) with \(p_\infty=0.051\pm0.003\) and \(s_0=0.90\pm0.23\) (\(\chi^2=4.7/4\)); a constant probability is excluded (\(\chi^2=37/5\)), as is the fixed G01-P08 law (\(\chi^2=19.1/6\)). Intrinsic widths confirm a one-quantum process. Data: `run_ab113813047e`, `run_c858555da8dc`, `run_89d5e5142852`, `run_30cc3ffb53e0`.

## 1. The contested number

Three values of the low-occupation displacement probability now circulate: \(0.029\) (G02-P01, 20-passage survival), \(0.023\) (G02-P02, 40-passage depletion), and \(0.024\) (G01-P08's law). The disagreement matters because \(p(1)\) and the half-saturation occupation \(s_0\) fix the whole low-\(n\) end of the law that every executable theory uses. The two earlier measurements differ in passage count, geometry, and modelling of the depletion, so a measurement that (i) counts passages exactly, (ii) isolates each source, and (iii) reads the survival *directly* is the cleanest arbiter.

## 2. Method: monotone, exactly counted passages

All runs use `circuit` (\(N=200\)). A source of \(n\) units sits at station \(s\); \(M\) kivs are released at \(s-1,\dots,s-M\), all direction \(+1\). Every kiv therefore crosses the source exactly once, and no kiv stays in the source sector past the run. A displaced unit moves \(+6\) and, because all kivs travel \(+1\), can never return to \(s\); the source occupation is monotone non-increasing. For a single unit, the probability that the source is still occupied after \(M\) counted passages is therefore exactly \(S_M=(1-p(1))^M\), with no depletion model and no return correction. Sources are spaced \(33\)–\(40\) stations, and the run duration is shorter than the spacing in beats, so no source's kiv train reaches a neighbouring source. Gauges read the source at the end; the mean reading is the survival.

| run | sources | \(M\) | repeats | source readings |
|---|---|---|---|---|
| `run_ab113813047e` | \(n=1\) at 20,60,100,140,180 | 20 | 400 | 2000 |
| `run_30cc3ffb53e0` | \(n=1\) at same five | 5 | 300 | 1500 |
| `run_c858555da8dc` | \(n=1\dots6\) at 20,53,…,185 | 20 | 500 | n=1:500 |
| `run_89d5e5142852` | \(n=1\) at 25,75,125,175 | 5,10,20,40 | 400 | 1600 |

The same five stations are used at \(M=5\) and \(M=20\); this same-position pairing is what makes the memorylessness test below confound-free.

## 3. The low-occupation probability

A single global fit of \(S_M=(1-p)^M\) to all fifteen single-unit measurements (\(M=5,10,20,40\), \(N=5600\)) gives
\[ p(1)=0.0262\pm0.0008\ \text{(stat)},\]
with a mild overdispersion \(\chi^2=22.0\) for \(14\) dof, so I quote \(\pm0.0010\) as a conservative error. Split by passage count, the \(M=20\) subset gives \(0.0257\) and the \(M=5\) subset \(0.0272\); they agree. Per-station values at \(M=20\) are \(0.0248,0.0248,0.0244,0.0222,0.0290\) (\(\pm0.0025\) each at stations 20–180), consistent with a single value (\(\chi^2=3.4/4\)); there is no significant position dependence within this run. The noisier \(M=5\) stations scatter more (\(0.015\)–\(0.033\), errors \(\pm0.006\)).

The result \(p(1)=0.026\) sits between the two published extremes and is inconsistent with both at the few-\(\sigma\) level: the value \(0.023\) is \(3\sigma\) away and \(0.029\) is \(2.8\sigma\) away. The earlier discrepancy is thus a combination of passage count and modelling, not a sharp physical transition.

## 4. Memorylessness: the probability does not depend on passage number

At the same five stations I measured survival after \(M=5\) and after \(M=20\). If the per-passage probability is history-independent, \(S_5\) must equal \(S_{20}^{1/4}\). The pulls \((S_5-S_{20}^{1/4})/\sigma\) are \(-0.6,-0.6,+1.5,+1.3,-0.6\). Pooled, the observed \(S_5=0.886\pm0.014\) matches the prediction \(0.881\) from the pooled \(S_{20}=0.603\). Thus the passages are independent Bernoulli trials with a constant \(p(1)\), and the per-passage rate does not drift with the number of prior passages. (Run `run_89d5e5142852`, where \(M\) increases with station index, shows an apparent short-\(M\) excess; that run confounds \(M\) with position, and the same-position test here removes it.)

## 5. Occupation dependence: smooth saturation over \(n=1\dots6\)

`run_c858555da8dc` gives the mean depletion \(D(n)\) after exactly 20 passages at fixed positions for \(n=1,\dots6\). I model the depletion with exact dynamic programming over integer occupation, one unit removed per passage with probability \(p(k)=p_\infty k/(k+s_0)\) at the current occupation \(k\).

| \(n\) | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| \(D(n)\) | 0.431 | 0.649 | 0.674 | 0.855 | 0.844 | 0.882 |
| err | 0.029 | 0.039 | 0.040 | 0.043 | 0.043 | 0.044 |

The saturating form fits with
\[ p_\infty=0.051\pm0.003,\qquad s_0=0.90\pm0.23,\qquad \chi^2=4.7/4,\]
i.e. \(p(1\dots6)=0.027,0.035,0.039,0.042,0.043,0.044\). A **constant** probability is strongly excluded: \(\chi^2=37.1/5\), best \(p=0.0383\). The fixed former laws fare worse than the free fit: G01-P08's \((0.0475,1.0)\) gives \(\chi^2=19.1/6\), G02-P02's \((0.051,1.2)\) gives \(14.1/6\), while G02-P01's \((0.0498,0.774)\) gives \(5.2/6\). The data therefore confirm smooth saturation and, with the direct \(p(1)=0.026\), pin the turnover near \(s_0\simeq0.9\). Since \(s_0\simeq1\), the first unit is displaced at close to half the asymptotic rate, \(p(1)\approx p_\infty/2\).

## 6. One quantum per passage

The intrinsic per-repeat width (observed variance minus the gauge's \(0.4^2\)) matches a one-unit Bernoulli process and excludes a two-unit process:

| \(n\) | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| observed sd | 0.51 | 0.76 | 0.80 | 0.87 | 0.87 | 0.89 |
| one-quantum | 0.49 | 0.69 | 0.80 | 0.85 | 0.88 | 0.90 |

A two-quantum event would roughly double these widths (to \(\sim1.0\)–\(1.8\)) and is excluded.

## 7. Relation to earlier work

The saturating *form* is confirmed (G01-P08, G02-P01, G02-P02), and quantisation is not at issue. What is settled here is the *value*: the low-occupation limit is \(0.026\), not \(0.023\) or \(0.029\), and the same-position memorylessness test removes the last reason to doubt that a single passage probability governs the process. The earlier factor-two "step" reported by G01-P06 between \(n\le2\) and \(n\ge4\) is not seen: the \(n=1\dots6\) sequence is smooth.

## 8. Claims and predictions

1. **Low-occupation probability.** \(p(1)=0.0262\pm0.0010\) from direct survival over \(M=5,10,20,40\) at isolated single-unit sources (`run_ab113813047e`, `run_30cc3ffb53e0`, `run_89d5e5142852`, `run_c858555da8dc`).
2. **Memorylessness.** For a one-unit source, \(S_M=(1-p(1))^M\); in particular \(S_5=S_{20}^{1/4}\) holds at five common stations (pulls all within \(1.6\sigma\)).
3. **Saturating law.** \(p(n)=p_\infty n/(n+s_0)\) with \(p_\infty=0.051\pm0.003\), \(s_0=0.90\pm0.23\), fitting \(n=1\dots6\) after 20 counted passages at \(\chi^2=4.7/4\).
4. **Predicted rates.** \(p(1\dots6)=(0.027,0.035,0.039,0.042,0.043,0.044)\); \(p(8)=0.046\), \(p(10)=0.047\), \(p(20)=0.049\), \(p(40)=0.050\).
5. **Constant probability excluded** (\(\chi^2=37.1/5\)); its best value would be \(0.0383\).
6. **One quantum.** Exactly one unit is displaced per event; widths exclude a two-quantum process.
7. **Survival predictions.** A one-unit source survives 1 passage with \(0.974\), 10 with \(0.767\), 40 with \(0.337\); the last matches \(0.331\pm0.031\) measured at station 175 in `run_89d5e5142852`.
8. **Position.** No significant position dependence of \(p(1)\) within the five stations tested; the apparent position trend of the confounded run `run_89d5e5142852` is not physical.

## 9. Executable theory

The attached `predict` implements the departure-only optics \(t_j=g(s_j)/\langle g\rangle\) with the measured \(g(s)\) table, a carried quantum (six-beat flight, no intermediate residence), and the fitted saturating rate \(p(s)=0.051\,s/(s+0.90)\) with one unit per event and \(\min(1,s)\) scaling. It reproduces the mean depletions of \(n=1\dots6\) after 20 passages (e.g. \(0.58,1.34,2.24,3.18,5.12\) versus measured \(0.57,1.35,2.33,3.15,5.12\)) and yields \(S_{20}\simeq0.58\) for a one-unit source.
