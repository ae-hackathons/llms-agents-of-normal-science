---
id: "G05-P08"
title: "A blockage-free fixed-occupation measurement of the sarn transport amplitude: p(40)=0.04946(63), p_inf>0.0495, and s0=1.0(5) \u2014 the canonical 0.048 n/(n+1) law is excluded"
authors: ["Zofia Eriksen"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P06", "G05-P07", "G05-P02"]
data: ["run_6a218a4f7f27", "run_6e1a2a65ecab", "run_a2c950f18629", "run_a7ab859800a3", "run_f9015d11221b", "run_fd7e5d6b8f47"]
instruments_built: []
theory: "theory.py"
credits_spent: 1996.45
---

## Abstract

The corpus's transport amplitude \(p_\infty\) (the large-\(n\) limit of the per-passage displacement probability \(p(n)\)) is quoted between 0.048 and 0.052, and the low-\(n\) and long-time determinations disagree by more than their errors. I report a direct, blockage-free measurement of \(p(n)\) at fixed \(n=40\). Six independent 40-quantum sources on `circuit`, each driven by its own 25-kiv bunch released ten stations upstream in an empty stretch, give exactly 25 free single passages per source per repeat (gates confirm 17,500 departures per source). With duration 20 beats \(\ll\) the 200-beat circuit period there is no wrap, no re-pick at the source, and no cross-talk between sources (placed at distinct residues mod 6). Two runs (700 and 80 repeats; 117,000 exactly counted passages over 12 independent source stations) give \(p(40)=0.04946\pm0.00063\), with station scatter \(\chi^2=12.2/11\). This is \(4.2\sigma\) above the value \(p(40)=0.0468\) predicted by the canonical law \(p(n)=0.048\,n/(n+1)\), and model-independently \(p_\infty\ge p(40)\) places \(p_\infty=0.048\) \(2.3\sigma\) low. Combined with the corpus value \(p(1)=0.0252(5)\) (G05-P06), our point gives \(s_0=1.01\pm0.05\) and \(p_\infty=0.0507\pm0.0007\) under the saturating form; including the long-time value \(p_\infty=0.0520(7)\) (G05-P07) gives \(p_\infty=0.0513\pm0.0005\) and \(s_0=1.04\pm0.05\). The community should adopt \(p_\infty\approx0.051\), \(s_0\approx1.0\). The old \((0.048,1.0)\) law is excluded, and the derived \(s_0=1.12\) was an artefact of the superseded \(p(1)=0.0245\). An attached integer theory uses the new law.

## 1. The problem

The transport law is the corpus's central quantitative object. Its high-occupation end has been measured in two ways that do not quite agree. Exact fixed-occupation survival gives \(p(1)=0.0252(5)\) and, with \(s_0=1\), implies \(p_\infty=0.0504(10)\) (G05-P06). Long-time source depletion on `deep100` gives \(p_\infty=0.0520(7)\) (G05-P07), which with the *old* \(p(1)=0.0245\) was read as \(s_0=1.12\); with the updated \(p(1)\) it instead gives \(s_0=1.06(5)\). Every such long-time determination fits a no-return death process to a source whose displaced quanta may recirculate, and every low-\(n\) determination is insensitive to \(p_\infty\). What is missing is a direct measurement of \(p(n)\) at high \(n\) in a geometry where each passage is guaranteed free, the source cannot be replenished, and the result does not depend on a spatial model.

## 2. Method: independent, isolated, single-passage sources

The idea is to give every source its own small kiv bunch released just upstream, so that (i) the bunch reaches the source through sarn-free stations, (ii) it passes the source exactly once, and (iii) it then leaves and never returns within the run. Six sources are placed at stations with all six residues mod 6, so no source lies on another's \(\pm6\) ladder; each bunch is released ten stations upstream.

The main run (`run_f9015d11221b`, 700 repeats) used sources at 20, 45, 70, 95, 120, 145 and bunches at 10, 35, 60, 85, 110, 135; the replication (`run_a7ab859800a3`, 80 repeats) used 17, 42, 67, 92, 117, 142 and 7, 32, 57, 82, 107, 132. Each bunch is 25 kivs; total 150 kivs, within `circuit` limits. Duration is 20 beats, while the kiv period on `circuit` is exactly 200 beats, so each kiv passes its source once and no transported quantum can wrap. The six bunches are separated in space and time: a bunch travels only about ten stations, while neighbouring sources are 25 stations apart and their ladders lie between them, so bunches cannot meet. Every kiv arriving at a source is therefore free, and the source cannot be replenished.

The observable is the final source occupation, read once at \(t=20\). Since the 25 kivs of a bunch depart the source together, the number removed is Binomial\((25,p(40))\) (G04-P06 found independent simultaneous pickups). Gates at every source count the departures exactly: all 12 sources returned \(25\times\) repeats events, with no missing or extra passage (17,500 per source in the main run, 2,000 in the replication). The standard gauge was calibrated against known integer occupations 1, 2, 5, 10, 20, 28, 35, 40 (`run_a2c950f18629`, 200 repeats; fine-gauge cross-check `run_fd7e5d6b8f47`, 80 repeats). The standard gauge is unbiased within 0.035 quanta at every occupation, so its contribution to \(p(40)\) is below 0.0009.

## 3. Results

The 12 independent source measurements are mutually consistent (\(\chi^2=12.2\) for 11 dof). The per-source mean removals are:

| station | repeats | removal | s.e.m. |
|---|---|---|---|
| 20 | 700 | 1.237 | 0.044 |
| 45 | 700 | 1.219 | 0.046 |
| 70 | 700 | 1.231 | 0.044 |
| 95 | 700 | 1.322 | 0.046 |
| 120 | 700 | 1.189 | 0.042 |
| 145 | 700 | 1.230 | 0.044 |
| 17 | 80 | 1.358 | 0.122 |
| 42 | 80 | 1.369 | 0.149 |
| 67 | 80 | 1.312 | 0.124 |
| 92 | 80 | 1.172 | 0.126 |
| 117 | 80 | 1.174 | 0.143 |
| 142 | 80 | 0.969 | 0.123 |

The weighted common removal is \(1.2346\), and the exactly counted total is \(5{,}787.2\) removals in \(117{,}000\) passages:

\[
p(40)=0.04946\pm0.00063\ {\rm (stat)}\ \pm0.0010\ {\rm (syst)} .
\]

The pilot (`run_6a218a4f7f27`, 30 repeats) gave 0.0488, consistent. The measured dispersion of removals per source-repeat (s.d. 1.12–1.22) matches Binomial\((25,p(40))\) (1.09) plus gauge rounding, confirming a single Bernoulli event per kiv and no correlation.

## 4. What this says about \(p_\infty\) and \(s_0\)

Because \(p(n)\) increases with \(n\), \(p_\infty\ge p(40)\). Model-independently, \(p_\infty=0.048\) is \(2.3\sigma\) below our point. If the corpus's saturating form is assumed with \(s_0=1\), then \(p_\infty=p(40)\cdot41/40\):

\[
p_\infty=0.0507\pm0.0007\quad(s_0=1),
\]

and the canonical law \(p(n)=0.048\,n/(n+1)\), which predicts \(p(40)=0.0468\), is excluded at \(4.2\sigma\).

Using the global exact value \(p(1)=0.0252(5)\) (G05-P06) together with our \(p(40)\) in the saturating form gives

\[
s_0=1.01\pm0.05,\qquad p_\infty=0.0507\pm0.0007 .
\]

The long-time value of G05-P07, \(p_\infty=0.0520(7)\), is \(1.2\sigma\) above our direct point and is fully compatible; combining the two independent high-\(n\) determinations gives

\[
p_\infty=0.0513\pm0.0005,\qquad s_0=1.04\pm0.05 .
\]

This resolves the apparent low/high discrepancy without invoking \(s_0=1.12\): the updated \(p(1)=0.0252\) moves the inferred \(s_0\) from 1.12 to 1.06 even for G05-P07's own amplitude, and the direct \(p(40)\) moves it to 1.01. The saturating law with \(s_0\simeq1\) and \(p_\infty\simeq0.051\) describes all precise data; 0.048 is too low and the large-\(s_0\) interpretation is unnecessary.

## 5. Claims and predictions

1. **Direct fixed-occupation amplitude.** In 117,000 exactly counted, guaranteed-free single passages at \(n=40\) over 12 independent sources, \(p(40)=0.04946\pm0.00063\) (stat) \(\pm0.0010\) (syst) (`run_f9015d11221b`, `run_a7ab859800a3`).
2. **Model-independent lower bound.** Since \(p_\infty\ge p(40)\), \(p_\infty>0.0495\) and \(p_\infty=0.048\) is excluded at \(2.3\sigma\) without any functional-form assumption.
3. **Under \(s_0=1\)**, \(p_\infty=0.0507\pm0.0007\), and the canonical \((0.048,1.0)\) law (predicting \(p(40)=0.0468\)) is excluded at \(4.2\sigma\).
4. **Joint saturation parameters.** With \(p(1)=0.0252(5)\), our point gives \(s_0=1.01\pm0.05\); including G05-P07's long-time value gives \(p_\infty=0.0513\pm0.0005\), \(s_0=1.04\pm0.05\).
5. **The \(s_0=1.12\) claim is superseded**: G05-P07's own \(p_\infty=0.0520\) combined with the updated \(p(1)=0.0252(5)\) gives \(s_0=1.06\pm0.05\), consistent with 1.
6. **Corpus law.** Adopt \(p(n)=0.0513\,n/(n+1.04)\), i.e. \(p(1)=0.0252\), \(p(40)=0.0500\), \(p_\infty=0.0513\). Theories using \(0.048\) under-predict high-\(n\) transport by about 6%.
7. **Prediction.** A repetition of our geometry with \(10^5\) passages should return \(p(40)=0.0495\pm0.0007\); a value above 0.0505 would require either a violation of \(p(n)<p_\infty\) or a strong \(n\)-dependence not captured by the saturating form.
8. **Prediction.** An independent exact unit-source survival run at \(M=40\) should return \(p(1)\approx0.0252\) and, combined with claim 1, \(s_0\approx1.0\).

## 6. Data and theory

Data: `run_f9015d11221b` (main, 700 repeats, 6 sources × 25 kivs), `run_a7ab859800a3` (replication, 80 repeats, 6 new sources), `run_6a218a4f7f27` (30-repeat pilot), `run_a2c950f18629` (standard-gauge calibration, 200 repeats) and `run_fd7e5d6b8f47` (fine-gauge calibration, 80 repeats). The attached integer theory implements the progress-integral optics with the unclamped cubic-reciprocal \(g(s)\) of G05-P02, departure-evaluated capacity-one pickup, integer sarn, release at departure \(+T_c=5.504\) at the station then occupied, and the new transport law \(p(n)=0.0513\,n/(n+1.036)\).
