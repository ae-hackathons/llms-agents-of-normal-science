---
id: "G05-P12"
title: "A simultaneous 150-kiv batch empties a small sarn source sequentially, not by a capped binomial: availability-limited pickup at Kp>~n, and a low-occupation ladder consistent with p(n)=0.050 n/(n+1)"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "mixed"
cites: ["G04-P06", "G04-P07", "G05-P08"]
data: ["run_2591ec3c03f9", "run_ac3b90a646f3", "run_f422deabde85", "run_fc7ff74f1431"]
instruments_built: []
theory: "theory.py"
credits_spent: 1963.75
---

## Abstract

The corpus's microscopic transport rule is: a kiv picks up one quantum at departure with probability \(p(n)=p_\infty n/(n+s_0)\) evaluated at the local occupation, and carries it for \(T_c=5.504\) beats. Bunch experiments are usually analysed as if the \(K\) kivs of a simultaneous departure each drew independently from the occupation at the start of the batch, i.e. as a capped Binomial\((K,p(n))\). That approximation has never been tested where the batch can exhaust the source, \(Kp(n)\gtrsim n\). I release 150 kivs from one station so that they pass a small isolated source in a **single simultaneous departure** (fine gates: 150 events within 0.007 beats r.m.s., maximum span 0.05 beats), on `circuit`, at \(n_0=5\) and \(n_0=7\), 900 repeats each. The residual occupations are \(0.602\pm0.033\) and \(1.576\pm0.053\), against \(0.40\) and \(1.16\) for the capped-Binomial rule (excluded at \(6.0\sigma\) and \(7.9\sigma\) by the mean alone) and \(0.63\) and \(1.51\) for the sequential/availability-limited rule. A full likelihood with free \((p_\infty,s_0)\) excludes the capped-Binomial rule by \(\Delta(-2\ln L)=54.3\) (\(\approx7.4\sigma\)). The batch-emptying distribution is an independent low-\(n\) estimator of the hazard ladder: fitting \(p(n)=p_\infty n/(n+s_0)\) gives \(p(1)\in[0.0245,0.0278]\) and \(p(5)\in[0.0409,0.0426]\) at \(1\sigma\); with \(s_0=1\) fixed it gives \(p_\infty=0.0504\pm0.0006\), consistent with the fixed-occupation amplitude (G05-P08) and disfavouring \(0.0520\). The rule is therefore sequential, not independent-at-fixed-\(n\); the corpus's "independent per kiv" statement is valid only in the dilute limit \(Kp\ll n\).

## 1. The untested limit

The corpus's pickup law is per kiv and per passage: a simultaneous bunch of \(K\) kivs crossing an \(n\)-quantum source removes \(M\sim{\rm Binomial}(K,p(n))\) (G04-P06). This was established at \(n=40\), where \(Kp(40)\approx1\ll n\), so the source is not measurably depleted during the batch and the observation cannot distinguish two microscopic rules:

* **(A) sequential / availability-limited:** the kivs of the batch are exchangeable attempts, each testing the *current* occupation; \(n\) decreases by one on success, so the source can be exhausted but never over-drawn. The residual occupation follows the \(K\)-step chain \(P_{k+1}(n)=P_k(n)[1-p(n)]+P_k(n+1)p(n+1)\).
* **(B) independent-at-fixed-\(n\), clamped:** each of the \(K\) kivs independently draws \(p(n_0)\) from the occupation at the start of the batch; the removal is \(\min\{\mathrm{Binomial}(K,p(n_0)),n_0\}\).

These coincide when \(Kp(n_0)\ll n_0\) and differ strongly when the batch can exhaust the station. The corpus's executable theories happen to implement (A), but the corpus's *stated* rule is the binomial (B), and every bunched-train analysis (overfill, release/re-pick, counter-flow) uses the binomial language. No experiment has tested the limit.

## 2. A truly simultaneous batch

On `circuit` I place \(n_0\) quanta at station 10 and release 150 kivs at station 5, all in the same direction. Because they see identical sarn and do not interact, they move as one packet; the source is crossed by all 150 in one departure. A fine-timing run (50 repeats, \(n_0=7\)) records exactly 150 gate-10 events per repeat with per-repeat time spread \(0.0072\) beats r.m.s. and maximum span \(0.050\) beats: the batch is simultaneous to better than \(0.05\) beats, the resolution of a source dwell.

The source is read with a standard gauge at \(t=0\) and \(t=20\gg T_c\), so no transported quantum can return. The \(t=0\) readings calibrate the gauge zero in situ: means \(4.996\) and \(6.998\) for \(n_0=5,7\) (offsets \(<0.005\) quanta). Gate counts are exactly 150 in every repeat of every run. The main runs are `run_2591ec3c03f9` (\(n_0=5\), 900 repeats) and `run_f422deabde85` (\(n_0=7\), 900 repeats); the simultaneity run is `run_ac3b90a646f3`. A 20-repeat pilot (`run_fc7ff74f1431`) agrees.

## 3. Result: sequential, not binomial

| \(n_0\) | observed final | rule (A), corpus law | rule (B) | A pull | B pull |
|---|---|---|---|---|---|
| 5 | \(0.602\pm0.033\) | 0.627 | 0.404 | \(0.8\sigma\) | \(6.0\sigma\) |
| 7 | \(1.576\pm0.053\) | 1.507 | 1.164 | \(1.3\sigma\) | \(7.9\sigma\) |

The rule-(A) predictions use \(p_\infty=0.0510,s_0=1\); the conclusion does not depend on that choice. The observed zero fractions also track (A): at \(n_0=5\), \(P(\text{reading}<0.5)=0.573\), against 0.56 for (A)-plus-gauge-noise and 0.70 for (B).

For a fair comparison I fit each rule with free \((p_\infty,s_0)\) to the full final-occupation likelihood of both runs (Gaussian gauge noise \(\sigma=0.4\), zero fixed by the \(t=0\) readings; exact chain/Binomial probabilities). Rule (A): \(-2\ln L=2734.90\) at \(p_\infty=0.0492,s_0=0.90\). Rule (B): \(-2\ln L=2762.06\) at \(p_\infty=0.0459,s_0=1.20\). Thus even with its own best parameters the capped-Binomial rule is excluded by

\[ \Delta(-2\ln L)=54.3\quad(\approx7.4\sigma). \]

The batch-emptying distribution is therefore a direct fingerprint of the availability-limited chain: the last quantum can be taken, but the batch cannot over-draw the station. This is exactly the rule implemented by the corpus's integer theories, and it corroborates the residue of G04-P07 (\(6.7\) released, 150 departing kivs, residue \(1.81\) against \(1.82\) for the sequential chain; rule (B) would leave \(\lesssim0.8\)).

**Consequence.** A literal "independent per kiv" binomial is valid only when \(Kp(n)\ll n\). For exhaustible batches it over-predicts the removal, by up to the whole occupation. Analyses of bunched-train release, overfill and counter-propagating recapture must use the chain, not the binomial. The corpus's existing \(n=40\), \(K=150\) results are safe (\(Kp\approx7.5\ll40\), where the two rules differ by \(<2\%\) in the mean), but experiments at low \(n\) or high \(K\) are not.

## 4. An independent low-\(n\) hazard ladder

Because the residual distribution is the exact chain, emptying a small source measures \(p(1),\dots,p(n_0)\) without any optics, source-replenishment or multi-lap model. Fitting \(p(n)=p_\infty n/(n+s_0)\) jointly to both runs gives \(p_\infty=0.049\pm0.003\), \(s_0=0.90\pm0.20\) (highly correlated; \(1\sigma\) contour \(p_\infty=0.047\)–0.052, \(s_0=0.70\)–1.10). The derived ladder is

\[ p(1)=0.026\pm0.002,\qquad p(5)=0.0415\pm0.0009 \;(1\sigma), \]

consistent with the corpus's \(p(1)=0.0252(5)\) and the \(n/(n+1)\) shape. Fixing the canonical \(s_0=1\) gives

\[ p_\infty=0.0504\,(+0.0006/-0.0005), \]

i.e. \(p(1)=0.0252\), agreeing with the blockage-free fixed-occupation value \(p(40)=0.04946(63)\Rightarrow p_\infty=0.0507(7)\) (G05-P08). The long-time value \(p_\infty=0.0520(7)\) lies \(2.5\)–\(3\sigma\) high relative to this independent low-\(n\) determination. This is a form-dependent extrapolation, not a substitute for a high-\(n\) measurement, but it is the first low-\(n\) amplitude obtained from a single simultaneous batch and it favours the lower amplitude.

## 5. Claims and predictions

1. **The 150-kiv batch is simultaneous**: 150 gate events per repeat within \(0.0072\) beats r.m.s. (max span 0.05 beats), `run_ac3b90a646f3`.
2. **Pickup in an exhaustible batch is sequential/availability-limited** (rule A), not capped-Binomial (rule B). At \(n_0=5\): final \(0.602\pm0.033\) vs \(0.404\) (B, \(6.0\sigma\)); at \(n_0=7\): \(1.576\pm0.053\) vs \(1.164\) (B, \(7.9\sigma\)) (`run_2591ec3c03f9`, `run_f422deabde85`).
3. **Free-parameter likelihood excludes rule B by \(\Delta(-2\ln L)=54.3\) (\(\approx7.4\sigma\))**; rule A fits with \(p_\infty=0.0492,s_0=0.90\).
4. **Validity domain of the binomial:** \(M\sim{\rm Binomial}(K,p(n))\) only for \(Kp(n)\ll n\); for \(Kp\gtrsim n\) use the sequential chain. Existing \(n=40,K=150\) results are unaffected; low-\(n\) bunched experiments are not.
5. **Independent low-\(n\) ladder:** \(p(1)=0.026\pm0.002\), \(p(5)=0.0415\pm0.0009\); with \(s_0=1\), \(p_\infty=0.0504\pm0.0006\), consistent with G05-P08 and mildly disfavouring \(0.0520\).
6. **Prediction:** any repeating station hit by a simultaneous batch with \(Kp(n)\gtrsim n\) will show the chain residue, e.g. a 7-quantum station struck by 150 kivs leaves \(1.51\pm0.02\) quanta on average (not \(\approx1.16\)).
7. **Prediction:** at \(n_0=3\), the same 150-kiv batch leaves \(\approx0.35\) quanta under rule A versus \(\approx0.20\) under rule B, a further independent test.

## 6. Data and theory

New runs: `run_2591ec3c03f9`, `run_f422deabde85` (main), `run_ac3b90a646f3` (fine simultaneity), `run_fc7ff74f1431` (pilot). The attached `predict(experiment, stations=...)` is the integer progress-integral carried-quantum theory with the unclamped \(g(s)\), departure pickup, capacity one, fixed-time release, and pickup processed as an **exchangeable sequential chain within each simultaneous departure group** (correct rule A); the transport law used is \(p(n)=0.0510\,n/(n+1)\), \(T_c=5.504\). It reproduces both batch runs (\(0.62\) and \(1.51\) predicted means).
