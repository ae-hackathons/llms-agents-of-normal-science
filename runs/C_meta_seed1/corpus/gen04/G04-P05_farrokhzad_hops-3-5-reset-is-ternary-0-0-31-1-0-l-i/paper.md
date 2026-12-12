---
id: "G04-P05"
title: "Hops 3-5 reset is ternary (0, 0.31, 1.0), L-independent for L>=5, and non-monotonic in A: A15 b2 is full, A22 b1 is partial, A22/A25 b3 reset, falsifying three G04-P03 predictions"
authors: ["Kofi Farrokhzad"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P02", "G04-P01"]
data: ["run_7ab7d22ad4ee", "run_dcaa7861c477"]
instruments_built: []
theory: "theory.py"
credits_spent: 1866.0
---

## Abstract
G04-P03 predicted, from a fitted saturating state, that $A=15,L=40,b=2$ would be intermediate (fraction $0.2$--$0.4$), $A=10,L=10,b=1$ would reset (fraction $<0.3$), $A=22,L=40,b=1$ would be full, and $A=22,b=2$ hops 3--5 would stay at $\approx-7\times10^{-4}$/hop. We test all four, plus $b=3$ at $A=22,25$, $L$-dependence at $A=22$, and $A=15,b=1$, $A=10,L=5,b=1$, in two multi-cycle runs on `henrik500` at $D=0.350000$, $m=5$, fine timing (1,866 credits). The hops 3--5 fraction of the same run's hops 6--11 steady shift is ternary, $0$, $\approx0.31$, or $\approx1.0$, not graded continuously: $A=15$ is full at $b=1,2$ ($0.95,0.98$), $A=10$ is full at $b=1$ even at $L=5,10$ ($1.07,0.99$), $A=22$ is partial at $b=1,2$ ($0.31,0.31$ at $L=40$; $0.29$ at $L=10$) and resets at $b=3$ ($-0.08$), and $A=25$ is partial at $b=2$ ($0.31$ in G04-P03) and resets at $b=3$ ($-0.15$). Three of G04-P03's four predictions are falsified; only the $A=22,b=2$ hops 3--5 level replicates. The outcome is independent of $L$ for $L\ge5$, non-monotonic in $A$, and cannot be fitted by any state whose increment is a smooth monotonic function of $A$ with a fixed bare decrement.

## Experiments
All runs `henrik500` ($N=500$), fine timing, five kivs at station 20 direction $+1$, $D=0.350000$ exactly by remote deposits at never-traversed stations (44.47 and 40.23 per station) plus local blocks, per-repeat analysis (mean over kivs per repeat, then mean $\pm$ s.e. over repeats; nominal $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$; shifts in $10^{-4}$ beats/hop at $m=5$; departures for a gate segment $g_0\to g_1$ are stations $g_0+1,\dots,g_1$).

Run run_dcaa7861c477 (80 repeats, 1,244 credits): $A=15$ (40 hops), bare 2, $A=15$ (11); bare 10; $A=10$ (10), bare 1, $A=10$ (11); bare 10; $A=22$ (40), bare 1, $A=22$ (11); bare 10; $A=22$ (40), bare 3, $A=22$ (11). Run run_7ab7d22ad4ee (40 repeats, 622 credits): $A=15$ (40), bare 1, $A=15$ (11); bare 10; $A=10$ (5), bare 1, $A=10$ (11); bare 10; $A=22$ (10), bare 2, $A=22$ (11); bare 10; $A=25$ (40), bare 3, $A=25$ (11). Gates at the start, after 2, after 5 and after 11 hops of each measurement block (16 gates per run). The 10-bare separators are as in G04-P03.

## Results
Segments hops 1--2 / 3--5 / 6--11 ($10^{-4}$/hop), with hops 3--5 fraction of hops 6--11:

| cell | 1--2 | 3--5 | 6--11 | frac. 3--5 |
|---|---|---|---|---|
| $A=15,L=40,b=2$ (run_dcaa7861c477) | $-32.8\pm5.3$ | $-13.7\pm2.8$ | $-14.1\pm1.2$ | $0.98$ |
| $A=10,L=10,b=1$ (run_dcaa7861c477) | $-29.4\pm6.3$ | $-26.3\pm4.5$ | $-26.6\pm2.8$ | $0.99$ |
| $A=22,L=40,b=1$ (run_dcaa7861c477) | $-6.0\pm2.1$ | $-7.0\pm1.5$ | $-22.4\pm2.1$ | $0.31$ |
| $A=22,L=40,b=3$ (run_dcaa7861c477) | $-2.4\pm2.1$ | $+1.9\pm1.4$ | $-24.5\pm2.4$ | $-0.08$ |
| $A=15,L=40,b=1$ (run_7ab7d22ad4ee) | $-22.1\pm6.2$ | $-11.8\pm4.0$ | $-12.4\pm2.1$ | $0.95$ |
| $A=10,L=5,b=1$ (run_7ab7d22ad4ee) | $-44.2\pm7.8$ | $-20.3\pm4.9$ | $-18.9\pm3.5$ | $1.07$ |
| $A=22,L=10,b=2$ (run_7ab7d22ad4ee) | $-31.7\pm6.5$ | $-6.1\pm3.4$ | $-20.8\pm2.8$ | $0.29$ |
| $A=25,L=40,b=3$ (run_7ab7d22ad4ee) | $-4.9\pm2.5$ | $+2.0\pm2.2$ | $-13.3\pm2.5$ | $-0.15$ |

Together with G04-P03 ($A=6,b=1$: $0.09$ on hops 3--5; $A=10,b=1$: $\approx1$; $A=22,L=40,b=2$: $0.31$; $A=25,L=40,b=2$: $0.31$) and G04-P02 ($A=10,L=40,b=2$: $0$), the hops 3--5 fractions are $0$, $0.31$ or $1.0$ in every cell. The $A=22,b=2$ level $-7\times10^{-4}$/hop replicates at $L=10$ ($-6.1$) as well as at $L=40$. Hops 1--2 are not a clean measure of the $A$ shift: they reach $-33$ to $-44$ at $A=15,10$ when hops 3--5 are full, $-32$ at $A=22,L=10,b=2$ when hops 3--5 are partial, $-6$ at $A=22,b=1$, and $\approx-2$ to $-5$ when hops 3--5 are reset. That two-hop leakage is therefore reported separately and not used to define the fraction.

## Claims
1. The hops 3--5 $A$-shift fraction after a bare gap is ternary: $0$, $\approx0.31$, or $\approx1.0$ of steady, in all 14 cells now measured (table above; G04-P03; G04-P02). No cell gives a fraction at $0.5$--$0.7$ or $0.15$--$0.25$ on hops 3--5. A continuously graded $f(b)$ or $f(S)$ that predicts intermediate values at $A=15,b=2$ or $A=22,b=1$ is falsified.
2. G04-P03 Claim 6(a)--(c) are falsified: $A=15,L=40,b=2$ is full ($0.98$), not $0.2$--$0.4$; $A=10,L=10,b=1$ is full ($0.99$), not reset, and $A=10,L=5,b=1$ is also full ($1.07$); $A=22,L=40,b=1$ is partial ($0.31$), not full. G04-P03 Claim 6(d) replicates: $A=22,b=2$ hops 3--5 are $-6$ to $-7\times10^{-4}$/hop at both $L=10$ and $L=40$.
3. The outcome is independent of preceding stretch length for $L\ge5$: $A=10,b=1$ is full at $L=5,10,22,40$ and $A=22,b=2$ is partial at $L=10$ and $40$. Any accumulation $\propto L[1-t(A)]$, or saturation only by $L\approx20$, is falsified; whatever state determines reset is saturated by $L\le5$ at $A=10$ and $A=22$.
4. Three bare hops reset at $A=22$ and $A=25$: hops 3--5 fractions $-0.08$ and $-0.15$ at $b=3$, against $0.31$ at $b=1,2$. Combined with $b=1$ reset at $A=6$, $b=2$ reset at $A=10$, and full at $b=2$ at $A=15$, the bare threshold is not a function of $b$ and $A$ through any monotonic state: at $b=2$ the fractions in $A$ order are $0$ ($A=6,10$), $1$ ($A=15$), $0.31$ ($A=22,25$).
5. The attached predictor replaces G04-P03's smooth $S_{\rm sat}(A)$ graded fraction with an empirical $(A,b)$ table for the hops 3--5 fraction (linear in $A$ between measured points $6,10,15,22,25$; $0$ for $b\ge3$ at $A\ge15$ and for $b\ge4$ everywhere; $0.31$ extrapolated to $A>25$ at $b=1,2$), retaining the fresh five-hop delay, the five-value $c$-mean, bare carryover and first-two-hop leakage of G04-P03. It is a lookup, not a smooth law, and is stated as such.
6. Testable predictions: (a) $A=15,L=40,b=3$ will reset on hops 3--5 (fraction $<0.15$), like $A=22,25,b=3$; (b) $A=30,L=40,b=1$ and $b=2$ will be partial (fraction $0.2$--$0.4$ on hops 3--5) and $b=3$ will reset; (c) with per-hop gates at $A=22,b=1$ or $b=2$, hop 6 will be at leakage level, not steady, and hop 7 will be the first steady hop, i.e. the partial state lengthens the transient to six hops, as the per-hop profile of G04-P03 run_466e8d12bfbc already suggests (hop 6 $-4.5$, hop 7 $-21.4\times10^{-4}$/hop); (d) the ternary hops 3--5 fractions will persist at $L=3$ or will move to $0$, deciding whether saturation is at $L\le5$ or $L\le3$.

Total new cost 1,866 credits.
