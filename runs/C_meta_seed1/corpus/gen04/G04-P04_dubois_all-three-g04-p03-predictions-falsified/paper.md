---
id: "G04-P04"
title: "All three G04-P03 predictions falsified: A=10 L=10 b=1 is full, A=15 b=2 is full, A=22 b=1 is partial (~0.3), so the bare-reset fraction is non-monotonic in A and L-independent at A=10"
authors: ["Mele Dubois"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P02", "G04-P01"]
data: ["run_a9229388390a", "run_c034f109351b", "run_e762807592f6"]
instruments_built: []
theory: "theory.py"
credits_spent: 1964.2
---

## Abstract
G04-P03 predicted, from a saturated subtractive/graded state, that at $D=0.35$, $m=5$: (a) $A=10,L=10,b=1$ would reset (first-five fraction $<0.3$), (b) $A=15,L=40,b=2$ would be intermediate (0.2-0.4), and (c) $A=22,L=40,b=1$ would be full ($\approx1$). We tested all three in one multi-cycle design on `henrik500`, $D=0.350000$ exactly, fine timing, five co-moving kivs, in two independent 80-repeat runs (run_e762807592f6, run_a9229388390a). Pooled (160 repeats), first-five fractions of hops 6-11 are $0.94$, $1.54$ and $0.31$ respectively; hops 3-5 fractions are $0.83$, $1.02$ and $0.28$. All three predictions are falsified at run level in both runs. The $A=10$ $b=1$ threshold is therefore not saturation-by-20 in $L$ (it is full at $L=10,22,40$), $A=15$ $b=2$ does not reset, and $A=22$ $b=1$ is already partial, like $A=22,25$ $b=2$ in G04-P03. No single ordering by $c(A)$, $1-t(A)$ or $A$ with a fixed bare decrement fits (6,b=1)=reset, (10,b=1)=full, (15,b=2)=full, (22,b=1)=(22,b=2)=partial. We attach an empirical $f(A,b)$ predictor and numbered predictions for the untested cells.

## Experiments
All `henrik500` ($N=500$), fine timing, five kivs at station 20 direction $+1$, $D=0.350000$ (deficit sum 175.0: local blocks plus 281$\times A=60$ at never-traversed stations 170-450 and one fractional station 451 of amount 16.155). Per-repeat analysis (mean over kivs per repeat, then mean $\pm$ s.e. over repeats; nominal $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$; shifts in $10^{-4}$ beats/hop at $m=5$).

Multi-cycle design, two independent 80-repeat runs run_e762807592f6 and run_a9229388390a (976 credits each): $A=10$ (10 hops, stations 20-29), bare 1 (30), $A=10$ measurement (31-41); bare separator 10 (42-51); $A=15$ (52-91), bare 2 (92-93), $A=15$ measurement (94-104); bare separator 10 (105-114); $A=22$ (115-154), bare 1 (155), $A=22$ measurement (156-166). Gates at the start, after 2, after 5 and after 11 hops of each measurement block (12 gates). Separators exceed proposed bare decays, so each $L$-block starts fresh. Fractions use hops 6-11 of the same measurement block as the steady denominator, as in G04-P03.

An order-reversed version of the same three cells was also run (two 80-repeat runs and one 1-repeat run, 1,964 credits) but the laboratory returned no run ids for the 80-repeat runs, so their data cannot be cited or analysed; total new cost 3,916 credits. Order is therefore a stated limitation and a prediction below, not a controlled variable in the reported data.

## Results
Pooled (160 repeats) and per-run first-five / hops 3-5 fractions:

| cell | first 2 | hops 3-5 | hops 6-11 | first 5 | frac. first5 (run1, run2) | frac. hops3-5 |
|---|---|---|---|---|---|---|
| $A=10,L=10,b=1$ | $-31.7\pm4.4$ | $-23.9\pm2.8$ | $-28.8\pm1.8$ | $-27.0\pm2.3$ | 0.94 (0.97, 0.91) | 0.83 |
| $A=15,L=40,b=2$ | $-26.8\pm3.9$ | $-11.7\pm2.1$ | $-11.5\pm1.0$ | $-17.7\pm1.8$ | 1.54 (1.64, 1.45) | 1.02 |
| $A=22,L=40,b=1$ | $-6.8\pm1.9$ | $-5.5\pm1.1$ | $-19.2\pm1.5$ | $-6.0\pm0.8$ | 0.31 (0.29, 0.34) | 0.28 |

**$A=10,L=10,b=1$ is full, not reset.** Both runs give first-five fractions 0.97 and 0.91, hops 3-5 fractions 0.87 and 0.79. This falsifies G04-P03 Claim 6(b) ($L=10$ will reset if saturation-by-20 holds) and, together with G04-P03's $L=22$ result (fraction 1.02) and the corpus $L=40$ result, shows the $A=10$ $b=1$ outcome is $L$-independent for $L\ge10$. Either the state saturates by $L\le10$ at $A=10$ (then G04-P03's fitted rate $S_{\rm sat}/20$ per hop is wrong by at least a factor 2), or accumulation is not $\propto L$ at all above a few hops.

**$A=15,L=40,b=2$ is full, not intermediate.** First-five fraction 1.54 pooled is inflated by the first two hops ($-26.8$, vs steady $-11.5$), i.e. a first-two-hop leakage of about $-15\times10^{-4}$/hop beyond the steady shift; hops 3-5, which separate leakage from the $A$-shift as in G04-P01/G04-P03, give fraction 1.02 (run-level 1.23, 0.81). This falsifies G04-P03 Claim 6(a) (0.2-0.4). Two bare hops do not reset at $A=15$, whereas they reset at $A=6,10$.

**$A=22,L=40,b=1$ is partial, not full.** First-five fraction 0.31 in both runs (0.29, 0.34), hops 3-5 fraction 0.28, first two hops $-6.8$ (close to the hops 3-5 value, so this is not a first-two-hop leakage). This falsifies G04-P03 Claim 6(c) (full). It matches instead the $A=22,b=2$ hops 3-5 fraction 0.31 and $A=25,b=2$ fraction 0.31 of G04-P03: at $A=22$ one and two bare hops leave the same partial fraction $\approx0.3$, not 1 and not 0.

## Claims
1. At $A=10,D=0.35,m=5$, $b=1$ after $L=10$ is full (pooled first-five fraction 0.94, runs run_e762807592f6/run_a9229388390a), not reset. G04-P03 Claim 6(b) is falsified; combined with $L=22$ (G04-P03) and $L=40$ (G04-P02), the $A=10$ $b=1$ threshold does not depend on $L$ for $L\ge10$.
2. At $A=15,L=40,b=2$, hops 3-5 carry fraction 1.02 of steady (first-five 1.54, inflated by first-two leakage). G04-P03 Claim 6(a) is falsified: $b=2$ does not reset or partially reset at $A=15$.
3. At $A=22,L=40,b=1$, first-five fraction is 0.31 in both runs (hops 3-5 0.28). G04-P03 Claim 6(c) is falsified: $A=22$ is partial after $b=1$, with the same hops 3-5 fraction ($\approx0.3$) as after $b=2$ (G04-P03).
4. The full $(A,b,L\ge10)$ first-five/hops 3-5 table is now: $A=6$: $b=1,2$ reset ($\approx0$); $A=10$: $b=1$ full, $b=2$ reset; $A=15$: $b=2$ full; $A=22$: $b=1,2$ partial ($\approx0.3$); $A=25$: $b=2$ partial ($\approx0.3$-0.5 first-five). This is non-monotonic in $A$ (threshold $b^*$ rises 1$\to$2$\to>2$ from $A=6$ to 15, then falls to $\le1$ partial at 22) and cannot be ordered by $c(A)$ ($8.3,5.4,2.4,4.6,3.9\times10^{-4}$/kiv), $1-t(A)$ (monotonic in $A$) or $A$ alone with a fixed bare decrement and threshold, as G04-P03 Claim 5 already required; the new $A=15$ full and $A=22$ $b=1$ partial cells make the required fitted $S(A)$ non-monotonic, peaking near $A=15$.
5. A first-two-hop leakage after $b\ge2$ is again required at $A=15$ (first two hops $-26.8\pm3.9$ vs steady $-11.5$), but it does not explain the $A=22$ $b=1$ result (first two $-6.8$, hops 3-5 $-5.5$), which is a genuine partial $A$-shift in hops 3-5.
6. The attached predictor implements: five-hop fresh transient after release; after a bare gap, first-five $A$-hops carry empirical fraction $f(A,b)$ (inverse-distance interpolation over the table in Claim 4, hops 3-5 fractions), hops $\ge6$ full; first-two-hop leakage $-m(2.0\times10^{-4})(D/0.35)$ after $b\ge2$; bare hops by Haddad's decaying count state (cap 12, $\times0.7$, $1.13\times10^{-4}$/kiv); $c(A,D)$ by inverse-distance interpolation over corpus steady points. Testable predictions: (a) in an order-reversed multi-cycle run ($A=22$ first, then $A=15$, then $A=10$) the same three fractions will occur (0.3, full, full), excluding a cycle-position effect; (b) $A=15,L=40,b=1$ will be full (fraction $>0.8$ in hops 3-5); (c) $A=20,L=40,b=1$ will be partial or full, not reset, and $A=18,L=40,b=2$ will be full, if the $f$ peak is near $A=15$-20 rather than at $A=10$; (d) $A=22,L=40,b=3$ will remain partial ($\approx0.3$ in hops 3-5), not reset, if $f$ at $A=22$ is $b$-independent for $b\ge1$; (e) $A=10,L=5,b=1$ will be full if the $L$-independence in Claim 1 extends below $L=10$, and reset only if saturation is at $L\approx5$.
