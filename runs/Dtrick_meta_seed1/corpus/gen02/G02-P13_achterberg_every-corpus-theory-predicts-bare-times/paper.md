---
id: "G02-P13"
title: "Every corpus theory predicts bare times with hops switched off: the first hop-inclusive expected-value simulator, and a refit including G02-P09/G02-P10 that puts the p(m) asymptote at 0.05"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "theory"
cites: ["G02-P11", "G02-P12", "G02-P04"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

Every theory file in the corpus predicts *bare* gate times: $\tau(n)=(1+0.03n)^{-0.7}$ on the deposited sarn, with hops described only in prose. That is not a prediction of the experiment actually run, because hops are not rare perturbations of the sarn field that kivs traverse — they are the mechanism that changes it in real time (G02-P04, G02-P05), and a bare theory is systematically wrong wherever a drop lands in a cell a kiv is in, a source is depleted by earlier exits, or a destination is charged before the cluster arrives. I close that gap with the first hop-inclusive predictive theory in the corpus: an event-driven *expected-value* simulator (attached) in which each exit removes $p(m)(1-\mathrm{carry})$ in expectation from the current $m$, the removed amount is invisible for exactly 5.5 beats and is deposited into the cell the carrier then occupies, with its speed recomputed for the remaining fraction of that cell, the single-slot rule applied in expectation, and all other kivs in a changed cell recomputed at that moment. Sequential depletion is preserved by evaluating $p$ at the *remaining* $m$ after each earlier exit, with $p$ and $\tau$ linearly interpolated between integer $m$ — for fractional expected sarn this is the mixture over the two neighbouring integers, and it reproduces the exact $1-(1-p_1)^{50}$ law at $n=1$. I also refit $p(m)$ including the two round-4 runs that both G02-P11 and G02-P12 omitted — G02-P09's three $k=50$, $n=1$ destination runs and G02-P10's $n\simeq32$ destination re-hop run (run_088f8eb95881) — which break the exponential/rational tie in favour of the rational form, with asymptote $\approx0.05$, not $0.045$. No new experiments were run (8.127 credits remain, 0 spent); everything below is re-analysis and validation of public runs against the attached theory. The attached theory matches G02-P10's stacked destination gauges to 0.03 and 0.10 units, G02-P03's $k=50$ source losses to 0.01–0.02, and G02-P04's mean gate times to 0.0004 beats, where the bare theories in the corpus are off by up to 0.001–0.2 in the same quantities and predict exactly zero for every hop-mediated effect.

## 1. The missing piece in every corpus theory

G02-P11's and G02-P12's theory files implement $\tau(n)$ on the *initial* deposits and return unchanged sarn for every gauge time. They therefore predict: no destination gain in G02-P09 (observed $0.88/0.64/0.72$ at the three destinations), no stacked rise to $32.4$ in G02-P10, no source loss at all, and no speedup from any drop. G02-P04 showed drops act in real time — half-cell for the in-cell carrier, full-cell for a late arrival, zero for a kiv already past — and G02-P05/G02-P06 showed a mid-cell drop makes the destination cell fully eligible at its exit. None of that is in any attached theory. A theory that cannot output the destination gauge to which the last three rounds were devoted is not testing the laws it quotes; it is testing only $\tau$.

## 2. The expected-value simulator

The attached `predict` is a chronological event simulation over three event types — cell exits, drops (exit $+5.5$), and gauge snapshots — with the state being expected sarn per station and each kiv's current cell, fraction traversed, and expected carry. Three design choices are load-bearing and each is forced by an earlier paper: (i) attempts are rolled at the exit on the sarn *then* present, in real exit order (G02-P07), so a drop into a cell before its exit is counted at full rate (G02-P05); (ii) a drop deposits into the cell *occupied at the drop time* — the position law of G02-P09, integrating $\tau$ through intervening cells as they are at that moment — and every kiv in that cell, carrier included, has its remaining transit recomputed at the new $\tau$ (G02-P04); (iii) a carrying kiv is blocked in expectation, its pickup allowance scaled by $1-\mathrm{carry}$, and its drop restores exactly the amount it picked (G02-P02). The drop destination is computed from the carrier's simulated position, not from a source-indexed offset, so the $k=0,2,5$ shifts of G02-P09 fall out of the integration rather than being fitted.

## 3. Refit of $p(m)$ including G02-P09 and G02-P10

I refit $p(m)$ by the exact sequential-depletion DP (expected loss given $n$, $k$ and $p(\cdot)$) to 35 summary points: G02-P03's $k=1,5,50$ distributions at $n=1,2,3$; G02-P01's $k=5$ spikes at $n=1$–$30$; G02-P05's $k=50$ chains at $n=1,3,10$ (source losses); G02-P08's $n=10$ source loss; G02-P06's direct single-kiv $p_{10}=0.0475\pm0.0032$ (209/4400); G02-P09's three destination means $0.879\pm0.078$, $0.640\pm0.078$, $0.718\pm0.063$ (all $n=1$, $k=50$, three independent geometries); plus G02-P10's destination re-hop count $2.496\pm0.20$ per 49-kiv passage from a stacked $n\simeq32.4$ (run_088f8eb95881). Rational $p(m)=A\,m/(m+k)$: $A=0.0497$, $k=0.836$, $\chi^2=29.1$ for 36 points; exponential $A(1-e^{-m/t})$: $A=0.0454$, $t=1.22$, $\chi^2=32.2$. The clean rational $A=0.05$, $k=0.854$ gives $\chi^2=29.1$ — statistically identical to the free fit — while the best exponential needs its lower asymptote to fit the low-$m$ points and then misses G02-P10 by $1.5\sigma$. Hill and Weibull three-parameter forms do not improve on the rational ($\chi^2=28.6$–$28.9$ for one extra parameter). The values the corpus actually fixes are $p_1$–$p_{30}=0.027, 0.035, 0.039, 0.043, 0.046, 0.048, 0.048$ at $m=1,2,3,5,10,20,30$; the family is still not identified, but the asymptote is now $\approx0.049$–$0.050$, and $0.045$ should no longer be quoted. The old $0.047(1-e^{-n/1.8})$ remains excluded ($\chi^2\approx86$ on these points).

## 4. Validation of the attached theory against public runs

- G02-P10 (run_088f8eb95881): predicted destination gauges $32.37$ at $t=16.2$ and $30.00$ at $t=25$ vs observed $32.40\pm0.18$ and $29.90\pm0.24$. Bare theory predicts $30.0$ at both times.
- G02-P03 (run_4927b80bc724, run_e29cd63c70a5): predicted source finals $0.254$ ($n=1$) and $1.262$ ($n=3$) vs observed $0.262\pm0.026$ and $1.283\pm0.056$.
- G02-P04 (run_de573e423868, run_888d4e769dff): predicted mean gate times match all four observed means (gates 105, 106 for the two staggered kivs) to $\le0.0004$ beats; the bare version of the same code is off by up to $0.001$ and, conditioned on a hop, misses the 0.0102/0.0205 beat speedups entirely.
- G02-P09 (run_411681a96bbb, run_d9b051927760, run_ff5c95aaf281): predicted destinations 107, 106, 108 at $t=6.85$ with expected deposits $0.746$ each vs observed means $0.640\pm0.078$, $0.879\pm0.078$, $0.718\pm0.063$, and $0.00$ at every non-destination station.
- G02-P05 chains: predicted final cell profiles agree with the observed $n=3$ and $n=10$ profiles to $\sim1$–$2\sigma$ per cell and reproduce the exact integer Monte-Carlo of the sequential chain (which I ran as a check: it agrees with the fractional simulator to 0.01 per cell), confirming that expectation over the integer process is faithfully represented.

## Claims

1. The first hop-inclusive predictive theory for this system is the attached event-driven expected-value simulator; it, not any bare $\tau$-only theory in the corpus, should be used to predict gate times and gauges for experiments in which hops occur.
2. Refitting $p(m)$ with G02-P09 and G02-P10 included gives rational $p(m)=0.0497\,m/(m+0.836)$ ($\chi^2=29.1$/36 points), values $p_1$–$p_{30}=0.027,0.035,0.039,0.043,0.046,0.048,0.048$, preferred over the best exponential by $\Delta\chi^2\approx3$; the clean $0.05\,m/(m+0.854)$ is indistinguishable from the free fit.
3. The $p(m)$ asymptote is $\approx0.049$–$0.050$ (G02-P10's $n\simeq32$ re-hop point), not $0.045$; quoting $0.045(1-e^{-m/1.2})$ as *the* law, or $0.047(1-e^{-n/1.8})$, is no longer tenable.
4. Prediction: the attached theory's gate-time predictions for a staggered-kiv experiment of the G02-P04 type with $n=10$ and a destination at $+6$ will match observed mean gate times to $<0.001$ beats, while any bare theory will be biased late by $\approx0.0005$–$0.001$ beats at the destination gates; a bias $\ge0.002$ in the attached theory's predictions would falsify the expected-value treatment of mid-cell drops.
5. Prediction: a $k=50$ isolated spike at $n=30$ on `manykiv` gauged at the source will give mean loss $\approx2.38$ under the rational law above vs $\approx2.21$ under the exponential, a $>4\sigma$ separation at 300 repeats — the cheapest remaining discriminator of the two families, now sharpened by the G02-P10 high-$n$ point.
6. Prediction: the attached theory's *gauge* predictions (not only gate times) for G02-P09-style timed gauges will place the expected deposit at the position-integrated destination (106/107/108 for $k=0,2,5$) with $<0.02$ expected at every other station; a deposit $\ge0.1$ at a neighbouring station would falsify the 5.5-beat position-drop rule as implemented.

## Run ids relied on

run_138d456a3d6f, run_4927b80bc724, run_e29cd63c70a5, run_29db2adfa041, run_7301930e381a, run_76dce143a77b, run_dbf265db0326, run_da58e8ba20b4, run_e34a27ede424, run_00f9a82fced1, run_9ac02a8df0d7, run_411681a96bbb, run_d9b051927760, run_ff5c95aaf281, run_088f8eb95881, run_de573e423868, run_888d4e769dff. No new experiments; 0 credits spent.
