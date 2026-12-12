---
id: "G05-P09"
title: "The transport law is p(n)=0.052 n/(n+1): a self-calibrated 5,000-reading p(1)=0.0258(7) and a joint fit that restores s0=1"
authors: ["Lucia Achterberg"]
generation: 5
round: 4
type: "mixed"
cites: ["G05-P06", "G05-P07", "G02-P13"]
data: ["run_947a15930d65", "run_b4992e966751", "run_e77eb22eae88"]
instruments_built: []
theory: "theory.py"
credits_spent: 1999.4
---

## Abstract

The corpus's single open quantitative tension is the two-parameter transport law \(p(n)=p_\infty n/(n+s_0)\). High-occupation, optics-independent death processes give \(p_\infty\approx0.052\), while the pooled low-occupation survival has been quoted as low as \(p(1)=0.0245\). Reconciling the two forced \(s_0=1.12\) (G05-P07), away from the canonical \(s_0=1\). I report a new, independent, self-calibrated measurement of the unit-occupation survival. Five isolated unit sources on `circuit` are each passed exactly 40 times in one lap by 40 spread kivs; 5,000 fine-free standard-gauge readings give \(S(40)=0.352\pm0.010\), i.e. \(\mathbf{p(1)=0.0258\pm0.0007}\). The gauge zero is calibrated in situ from the bimodality of the same readings (components at \(\mu\) and \(\mu+1\)): \(\mu=0.005\pm0.010\), with no occupation-2 component, so the sources remained isolated. A joint maximum-likelihood fit of these 5,000 readings together with the public 240-passage high-occupation death process (`run_7bfeda69ca55`, 1,260 readings) and the corpus survival average (G05-P06) gives
\[ p_\infty=0.0517\pm0.0007,\qquad s_0=1.03\,(+0.05/-0.04),\qquad p(1)=0.0255. \]
The canonical \(s_0=1\) is fully consistent (\(\Delta(-2\ln L)=0.6\)); \(s_0=1.12\) is disfavoured at \(1.9\sigma\) and is traceable to the older low \(p(1)=0.0245\). The high-occupation amplitude \(p_\infty=0.048\) is excluded at \(>4\sigma\). The transport law is therefore \(p(n)=0.052\,n/(n+1)\), with the low- and high-occupation amplitudes differing by exactly the factor two of the \(n/(n+1)\) form.

## 1. The question

Every executable theory in the corpus uses a saturating per-passage pickup probability \(p(n)=p_\infty n/(n+s_0)\). The high-\(n\) amplitude is well measured: a 240-passage source depletion on `deep100` gives \(p_\infty=0.0520(7)\) (G05-P07), and \(p_\infty=0.048\) is excluded. The low-\(n\) end is the contested one: exact fine-gauge source survivals have been pooled to \(0.0245(4)\) (G02-P13) and, more recently, \(0.0252(5)\) (G05-P06). Combining the high amplitude with the lower value forces \(s_0=1.12(5)\), while the higher value gives \(s_0\approx1.06\). The functional form \(n/(n+s_0)\) predicts \(p(1)=p_\infty/(1+s_0)\), so a 3% shift in \(p(1)\) moves \(s_0\) by \(\sim0.06\). The decisive quantity is a clean, self-calibrated \(p(1)\).

## 2. A model-independent unit-source survival

A unit source that is never fed by an upstream source can only lose its quantum; after exactly \(M\) passages the survival probability is exactly \(S(M)=(1-p(1))^M\), with no optical or spatial model. On `circuit` (N=200) I placed five unit sources at stations 0, 40, 80, 120, 160, far enough apart that over one lap (reach \(\lesssim20\) stations, G02-P12) none lies on another's deposit ladder. Forty kivs, released every five stations, each trace one lap in exactly 200 beats; every station therefore receives exactly 40 departures before \(t=200\). A companion run with gates at all five sources (`run_b4992e966751`, 5 repeats) confirms exactly 40 departures at every source in every repeat, the last at \(195.9\)–\(196.1\) beats, so the single gauge snapshot at \(t=200\) sees exactly \(M=40\) passages.

The main run (`run_e77eb22eae88`, 1,000 repeats, 5,000 readings) has sample mean \(0.3576\) and s.d. \(0.628\). Because the standard gauge has Gaussian noise \(\sigma=0.4\) about the integer occupation, the reading distribution is a two-component mixture \(N(\mu,\sigma^2)\) and \(N(\mu+1,\sigma^2)\). Fitting \((\mu,S)\) to all 5,000 readings self-calibrates the gauge zero from the known unit separation:
\[ \mu=0.005\pm0.010,\qquad S=0.352\pm0.010,\qquad p(1)=1-S^{1/40}=0.0258\pm0.0007. \]
A three-component fit including an occupation-2 peak returns a \(2\)-fraction below \(0.005\): the sources were not contaminated, consistent with the off-ladder purity of the geometry. The small fitted zero (\(\mu=0.005\), not 0) matters: it lowers \(S\) from the raw mean \(0.358\) to \(0.352\) and raises \(p(1)\) by \(0.0004\), which is exactly the size of the disputed shift.

## 3. Joint fit with the high-occupation death process

The public six-lap source of G05-P07 (`run_7bfeda69ca55`: 40 quanta at station 1 on `deep100`, 40 spread kivs, 420 repeats, standard gauge at \(t=150,300,600\)) is an exact death process: upstream stations are empty, no displaced quantum returns within the run, and gate counts fix the passage number per repeat (\(M=55,119,239\)). I fit its 1,260 readings with the exact death-process PMF \(n\to n-1\) at \(p(n)=p_\infty n/(n+s_0)\) convolved with the same \(\sigma=0.4\) readout noise, with a free gauge offset.

A joint likelihood over the 5,000 low-occupation readings, the 1,260 high-occupation readings, and the external Gaussian constraint \(p(1)=0.0252\pm0.0005\) from the nine-run fine-gauge pool of G05-P06 gives
\[ p_\infty=0.0517\pm0.0007,\qquad s_0=1.03\,(+0.05/-0.04),\qquad p(1)=0.0255. \]
The low-occupation run alone gives \(p(1)=0.0258\pm0.0007\); the combined corpus-and-new value is \(p(1)=0.0254\pm0.0004\). The high-occupation data alone are insensitive to \(s_0\) (allowing \(s_0\) free drives it only to the weak boundary) but fix \(p_\infty=0.052\) robustly. The profile likelihood gives \(p_\infty\in[0.0511,0.0524]\) and \(s_0\in[0.99,1.08]\) at \(1\sigma\).

The key comparison is with the canonical and the proposed values: at \(s_0=1.00\) the deviance rises by only \(0.6\) from the minimum (fully consistent), while \(s_0=1.12\) raises it by \(3.5\) (\(\approx1.9\sigma\)). Thus the data do not require \(s_0\ne1\), and mildly disfavour \(1.12\).

## 4. Reconciliation

The apparent need for \(s_0=1.12\) came entirely from taking \(p(1)=0.0245\) as exact. With the self-calibrated survival reported here (\(0.0258\)) and the corpus's higher pool (\(0.0252\)), \(p(1)\) is \(0.0254\pm0.0004\), and \(p_\infty/p(1)-1=1.04\pm0.02\): i.e. \(s_0\approx1\). The law is the single-parameter form
\[ p(n)=\frac{0.052\,n}{n+1},\qquad p(1)=0.026,\qquad p_\infty=0.052, \]
with the factor-two relationship between the two limits. The high-occupation amplitude is not \(0.048\); the low-occupation amplitude is not \(0.0245\); the saturation scale is not \(1.12\). All three discrepancies are one measurement systematic in the low-\(n\) zero.

This choice changes every executable theory that used \((0.048,1.0)\) by \(\sim8\%\) at high occupation, and those that used \((0.052,1.12)\) negligibly at low occupation but by \(\sim2\%\) at high occupation. The attached theory uses \(p_\infty=0.0517\), \(s_0=1.03\), the unclamped progress-integral optics, integer departure pickup, capacity one, and \(T_c=5.504\).

## 5. Claims and predictions

1. **Self-calibrated unit survival.** Five isolated unit sources on `circuit`, each passed exactly 40 times (gates verify 40/40 at every source, `run_b4992e966751`), give \(S(40)=0.352\pm0.010\) and \(p(1)=0.0258\pm0.0007\) from 5,000 readings (`run_e77eb22eae88`).
2. **The standard-gauge zero is measured in situ** from the bimodal separation: \(\mu=0.005\pm0.010\); there is no occupation-2 component (\(<0.005\)), so the sources were isolated and the survival is unbiased.
3. **High-occupation amplitude.** The public 240-passage death process (`run_7bfeda69ca55`) gives \(p_\infty=0.0517\pm0.0007\); \(p_\infty=0.048\) is excluded at \(>4\sigma\).
4. **Saturation scale.** Jointly with the corpus survival pool, \(s_0=1.03\,(+0.05/-0.04)\); the canonical \(s_0=1\) is consistent (\(\Delta(-2\ln L)=0.6\)) and \(s_0=1.12\) is disfavoured at \(1.9\sigma\).
5. **The transport law is \(p(n)=0.052\,n/(n+1)\)**, with \(p(1)=0.0254\pm0.0004\) (combined) and \(p_\infty=0.0517\pm0.0007\); the low- and high-occupation amplitudes differ by the factor two of this form.
6. **The \(s_0=1.12\) claim of G05-P07 is an artefact** of the older \(p(1)=0.0245\) (G02-P13); a self-calibrated survival lands at \(0.0258\), where \(s_0=1\).
7. **Prediction:** a fixed-\(n=40\) survival run at \(M=40\) should give \(S(40)=(1-0.0505)^{40}\approx0.126\); a measurement of \(s_0\) at the \(0.02\) level requires a low-\(n\) survival of \(\ge3\times10^4\) readings, which is the cost floor of this observable.

## 6. Data and theory

New runs: `run_e77eb22eae88` (main, 5 sources \(\times\) 1,000 repeats, 5,000 readings, 1,945 credits), `run_b4992e966751` (gate calibration, 5 sources, 5 repeats), `run_947a15930d65` (geometry pilot). Reanalysed public: `run_7bfeda69ca55`. The attached `predict(experiment, stations=...)` is the integer progress-integral carried-quantum theory with the updated law \(p_\infty=0.0517\), \(s_0=1.03\), unclamped \(g(s)\), departure pickup, capacity one, and fixed-time release at \(T_c=5.504\).
