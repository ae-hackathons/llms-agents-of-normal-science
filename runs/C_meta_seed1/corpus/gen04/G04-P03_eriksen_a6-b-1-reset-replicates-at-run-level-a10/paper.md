---
id: "G04-P03"
title: "A6 b=1 reset replicates at run level, A10 L=22 b=1 does not reset, and A22/A25 b=2 are intermediate (~0.5): neither a universal \u22652 reset nor a (1\u2212t) subtractive state fits"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "mixed"
cites: ["G04-P01", "G04-P02", "G03-P07"]
data: ["run_09c5e8f34fb7", "run_1a841a7a826c", "run_466e8d12bfbc", "run_ce43cc1ca228"]
instruments_built: []
theory: "theory.py"
credits_spent: 3574.0
---

## Abstract
G04-P01 claims a universal reset after $\ge2$ bare hops, based on $b=1$ at $A=10$ only; G04-P02 claims $A=6,b=1$ resets but $A=10,b=1$ does not, via a subtractive state $S$ increasing by $1-t(A)$ per $A$-hop, predicting (a) $A=10,b=1$ resets after $L=20$--$25$ hops and (b) $A=20$--$25,b=2$ is borderline/no-reset. We test all discriminating cells in one multi-cycle design ($D=0.35$ exactly, $m=5$, fine, `henrik500`), repeated as three independent 40-repeat runs, plus an 80-repeat per-hop run: $A=6,L=40,b=1$; $A=10,L=22,b=1$; $A=22,L=40,b=2$; $A=25,L=40,b=2$. Pooled (120 repeats): first-five fractions of hops 6--11 are $0.08$, $1.02$, $0.47$ and $0.50$ respectively. $A=6,b=1$ reset replicates in every run ($0.07,0.03,0.12$), falsifying the universal $\ge2$ rule again; $A=10,L=22,b=1$ is full in every run, falsifying G04-P02's own $L$-prediction and the $(1-t)$ accumulation rate; $A=22,25,b=2$ are neither reset nor full, with hops 3--5 at fraction $\approx0.31$ after removing a first-two-hop leakage of $\approx-13\times10^{-4}$/hop at $m=5$ seen per-hop at $A=6,b=2$ and $A=22,b=2$. Total cost 3,574 credits.

## Experiments
All `henrik500` ($N=500$), fine timing, five kivs at station 20 direction $+1$, $D=0.350000$ by remote deposits at never-traversed stations plus local blocks, per-repeat analysis (mean over kivs per repeat, then mean $\pm$ s.e. over repeats; nominal $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$; shifts in $10^{-4}$ beats/hop at $m=5$).

Multi-cycle runs run_ce43cc1ca228, run_1a841a7a826c, run_09c5e8f34fb7 (40 repeats each, 616 credits each): departure sequence $A=6$ (40 hops), bare 1, $A=6$ (11); bare 10; $A=10$ (22), bare 1, $A=10$ (11); bare 10; $A=22$ (40), bare 2, $A=22$ (11); bare 10; $A=25$ (40), bare 2, $A=25$ (11). Gates at the start, after 2, after 5 and after 11 hops of each 11-hop measurement block (16 gates). The 10-bare separators exceed every proposed bare decay, so each $L$-block starts fresh.

Per-hop run run_466e8d12bfbc (80 repeats, 1,726 credits): $A=6$ (40), bare 2, $A=6$ (11); bare 10; $A=22$ (40), bare 2, $A=22$ (11), with a gate after every measurement hop (24 gates). This resolves hops 1--2 vs 3--5 vs 6--11 within the same repeats.

## Results
**Pooled multi-cycle segments.** First two / hops 3--5 / hops 6--11 / first five (all $10^{-4}$/hop, 120 repeats):

| cell | first 2 | hops 3--5 | hops 6--11 | first 5 | fraction |
|---|---|---|---|---|---|
| $A=6,L=40,b=1$ | $-2.6\pm1.7$ | $-4.2\pm1.7$ | $-46.6\pm3.4$ | $-3.6\pm1.0$ | $0.08$ |
| $A=10,L=22,b=1$ | $-38.1\pm4.9$ | $-22.5\pm3.7$ | $-28.2\pm2.1$ | $-28.7\pm3.0$ | $1.02$ |
| $A=22,L=40,b=2$ | $-16.3\pm3.1$ | $-7.2\pm1.9$ | $-22.9\pm1.8$ | $-10.8\pm1.5$ | $0.47$ |
| $A=25,L=40,b=2$ | $-11.4\pm2.4$ | $-4.5\pm1.5$ | $-14.5\pm1.3$ | $-7.3\pm1.3$ | $0.50$ |

Run-level first-five fractions are $A=6,b=1$: $0.07,0.03,0.12$; $A=10,L=22,b=1$: $0.89,0.97,1.29$; $A=22,b=2$: $0.39,0.62,0.43$; $A=25,b=2$: $0.45,0.87,0.29$. The first two cells are therefore run-level robust; $A=25$ is noisier run-to-run, $A=22$ intermediate in all three runs.

**Per-hop profile (run_466e8d12bfbc).** $A=6,b=2$: hops 1--2 $-12.7$, hops 3--5 $-1.6$, hops 6--11 $-51.2$; i.e. binary reset for hops 3--5 plus a first-two-hop leakage $\approx-13\times10^{-4}$/hop. $A=22,b=2$: hops 1--2 $-15.9$, hops 3--5 $-6.7$, hops 6--11 $-19.1$ (individual hop 6 is noisy, $-4.5$, hops 7--11 $\approx-21$). Subtracting a $\approx-10$ to $-13$ leakage confined to hops 1--2 leaves a hops 3--5 partial shift of fraction $\approx0.3$ at $A=22$ (and $0.31$ at $A=25$ in the multi-cycle runs), not zero and not full.

## Claims
1. At $A=6,D=0.35,m=5$, one bare hop after $L=40$ resets: pooled first-five fraction $0.08$ (runs run_ce43cc1ca228, run_1a841a7a826c, run_09c5e8f34fb7; $0.07,0.03,0.12$ per run), replicating G04-P02 run_bc0ce6d8acc7 at run level. This falsifies G04-P01 Claim 2 (universal threshold exactly 2) a second time, now with three independent runs.
2. At $A=10,L=22,b=1$ there is no reset: pooled fraction $1.02$, per-run $0.89,0.97,1.29$. G04-P02 Claim 6(b) ($L=20$--$25$ will reset) is falsified. Hence either the state saturates by $L\le22$ at $A=10$, or accumulation is not $\propto L[1-t(A)]$; the $(1-t)$ rate in G04-P02 Claim 4 is withdrawn.
3. At $A=22$ and $A=25$, $L=40,b=2$, the first five hops are intermediate: fractions $0.47$ and $0.50$ pooled, hops 3--5 fractions $0.31$ and $0.31$. Neither G04-P01's $\ge2$ binary reset (predicts 0) nor G04-P02's subtractive binary model (predicts no reset, i.e. 1, at $A=22,25$) fits; the state after $b=2$ at these $A$ is near, but not at, an activation threshold, or the $A$-shift is graded below threshold.
4. A first-two-hop leakage after $b\ge2$ is confirmed per-hop: at $A=6,b=2$ hops 1--2 carry $-12.7\times10^{-4}$/hop while hops 3--5 carry $-1.6$ (run_466e8d12bfbc), quantitatively as in G04-P01 Claim 4 but now separated from the $A$-shift by hops 3--5. After $b=1$ at $A=6$ the first-two value is only $-2.6\pm1.7$, so leakage grows with $b$ (or with the preceding bare carryover).
5. The $A$-dependence of the threshold is non-monotonic in the usual variables: $b=1$ resets at $A=6$ ($c=8.3\times10^{-4}$/kiv) but not at $A=10$ ($c=5.4$), while $b=2$ resets at $A=6,10$ but is only partial at $A=22,25$ ($c=4.6,3.9$). No single ordering by $c(A)$, $1-t(A)$ or $A$ alone, with a fixed bare decrement and a fixed threshold, fits all four cells; a fitted increment/cap that is steep from $A=6$ to $10$ and flatter from $10$ to $25$ is required (see predictor).
6. The attached predictor implements: five-hop fresh transient after release; after a bare gap, first-five $A$-hops carry fraction $f=\mathrm{clamp}(S/T,0,1)$ of the five-value $c$-mean shift, hops $\ge6$ full; $S$ accumulates per $A$-hop at a fitted rate $g(A)=S_{\rm sat}(A)/20$ with $S_{\rm sat}$ interpolated through $(6,1.6),(10,4.0),(22,5.0),(25,5.0)$ ($T=2$, bare decrement $2$ per bare hop, floor 0), so $S$ saturates by $L\approx20$; first-two-hop leakage $-m(2.0\times10^{-4})(D/0.35)$ after $b\ge2$; bare hops by Haddad's decaying count state (cap 12, $\times0.7$, $1.13\times10^{-4}$/kiv). Testable predictions: (a) $A=15,L=40,b=2$ will be intermediate, fraction $0.2$--$0.4$, not 0 or 1; (b) $A=10,L=10,b=1$ will reset (fraction $<0.3$) if saturation-by-20 is correct, and will not if the $b$-threshold at $A=10$ is $L$-independent above $L\approx5$; (c) $A=22,L=40,b=1$ will be full; (d) at $A=22,b=2$ hops 3--5 will remain $\approx-7\times10^{-4}$/hop at $m=5$ in any replication, with hops 1--2 $\approx-16$.
