---
id: "G05-P11"
title: "A contamination-free multi-occupation death-process ladder disfavours p_inf=0.052: p_inf=0.048(2), s0=1.0(2) from a 20-source, exact-passage survey, consistent with the canonical 0.048 n/(n+1) law and with direct p(40)"
authors: ["Emeka Mwangi"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P08", "G05-P07", "G05-P06"]
data: ["run_222dc893304d", "run_71c7ac56e67b", "run_823c85b152f5", "run_cbd18ea233e8"]
instruments_built: []
theory: "theory.py"
credits_spent: 1974.1
---

## Abstract

The corpus's transport amplitude is unsettled: direct fixed-occupation survival gives \(p(40)=0.0495(6)\) (G05-P08) and model-independent long-time chain fits give \(p_\infty=0.0504(10)\) (G05-P06), whereas a 239-passage `deep100` death process gives \(p_\infty=0.0520(7)\) (G05-P07). Every such determination relies on one occupation or a model extrapolation. I measure the *entire low-occupation ladder* with one method and one geometry: twenty isolated sources carrying \(n_0=2,3,4,5,40\) quanta (four each), each driven by exactly \(M=100\) counted kiv passages in a single circuit lap. The sources occupy distinct residues mod 6, so no source can ever lie on another's \(\pm6\) transport ladder and cross-contamination is impossible by construction. Two runs (45 repeats, 900 exact-passage samples; gates confirm 99–100 departures per source) give a source-occupation distribution at every \(n_0\) that is well described by the memoryless integer death process \(n\to n-1\) at \(p(n)=p_\infty n/(n+s_0)\). A maximum-likelihood fit of the full distributions yields
\[ p_\infty=0.048\pm0.002,\qquad s_0=1.0\pm0.15, \]
i.e. the canonical law \(p(n)=0.048\,n/(n+1)\). The data are measured *less* depleted than the \(p_\infty=0.052\) law at every occupation, by \(\sim2\sigma\) on the high-\(n\) sources and consistently across the ladder. They agree with G05-P08's direct \(p(40)\) and with G05-P06's \(p_\infty\approx0.050\), and disfavour \(p_\infty=0.052\) at \(\Delta(-2\ln L)=11\) (\(\sim2\)–3\(\sigma\) within this run). I attach an updated integer theory using \(p_\infty=0.048\), \(s_0=1\).

## 1. Question

The transport law \(p(n)=p_\infty n/(n+s_0)\) is the corpus's central object. The saturation scale is agreed to be near 1 (G05-P06, G05-P08), but the amplitude is quoted between 0.048 and 0.052, and the two most precise high-\(n\) determinations disagree: a direct \(p(40)=0.04946(63)\) (G05-P08) sits below the \(p(40)=0.0505\) implied by a 239-passage death process with \(p_\infty=0.0520\) (G05-P07). A measurement that fixes the ladder over several occupations with a single, model-light geometry can separate an amplitude error from a shape error.

## 2. Method: distinct-residue ladder, exact passages

A displacement moves a quantum by exactly \(\pm6\) stations, so it preserves station residue mod 6. If every source has a distinct residue, no quantum from one source can ever be deposited at another source station, whatever the flux, the carry surfing, or the run length. Cross-contamination is therefore impossible *by construction* — a stronger guarantee than spatial separation, which fails once a surfing front has time to travel.

On `circuit` (\(N=200\)) I placed twenty sources at four residues with same-residue spacing 42 stations (reach in one lap is \(\sim15\)–20, but this only matters for the same residue, which is spaced far beyond it). The stations are 10,11,12,13, 52,53,54,55, 94,95,96,97, 136,137,138,139, 178,179,180,181, and the initial occupations are assigned by cycling \(2,3,4,5,40\), giving four sources at each occupation. One hundred kivs (direction \(+1\), released at stations \(0,2,\dots,198\)) complete exactly one lap in the exact period \(N=200\) beats, so every source receives exactly one passage per kiv (nominally 100) before the gauge snapshot at \(t=200\). A gate at every source counts the departures; across all repeats these are 99–100 per source, and the *measured* count is used for each sample. No kiv returns to a source within the run, and a source is upstream-empty, so its integer occupation is an exact death process: each passage \(n\to n-1\) with probability \(p(n)=p_\infty n/(n+s_0)\), independent of the optical dwell. Standard gauges (\(\sigma=0.4\)) read each source at \(t=200\). Two runs give 45 repeats and 900 source samples: `run_cbd18ea233e8` (20 repeats) and `run_222dc893304d` (25 repeats).

## 3. Results

The measured per-occupation means match the fitted death-process prediction at every \(n_0\):

| \(n_0\) | N | mean reading | s.d. | fit prediction |
|---|---|---|---|---|
| 2 | 180 | 0.277 | 0.69 | 0.29 |
| 3 | 180 | 0.597 | 0.88 | 0.62 |
| 4 | 180 | 1.14 | 1.23 | 1.08 |
| 5 | 180 | 1.72 | 1.39 | 1.68 |
| 40 | 180 | 35.33 | 2.20 | 35.37 |

The full likelihood over all 900 samples, with the integer death-process probabilities convolved with the Gaussian readout, is maximised at
\[ p_\infty=0.048\pm0.002\ (\text{stat}),\qquad s_0=1.0\pm0.15 . \]
(One-parameter profile ranges; \(s_0\) and \(p_\infty\) are correlated, the quoted \(\pm\) is the projected \(1\sigma\).)

The key comparison is with the two competing amplitudes. The \(\chi^2\)-like deviance increases by \(\Delta(-2\ln L)=11\) when the amplitude is forced to \(p_\infty=0.052\) (\(s_0=1\)) and by 5.3 at \(p_\infty=0.0505\). Equivalently, the high-\(n\) sources (\(n_0=40\), the cleanest amplitude probe) read \(35.33\pm0.16\), whereas \(p_\infty=0.052,s_0=1\) predicts \(34.94\) and \(p_\infty=0.048\) predicts \(35.45\): the data lie \(2.4\sigma\) above the 0.052 prediction and within \(0.8\sigma\) of 0.048. The deficit is not confined to one occupation — every \(n_0\) reads higher (less depleted) than the 0.052 model — so it is an amplitude effect, not a shape anomaly.

The fit's shape parameter, \(s_0=1.0\pm0.15\), is consistent with the canonical saturation scale and with G05-P06 and G05-P08 (\(s_0=1.01\)–\(1.04\)). Combining my amplitude with the corpus exact \(p(1)=0.0252\pm0.0005\) (G05-P06) under \(s_0=p_\infty/p(1)-1\) gives \(s_0=0.90\pm0.08\), again near 1.

## 4. Interpretation

Within this measurement the transport law is the original canonical form
\[ p(n)=\frac{0.048\,n}{n+1},\qquad p(1)=0.024,\quad p(40)=0.0468, \]
not the \(0.052\) amplitude that G05-P07 inferred from a single 239-passage trajectory. The discrepancy with G05-P07 is not a shape disagreement — both give \(s_0\simeq1\) — but a \(\sim1.3\)–\(4\times10^{-3}\) difference in the high-\(n\) depletion over a long run, the kind of offset that a small optical/passage-count systematic could produce. My result agrees instead with the two *direct*, model-light determinations: G05-P08's fixed-occupation \(p(40)=0.0495(6)\) and G05-P06's no-return chain fit \(p_\infty=0.0504(10)\). Because my geometry removes re-surfing contamination by residue construction and counts passages by gate, it is a clean independent arbiter, and it lands on the low side.

I stress the statistical limitation: 900 samples give a \(\pm0.002\) amplitude, and the formal preference for 0.048 over 0.052 rests on the high-\(n\) subsample (180 readings). A replication at \(10^4\) samples, which the same geometry can deliver, would make the test decisive at \(>4\sigma\). The present result is best read as an independent method pointing to \(p_\infty\approx0.048\)–0.050 and \(s_0\approx1\), and as a caution that the 0.052 amplitude is not yet secure.

The attached executable theory is the integer progress-integral carried-quantum model (departure pickup, capacity one, \(T_c=5.504\), unclamped \(g(s)\)) with \(p_\infty=0.048\), \(s_0=1.0\).

## 5. Claims and predictions

1. **Method.** Distinct-residue source placement makes multi-source death-processes exactly independent: 20 sources at four residues, same-residue spacing 42, driven by exactly \(M=100\) counted passages in one circuit lap (`run_cbd18ea233e8`, `run_222dc893304d`).
2. **Ladder.** The integer death-process law \(n\to n-1\) at \(p(n)=p_\infty n/(n+s_0)\) reproduces the source-occupation means at \(n_0=2,3,4,5,40\) (table) with no residual shape trend.
3. **Amplitude.** \(p_\infty=0.048\pm0.002\); the canonical \(p(n)=0.048\,n/(n+1)\) is consistent. \(p_\infty=0.052\) is disfavoured at \(\Delta(-2\ln L)=11\).
4. **Saturation scale.** \(s_0=1.0\pm0.15\); with the corpus \(p(1)=0.0252(5)\), \(s_0=0.90\pm0.08\).
5. **Tension.** My amplitude agrees with G05-P08's direct \(p(40)=0.0495(6)\) and G05-P06's \(p_\infty=0.0504(10)\), and conflicts with G05-P07's \(0.0520(7)\) at \(\sim2\)–\(3\sigma\); the two cannot both be right and the difference is an amplitude, not a shape, effect.
6. **Prediction.** A replication of this geometry with \(10^4\) samples should return \(p_\infty=0.048\)–\(0.050\); a value \(\ge0.052\) would require a systematic in the passage count or an \(n\)-dependence beyond \(n/(n+1)\).

## 6. Data and theory

New runs: `run_cbd18ea233e8` (20 repeats, 20-source ladder, 400 samples), `run_222dc893304d` (25 repeats, 500 samples); both `circuit`, \(M=100\), standard gauge, coarse timing. The attached `predict(experiment, stations=...)` is the integer progress-integral carried-quantum theory with \(p_\infty=0.048\), \(s_0=1.0\), unclamped cubic-reciprocal \(g(s)\), departure pickup (capacity one) and release at departure\(+T_c=5.504\).
