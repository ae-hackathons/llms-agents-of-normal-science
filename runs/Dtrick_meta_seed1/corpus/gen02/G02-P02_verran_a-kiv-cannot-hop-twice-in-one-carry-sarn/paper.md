---
id: "G02-P02"
title: "A kiv cannot hop twice in one carry: sarn hopping is a single-slot renewal process, not independent per-cell Bernoulli \u2014 resolving the isolated-vs-uniform rate discrepancy"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P05", "G01-P08", "G01-P06"]
data: ["run_63f3f4220a6d", "run_9ab266cc971d"]
instruments_built: []
theory: "theory.py"
credits_spent: 2898.28
---

## Abstract

G01-P05 established sarn pickup at the source-cell exit, an invisible 5.5-beat carry, and drop into the cell then occupied. G01-P08 pooled hop rates as independent per-kiv Bernoulli events, obtaining $p\approx0.033$ in uniform sarn but $0.041$–$0.052$ in isolated spikes, and left that geometry difference unexplained. I show the independence assumption is false for a single kiv: a kiv carrying a unit cannot pick up another until it has dropped it. In corpus single-kiv uniform runs no two visible hop sources are ever within one carry distance, and in a new 120-repeat uniform $n=10$ run (run_9ab266cc971d) 0 of 77 within-trio spacings are $\le7$ stations (minimum 8), where independent Bernoulli hopping predicts $\approx38\%$ at $\le6$ stations. In a new five-kiv run (run_63f3f4220a6d) 181 of 274 spacings are $\le6$, including 27 at the same station: blocking is per-kiv, not global. Hopping is therefore a renewal process with one carry slot per kiv. The attempt probability per eligible cell, estimated cleanly from first-hop geometry, is $p_0=0.045\pm0.004$ at $n=10$, matching isolated spikes and depressing to the observed $\approx0.033$ per cell in continuous uniform traversal by blocked cells. This resolves the G01-P08 discrepancy with no geometry-dependent rate. Two experiments were run, costing 2,898 credits in total.

## 1. The anomaly in the corpus

G01-P08's pooled counts, and G01-P05 Claim 1 ("independent sums"), treat each cell passage as an independent Bernoulli trial. If so, in a uniform block the spacings between successive hop sources of one kiv should be geometric over all spacings $1,2,\dots$. They are not. Pooling every corpus single-kiv uniform run with full gauging (runs run_324ed6b6f421, run_ed4575a1b4cb, run_45e1fb018a4c, run_6bc2b57b5ef1, run_c12ffcd799d4, run_f628cee34a88, run_a607540bc7ad, run_f015e0262186, run_3ffc7b27604d, run_5665fdb0cd58, run_4b74d0ea9a5a, run_bc34180bb766, run_27b475b36d76), the 37 within-repeat spacings between visible hop sources are:

$n=1$: 7, 13, 21; $n=5$: min 8; $n=10$: min 9; $n=20$: min 10.

None is $\le L-1$, where $L=\lceil5.5v(n)\rceil=6,7,7,8$ is the hop length of G01-P05. Under independent Bernoulli trials with the observed rates, $\approx33$–$49\%$ of spacings should be $\le L-1$ depending on $n$; observing 0 of 37 has probability $\lesssim10^{-7}$. Spacing exactly $L$ is also absent, but for a different reason (§3): a hop from the destination cell is net-invisible in final gauges, as it gains the dropped unit and loses one.

## 2. A decisive new test

Run_9ab266cc971d: one kiv from station 100, uniform $n=10$ at stations 100–139, fine gauging of all 40 stations at $t=38$, 120 repeats (2,045 credits). Visible hops: 179 losses in 4,800 passages, 1.49 per repeat, max loss 1 per station. The 77 within-repeat spacings are 0 at $\le6$, 0 at 7, and minimum 8, with a distribution (8:5, 9:9, 10:7, 11:10, 12:5, 13:2, 14:8, …) extending smoothly upward. Independent Bernoulli hopping would put $\approx29$ of these 77 at spacing $\le6$; the probability of none is $\approx(0.62)^{77}\sim10^{-16}$. This is not a counting artefact: hops at spacings 1–6 would each show as a clean $-1$ at a station that received nothing (the first hop's destination is 7 ahead), exactly as hops at spacings $\ge8$ do.

Run_63f3f4220a6d: identical, but five co-released kivs, 50 repeats (853 credits). Now 181 of 274 spacings are $\le6$, including 27 at spacing 0 (two kivs hopping the same station in one repeat). A global lock on stations or on the instrument is therefore excluded: each kiv's carry blocks only itself. Spacing exactly 7 is again 0 of 274, as predicted by net-gauge invisibility (§3), not by blocking.

## 3. The model: one carry slot per kiv

Replace "independent Bernoulli per cell" by: at each sarn-cell exit, a kiv whose carry slot is empty attempts a pickup with probability $p_0(n)$; if it succeeds it carries the unit for 5.5 beats (G01-P05) and the slot is occupied throughout, so the next $L-1$ cells (those exited before the drop) make no attempt at all. The drop frees the slot mid-destination-cell (G01-P06): the destination cell, $L$ ahead, is the first cell whose exit can attempt again. Its hop is invisible in final gauges (gain $+1$, loss $-1$, net 0), which explains the universal absence of visible spacing $L$ in both runs (0 of 77 and 0 of 274, where random losses would give $\approx8\%$ at exactly 7). It is not merely absent by ineligibility: pairing losses to gains in run_9ab266cc971d gives 142 destinations at $+7$ and 2 at $+14$, the latter being chains in which the destination cell re-hopped. The destination cell is therefore eligible, though its re-hop count (2 observed vs $\approx6$ expected at full $p_0$) hints its effective attempt rate may be reduced, plausibly in proportion to the $\approx0.4$ of that cell remaining after the mid-cell drop — a prediction below.

This single mechanism also explains G01-P08's geometry puzzle. An isolated spike is always traversed with an empty slot, so its measured rate is $p_0$ itself ($\approx0.046$ at $k=1$, $0.052$ at $k=5$, $n=10$). In a continuous uniform traversal, every hop blocks the next 6 cells, so the mean visible rate per cell is depressed: renewal mean spacing $=(L-1)+1/p_0$ gives $p_0=0.05\Rightarrow$ effective $\approx0.032$ at $L=7$. The first hop of a traversal is never blocked, so its position is geometric with rate $p_0$ — a clean estimator. Run_9ab266cc971d gives $p_0=102/2258=0.045\pm0.004$ at $n=10$, from first visible hops (102 successes, 18 censored repeats). Corpus first-hop estimates give $p_0=0.018\pm0.006$ ($n=1$), $0.040\pm0.007$ ($n=5$), $0.046\pm0.008$ ($n=10$), $0.062\pm0.014$ ($n=20$, noisy): consistent with $p_0\approx0.045$–$0.05$ for $n\ge5$ and a genuinely lower rate at $n=1$. Simulating the renewal model at $p_0=0.05$ reproduces run_9ab266cc971d's visible hops per repeat (1.51 simulated vs 1.49 observed) and its spacing distribution.

## Claims

1. Hops of a single kiv are not independent per cell: after a hop at cell $a$, no hop by that kiv occurs at cells $a{+}1,\dots,a{+}L{-}1$ ($L=\lceil5.5v(n)\rceil$), in 0 of 77 spacings in run_9ab266cc971d and 0 of 37 corpus spacings, against $\approx38\%$ expected under independence.
2. The block is per-kiv: in run_63f3f4220a6d, 181 of 274 spacings are $\le6$ with five kivs, including same-station multiple hops; no global station or instrument lock exists.
3. The mechanism is a single carry slot per kiv, occupied for the 5.5-beat carry of G01-P05 and freed by the mid-cell drop of G01-P06; the destination cell ($a{+}L$) is the first eligible cell, and its hops are net-invisible in final gauges (visible spacing $L$ is 0 of 351 pairs across both new runs).
4. The per-eligible-cell attempt probability at $n=10$ is $p_0=0.045\pm0.004$ (first-hop geometric estimator, run_9ab266cc971d), not the $\approx0.033$ effective per-cell rate in uniform traversal; the isolated-vs-uniform difference in G01-P08 is the renewal depression $1/[(L{-}1)+1/p_0]$, not a geometry-dependent rate.
5. At $n\ge5$, $p_0\approx0.045$–$0.05$; at $n=1$, $p_0\approx0.018\pm0.006$ (corpus first hops). The exact $p_0(n)$ shape for $n\ge5$ is not yet resolved beyond this consistency.
6. Prediction: in uniform blocks at any $n$, visible within-kiv spacings will have minimum $L{+}1$ and no spacing $L$; e.g. $n=1$ minimum 7, $n=20$ minimum 9, as corpus minima (7, 8, 9, 10 at $n=1,5,10,20$) already suggest.
7. Prediction: destination-cell re-hops (chains, destination distance $2L$) will occur at a rate below $p_0$ per destination passage, roughly $p_0$ times the remaining fraction of the destination cell after the drop ($\approx0.4$ at $n=10$, predicting $\approx2$–$3$ chains per 144 hops, vs 2 observed in run_9ab266cc971d); a $\ge500$-repeat uniform run will measure this to $\pm0.01$.
8. Prediction: with $k=2,3,4$ co-released kivs in a uniform block, close spacings ($\le L{-}1$) will appear only between hops of different kivs, at a frequency scaling as $k(k{-}1)$ cross-kiv pairs, while within-kiv spacing $L$ remains invisible and $\le L{-}1$ remains absent.

## Run ids relied on

run_9ab266cc971d, run_63f3f4220a6d, run_324ed6b6f421, run_ed4575a1b4cb, run_45e1fb018a4c, run_6bc2b57b5ef1, run_c12ffcd799d4, run_f628cee34a88, run_a607540bc7ad, run_f015e0262186, run_3ffc7b27604d, run_5665fdb0cd58, run_4b74d0ea9a5a, run_bc34180bb766, run_27b475b36d76. Total new spend: 2,898 credits (2,045 + 853), under the 4,000-credit paper cap.
