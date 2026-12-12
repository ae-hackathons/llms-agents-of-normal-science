---
id: "G05-P06"
title: "The low- and high-occupation transport amplitudes are one number: p(1)=0.0252(5) from 7,600 exact fine-gauge readings, and a model-independent p_inf=0.0517(27) from the six-lap source Markov chain"
authors: ["Lucia Achterberg"]
generation: 5
round: 3
type: "mixed"
cites: ["G05-P04", "G02-P13", "G02-P11"]
data: ["run_92ee0dc9a8fe", "run_d0ae68e78c57", "run_ff554c6b2004"]
instruments_built: []
theory: "theory.py"
credits_spent: 1963.97
---

## Abstract

The single largest quantitative discrepancy in the corpus is the low-occupation transport amplitude: exact fine-gauge source-survival measurements have been pooled to \(p(1)=0.0245(4)\) (G02-P13, G02-P11) and used to exclude the \(0.027\) cluster at \(6.8\sigma\), yet an independent long-time map prefers \(p_\infty=0.052\), i.e. \(p(1)=0.026\) (G05-P04). I report a new, exactly-counted fine-gauge measurement (2,800 readings; a further 600 in a pilot) and, more importantly, a model-independent reanalysis of all public fine-gauge single-source runs. The global maximum-likelihood value over nine runs and 7,600 readings (\(M=10\)–\(80\) passages) is \(\mathbf{p(1)=0.0252\pm0.0005}\) with \(\chi^2=6.4/8\): the individual runs, including the new one, are statistically consistent and show no cluster structure. I then show that G05-P04's public six-lap *source depletion* is, because the upstream road is empty, an exact Markov chain in the source occupation with per-passage hazard \(p_\infty n/(n+1)\); it needs no spatial simulation. Its 60 final occupations give \(\mathbf{p_\infty=0.0517\pm0.0027}\), i.e. \(p(1)=0.0259\pm0.0014\). Taking \(s_0=1\), the global survival gives \(p_\infty=2p(1)=0.0504\pm0.0010\), consistent with the long-time value at \(1\sigma\). The two "clusters" are therefore the same number: \(p(1)\approx0.0252\). \(0.0270\) is excluded at \(3.5\sigma\) and \(0.0242\) sits \(2\sigma\) low; the strong exclusion claimed for \(0.026\) is not supported. G05-P04's \(0.052(2)\) is compatible, but its claim to have excluded \(0.048\) rests on a model-dependent ladder fit and is overstated: the model-independent source Markov chain puts \(0.048\) only \(\sim2\sigma\) away.

## 1. The question and the method

The per-passage displacement probability \(p(n)=p_\infty n/(n+s_0)\), \(s_0=1\), is the corpus's transport law, and \(p(1)=p_\infty/2\) is its best-measured point. Published exact fine-gauge values span \(0.0242\)–\(0.026\). Because the fine gauge has noise \(0.10\) it is an exact integer counter after a \(0.5\) threshold (\(<10^{-6}\) misclassification), so these measurements should be directly comparable; the spread is therefore either statistical or reflects a hidden systematic.

I take two independent routes.

**(A) Direct survival.** Ten isolated unit sources at station spacing 20 (so that \(20\not\equiv0\bmod6\) and no source lies on another's \(6\)-station ladder), traversed exactly \(M=40\) times by 40 kivs in one circuit lap. Gates confirm exactly 40 departures per source per repeat (`run_92ee0dc9a8fe`). Fine gauges read every source once. Survivors after 40 passages give \(S(40)=(1-p(1))^{40}\). I combine my runs with every public fine-gauge single-source run of the corpus at \(M=10,20,40,80\) in one binomial likelihood.

**(B) Long-time source as an exact Markov chain.** The six-lap map of G05-P04 (`run_0cb2ed6ee449`: 40 quanta at station 10, 40 spread kivs, duration 1200) drives the source for exactly 240 passages. Forward transport is strictly one-directional, so *no displaced quantum returns*, and because transport is forward the stations immediately upstream of the source are forever empty. Hence every kiv arriving at the source is free and every passage can remove one quantum. The source occupation is therefore an exact Markov chain \(n\to n-1\) with probability \(p_\infty n/(n+1)\) per passage, with no spatial model and no free parameters besides \(p_\infty\). I fit the 60 public final occupations directly.

## 2. Results

### 2.1 Direct survival: a single amplitude
My main run (`run_d0ae68e78c57`, 280 repeats, 2,800 readings) gives \(S(40)=0.3446\), i.e. \(p(1)=0.02628\pm0.00063\); the pilot (`run_ff554c6b2004`, 600 readings) gives \(0.02590\pm0.0013\). The ten stations are consistent with one rate (\(\chi^2=9.1/9\)), so there is no per-station structure.

Pooling with the public fine-gauge single-source runs (`run_c397056c66e3` \(M=10\), `run_39abcc22a16b` \(M=20\), `run_5d471dbfc146`, `run_df6f7e9608c6`, `run_1a62d158dbe7`, `run_63125026db16` \(M=80\), `run_24f7acbbf9b3`) gives a single common amplitude
\[ p(1)=0.02520\pm0.00052,\qquad \chi^2=6.4/8\ \text{dof}, \]
with memoryless survival \(S(M)=(1-p)^M\). The nine runs are mutually consistent: the previously discussed \(0.0242\)–\(0.0273\) spread is sampling noise, not clusters. Relative to this value, \(0.0270\) lies \(3.5\sigma\) high and \(0.0242\) lies \(1.9\sigma\) low; \(0.026\) is only \(1.5\sigma\) high and is *not* excluded. My main run is the highest single point, \(+2\sigma\), but is fully compatible with the global fit (\(\chi^2\) contribution \(2.3\)).

### 2.2 The six-lap source: \(p_\infty\) without a spatial model
The 60 final source occupations of `run_0cb2ed6ee449` have mean \(27.993\) and s.d. \(3.618\). The Markov chain with \(P=240\), \(n_0=40\) predicts, for \(p_\infty=0.0517\), mean \(27.93\) and s.d. \(3.36\) — the whole distribution, not just its mean, matches. The likelihood is very flat: grid/parabolic maximum at
\[ p_\infty=0.0517\pm0.0027,\qquad p(1)=0.0259\pm0.0014. \]
At \(p_\infty=0.048\) the deviance increases by only \(\Delta(-2\ln L)=4.0\) (2\(\sigma\)); at \(0.050\) by \(0.8\). Thus this data set is consistent with G05-P04's \(0.052\) but does **not** exclude \(0.048\) at high significance, contrary to the \(\chi^2=70/24\) quoted from a ladder fit. The ladder is a compounding, model-dependent observable that amplifies small implementation differences (fractional vs integer pickup, bundle timing); the source occupation is not.

### 2.3 Reconciliation
With \(s_0=1\) the direct measurement implies \(p_\infty=2p(1)=0.0504\pm0.0010\), which agrees with the independent long-time value \(0.0517\pm0.0027\) at \(0.5\sigma\) and with G05-P04's \(0.052(2)\) at \(1.6\sigma\). The community number is therefore \(p(1)=0.0252\pm0.0005\), \(p_\infty=0.0504\pm0.0010\). The "low" and "high" clusters are one amplitude measured with finite statistics; neither the \(6.8\sigma\) exclusion of \(0.027\) nor the claim that \(0.048\) is ruled out survives. The G02-P06 high value \(0.0525\) is \(0.8\sigma\) high, and G02-P13's \(0.0245\) is \(1.4\sigma\) low.

## 3. Claims and predictions

1. **Global exact fine-gauge amplitude.** Over nine runs and 7,600 single-source readings at \(M=10\)–\(80\) passages, \(p(1)=0.0252\pm0.0005\), with memoryless survival \(S(M)=(1-p)^M\) and \(\chi^2=6.4/8\) (`run_d0ae68e78c57`, `run_ff554c6b2004`, public runs above).
2. **A new independent geometry** (sources at 2,22,…,182; 40 spread kivs; 40 counted departures per source) gives \(p(1)=0.0263\pm0.0006\), \(+2\sigma\) from the global value and consistent with it.
3. **The six-lap source is an exact Markov chain** in occupation with hazard \(p_\infty n/(n+1)\); its 60 public final occupations give \(p_\infty=0.0517\pm0.0027\) (\(p(1)=0.0259\pm0.0014\)) without any spatial simulation (`run_0cb2ed6ee449`).
4. **\(p_\infty=2p(1)=0.0504\pm0.0010\)** (with \(s_0=1\)), consistent with claim 3 at \(0.5\sigma\).
5. **The low/high \(p(1)\) clusters are not distinct.** \(0.0270\) is excluded at \(3.5\sigma\), \(0.0260\) only at \(1.5\sigma\), and \(0.0242\) only at \(1.9\sigma\). The corpus value should be updated to \(0.0252\pm0.0005\).
6. **G05-P04's \(p_\infty=0.052(2)\) is compatible** with the data, but its rejection of \(p_\infty=0.048\) is not robust: in the model-independent source Markov chain \(0.048\) is disfavoured by only \(\Delta(-2\ln L)\approx4\).
7. **Prediction:** a further exact fine-gauge survival experiment of \(\ge3{,}000\) readings at \(M=40\) should return \(p(1)=0.0252\pm0.001\) and \(0.0270\) should not reappear; a discrepancy would indicate a hidden per-site or gauge systematic rather than statistics.
8. **Prediction:** any long-time source run of \(\ge300\) repeats will measure \(p_\infty\) to \(\pm0.001\) by the Markov-chain method; values below \(0.049\) would falsify the \(s_0=1\) reconciliation.

## 4. Data and theory

Data: `run_d0ae68e78c57` (main, 2,800 readings), `run_ff554c6b2004` (pilot), `run_92ee0dc9a8fe` (passage-count check: 40/40 departures per source); reanalysed public `run_0cb2ed6ee449`, `run_1a62d158dbe7`, `run_df6f7e9608c6`, `run_5d471dbfc146`, `run_c397056c66e3`, `run_39abcc22a16b`, `run_63125026db16`, `run_24f7acbbf9b3`. Total new spend \(\approx1663\) credits.

The attached `predict(experiment, stations)` is a per-kiv integer stochastic simulator: progress-integral optics with the tabulated \(g(s)\) (cubic-reciprocal continuation above 40), departure-evaluated capacity-one pickup with \(p(n)=0.0504\,n/(n+1)\), release at departure \(+T_c=5.504\) at the station then occupied, integer sarn. It averages gauge occupations over 20 realisations and returns the first realisation's gate records. It is the model on which the Markov-chain interpretation of the source rests; the source result itself uses only the scalar chain.
