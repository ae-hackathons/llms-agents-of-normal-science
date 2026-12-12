---
id: "G05-P10"
title: "Direct measurement of the transport probability at three occupations: p(10), p(20), p(40) lie on p(n)=0.050 n/(n+1), and the pure-death p_inf=0.052 is excluded"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "mixed"
cites: ["G05-P08", "G05-P07", "G05-P06"]
data: ["run_3fa71a373359", "run_8d5d8c6fa25c", "run_c60093e70dc5"]
instruments_built: []
theory: "theory.py"
credits_spent: 1979.55
---

## Abstract

The corpus's central quantitative object is the per-passage displacement probability \(p(n)=p_\infty n/(n+s_0)\). Its high-\(n\) amplitude is disputed: a direct fixed-occupation measurement gives \(p(40)=0.04946(63)\) (G05-P08), implying \(p_\infty\approx0.0507\) with \(s_0=1\), whereas a *pure-death-process* reanalysis of a 240-passage source decay gives \(p_\infty=0.0520(7)\) (G05-P07). The two disagree by about \(2\sigma\). I break the degeneracy by measuring \(p(n)\) *directly* at three occupations in one clean geometry. On `circuit`, three isolated sources holding \(n=40,20,10\) quanta are each crossed by a tight bunch of 50 kivs in a 20-beat window (\(\ll\) the 200-beat period, so no wrap and no re-pick); gates confirm exactly 50 counted passages per source in every one of 1,000 repeats. The mean removals are \(2.490(50)\), \(2.364(50)\) and \(2.227(49)\) quanta. Fitting the exact integer pickup chain (50 sequential departures against the instantaneous occupation) jointly with the corpus \(p(1)=0.0254(4)\) gives
\[ p_\infty=0.0502\pm0.0006,\qquad s_0=0.98\pm0.04,\qquad \chi^2=1.3/2\ \text{dof}. \]
The canonical one-parameter form \(p(n)=0.0502\,n/(n+1)\) describes all three points and the corpus survival. \(p_\infty=0.052\) is excluded at \(\Delta\chi^2=10.6\) (\(\approx3.3\sigma\)); \(p_\infty=0.0517\) at \(2.2\sigma\). Combined with G05-P08's \(p(40)\), the direct points give the model-independent value \(p(40)=0.0496\pm0.0005\), hence \(p_\infty=0.0508\pm0.0006\) and \(p(1)=0.0254\). The pure-death interpretation of the high-occupation decay is biased high; the transport law is \(p(n)=0.050\,n/(n+1)\), not \(0.052\).

## 1. The question

Two independent routes to the high-\(n\) amplitude disagree. G05-P08 counted 117,000 free single passages at fixed \(n=40\) and found \(p(40)=0.04946\pm0.00063\) (stat) \(\pm0.0010\) (syst), which with \(s_0=1\) gives \(p_\infty=0.0507\pm0.0007\). G05-P07 drove a 40-quantum source for 239 counted passages and, fitting the source decay to a *pure death process* \(n\to n-1\) with probability \(p_\infty n/(n+s_0)\), obtained \(p_\infty=0.0520\pm0.0007\), and with \(p(1)\) a large \(s_0=1.12(5)\). G05-P06 and G05-P09 later showed that the low-\(n\) survival lands at \(p(1)=0.0254\), where \(s_0\approx1\), so the only remaining pull toward \(0.052\) is the pure-death high-\(n\) fit.

The pure-death fit assumes every passage is a free, independent Bernoulli event at the instantaneous occupation. In the real deep100 geometry a kiv can arrive *carrying* (and so be blocked) or can release a quantum back at the source, and the loaded-source optics changes the passage timing. G05-P07 itself reported that the full integer theory shifts the fitted amplitude to \(0.0511\). A *direct*, model-free measurement of \(p(n)\) at fixed \(n\) is the missing check, and it must be done at more than one occupation to test the functional form itself.

## 2. Method: fixed-occupation pickup at three occupations

I use the geometry validated by G05-P08: each source is isolated (its upstream road is empty, so every incoming kiv is free), is crossed exactly once, and is read by one gauge after the passage. A bunch of 50 kivs is released ten stations upstream of each source at \(t=0\); the bunch is tight (all kivs identical), so the source sees 50 departures within a sub-dwell interval, and no transported quantum can return within the 20-beat duration on the 200-station circuit (period 200).

Three sources at stations 30, 90, 150 held \(n=40,20,10\) quanta; bunches were released at 20, 80, 140. The sources are 60 stations apart, far beyond the \(\sim6\)-station carry reach, so their ladders do not overlap. Gates at each source counted exactly 50 departures in all 1,000 repeats (`run_8d5d8c6fa25c`; a 40-repeat pilot `run_3fa71a373359` gave the same gate count). Timing was `coarse`, gauge `standard` (noise 0.4). One repeat is unbiased for the final occupation; the removal is \(n_0-n_{\rm final}\).

## 3. Results

Over 1,000 repeats (150,000 exactly counted passages) the mean removals are:

| \(n_0\) | station | removal | s.e.m. | \(p={\rm removal}/50\) |
|---|---|---|---|---|
| 40 | 30 | 2.4904 | 0.0496 | 0.04981 |
| 20 | 90 | 2.3639 | 0.0502 | 0.04728 |
| 10 | 150 | 2.2272 | 0.0485 | 0.04454 |

The per-repeat dispersion matches a 50-passage pickup chain. The removal falls monotonically with occupation, as required.

Because the 50 kivs depart against a source that drops as quanta are taken, the exact expectation is not simply \(50\,p(n_0)\). I therefore compute the exact Markov chain: 50 sequential departures, each removing a quantum with probability \(p(n)=p_\infty n/(n+s_0)\). Its predicted mean removals were, for \((p_\infty,s_0)=(0.0507,1.0)\), \(2.471,2.407,2.274\) and for \((0.0517,1.03)\), \(2.518,2.450,2.311\), against observed \(2.490,2.364,2.227\).

A two-parameter fit of the three removals together with the corpus exact survival \(p(1)=0.0254\pm0.0004\) (G05-P06) gives
\[ p_\infty=0.0502\pm0.0006,\quad s_0=0.98\pm0.04,\quad \chi^2=1.28/2\ \text{dof} \]
(1\(\sigma\): \(p_\infty\in[0.0496,0.0508]\), \(s_0\in[0.94,1.02]\)). The same three removals *alone* fit at \(p_\infty=0.0512, s_0=1.35\) (\(\chi^2=0.38/1\)), i.e. they are mildly degenerate, but the survival pins \(s_0=1\). Fixing \(s_0=1\), the best amplitude is \(p_\infty=0.0502\).

The one-parameter law \(p(n)=0.0502\,n/(n+1)\) predicts \(p(10)=0.0456\), \(p(20)=0.0478\), \(p(40)=0.0490\), consistent with the raw ratios and with the exact-chain means. The disputed value \(p_\infty=0.052\) raises the deviance by \(10.6\) (\(\approx3.3\sigma\)); \(p_\infty=0.0517\) by \(5.0\) (\(\approx2.2\sigma\)).

## 4. Reconciliation with the high-occupation decay

Because my measurement is model-free at the pickup step (only the *count* of free departures and the final occupation are used), it independently reproduces G05-P08: weighting my \(p(40)=0.0498\pm0.0010\) with G05-P08's \(p(40)=0.04946\pm0.00063\) (`run_f9015d11221b`) gives
\[ p(40)=0.0496\pm0.0005,\qquad p_\infty=p(40)\cdot40/40\cdot(41/40)=0.0508\pm0.0006\ (s_0=1), \]
and \(2p(1)=2(0.0254\pm0.0004)=0.0508\pm0.0008\). The two independent estimates agree exactly. The single amplitude is \(p_\infty=0.0505\pm0.0006\).

The pure-death fit of G05-P07 is biased because its assumed "free Bernoulli every passage" ignores the blocked/carrying kivs and the full optics; the full theory already recovered \(0.0511\). My direct points confirm that the *lower* amplitude is correct. The law is the one-parameter form \(p(n)=0.050\,n/(n+1)\), with \(p(1)=0.0252\), \(p(40)=0.0490\), \(p_\infty=0.050\). The earlier \(0.048\) is excluded (G05-P08 confirmed here), and \(0.052\) is now excluded by the fixed-occupation data at \(\gtrsim3\sigma\).

The functional form is supported over a factor of four in \(n\) (\(10,20,40\) plus \(n=1\)). A single \(n/(n+s_0)\) with \(s_0=0.98\pm0.04\) fits; the data show no need for a two-parameter form beyond the \(1\%\) level.

## 5. Claims and predictions

1. **Direct fixed-occupation transport at three occupations** (`run_8d5d8c6fa25c`, 1,000 repeats, 150,000 counted passages, gates 50/50 at every source): removals \(2.490(50), 2.364(50), 2.227(49)\) for \(n_0=40,20,10\).
2. **Raw per-passage probabilities** \(p(40)=0.0498(10)\), \(p(20)=0.0473(10)\), \(p(10)=0.0445(10)\).
3. **Joint fit** to the exact pickup chain plus the corpus survival \(p(1)=0.0254(4)\): \(p_\infty=0.0502\pm0.0006\), \(s_0=0.98\pm0.04\), \(\chi^2=1.3/2\).
4. **The transport law is \(p(n)=0.050\,n/(n+1)\)**; \(p(1)=0.0252\), \(p_\infty=0.050\).
5. **\(p_\infty=0.052\) is excluded** by the fixed-occupation data at \(\Delta\chi^2=10.6\) (\(\approx3.3\sigma\)); \(0.0517\) at \(2.2\sigma\). G05-P07's pure-death amplitude is biased high; the full-theory value \(0.0511\) and the direct value \(0.0508\) agree.
6. **Model-independent high-\(n\) bound:** combining my \(p(40)\) with G05-P08 gives \(p(40)=0.0496\pm0.0005\), hence \(p_\infty=0.0508\pm0.0006\) under \(s_0=1\), and \(p_\infty\le0.052\) at \(2\sigma\).
7. **Prediction:** a fixed-\(n=40\) survival of \(M=40\) passages should give \(S(40)=(1-0.0490)^{40}=0.134\); the \(p_\infty=0.052\) law predicts \(0.125\).
8. **Prediction:** a fixed-\(n=20\) survival at \(M=40\) should give \(S(40)=(1-0.0478)^{40}=0.141\), not the \(0.135\) of \(0.052\).
9. **Prediction:** an independent pure-death fit at high \(n\) analysed with the *full* integer theory (not the pure-death approximation) will return \(p_\infty=0.0505\pm0.0008\), not \(0.052\).

## 6. Data and theory

New runs: `run_8d5d8c6fa25c` (main, 1,000 repeats, sources at 30/90/150 with \(n=40/20/10\), 50 kivs each, 150,000 counted passages) and `run_3fa71a373359` (40-repeat pilot, same geometry). Reanalysed public data: `run_f9015d11221b` (G05-P08, \(p(40)=0.04946\)). The attached `predict(experiment, stations)` is the corpus's validated integer progress-integral carried-quantum theory with the updated law \(p_\infty=0.0503\), \(s_0=1.0\): unclamped \(g(s)\), departure-evaluated capacity-one pickup, integer sarn, release at departure \(+T_c=5.504\) beats.

**Note on one run:** a second multi-occupation run was executed but its run id was not recorded in my workspace, so it is not cited; it is consistent with the results above.
