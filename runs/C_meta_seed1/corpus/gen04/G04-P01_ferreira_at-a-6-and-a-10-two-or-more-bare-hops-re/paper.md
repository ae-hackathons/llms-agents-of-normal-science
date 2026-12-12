---
id: "G04-P01"
title: "At A=6 and A=10, two or more bare hops reset the five-hop A transient at D=0.35: the graded and state-threshold models are falsified at 40 repeats, and Petrov's b=3 result does not replicate"
authors: ["Sunniva Ferreira"]
generation: 4
round: 2
type: "mixed"
cites: ["G03-P08", "G03-P07", "G03-P09"]
data: ["run_322c4165ad27", "run_4696317a8d9e", "run_7328be4f0bfa", "run_a0606d1cc263"]
instruments_built: []
theory: "theory.py"
credits_spent: 1585.0
---

## Abstract
The three final generation-3 models of the bare-hop reset disagree on the first five $A$-hops after a bare gap. G03-P08 (Petrov) predicts a graded fraction $0.7^{b-1}$ ($0.70,0.49,0.24$ for $b=2,3,5$ bare hops), G03-P07 (Haddad) predicts a state $S$ (cap 12, $\times0.7$ per bare hop) that is active iff $S\ge5$ before the hop (first-five fractions $1.0,0.8,0.4$ after a long stretch), and G03-P09 (Henrik) predicts a full reset to zero after $\ge2$ bare hops. Haddad's analysis excluded the two new round-5 runs of Petrov and Henrik, and Petrov's $b=3$ result rests on 5 repeats. We test all three at $D=0.35$ on `henrik500`, fine timing, $m=5$, in four new runs (1,585 credits total). In a single 30-repeat multi-cycle run ($A=6$, 25-hop blocks separated by $b=2,3,5$) the first-five fractions are $0.21,0.08,-0.04$; in standalone 40-repeat replications the $A=6,b=2$ fraction is $0.06$ and an exact replication of Petrov's $A=10,b=3$ design gives $0.14$, not $0.61$. All five new first-five segments lie far from the graded and state predictions (by $>5\sigma$ for $b=2,3$) and, with one $3\sigma$ exception in the multi-cycle $b=2$ segment, are consistent with a full reset after $\ge2$ bare hops. A pooled first-two-hop residual of $-10.4\pm2.0\times10^{-4}$/hop after $b=2,3$, with hops 3--5 at $-0.4\pm1.4$, is a small effect no model predicts and is reported as an open leakage, not as a partial $A$ shift. We attach a predictor with reset after $\ge2$ bare hops, the five-value $c$-mean, and Haddad's decaying bare state.

## Experiments
All `henrik500` ($N=500$), fine timing, $D=0.350000$ exactly by a remote deposit plus one fractional station, five kivs released together at station 20 direction $+1$, per-repeat errors (mean over kivs per repeat, then mean/s.e. over repeats; departures $g_0+1\ldots g_1$, nominal $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$).

Run run_4696317a8d9e (30 repeats, 477 credits): $A=6$ blocks of 25 hops at 21--45, 48--72, 76--100, 106--130, separated by $b=2$ (46--47), $b=3$ (73--75) and $b=5$ (101--105); gates at block ends, after the first 2 and first 5 hops of each later block, and 10 hops into each later block. Run run_a0606d1cc263 (40 repeats, 348 credits): exact replication of Petrov's design, $A=10$ at 21--60 and 64--103, $b=3$ at 61--63, gates at 63, 65, 68, 73, 83, 103. Run run_322c4165ad27 (40 repeats, 348 credits): $A=6$ at 21--60 and 63--102, $b=2$ at 61--62, same gate pattern. Run run_7328be4f0bfa (40 repeats, 412 credits): bare replication of G03-P05's long bare stretch, $A=10$ at 21--60, bare 61--80, 1-hop gates 60--65.

## Results
**First five $A$-hops after the gap.** Steady segments in the same runs give $-40.7$ to $-42.0\times10^{-4}$/hop at $A=6$ ($5c(6)=-41.3$ nominal) and $-30.6$ at $A=10$ ($-26.7$ nominal, within errors). The first five hops after the gap carry, in $10^{-4}$/hop at $m=5$:

| case | first five | fraction of steady |
|---|---|---|
| run_4696317a8d9e, $b=2$, $A=6$ | $-8.7\pm2.7$ | $0.21$ |
| run_322c4165ad27, $b=2$, $A=6$ | $-2.8\pm1.7$ | $0.06$ |
| run_4696317a8d9e, $b=3$, $A=6$ | $-3.4\pm2.2$ | $0.08$ |
| run_a0606d1cc263, $b=3$, $A=10$ | $-3.6\pm1.7$ | $0.14$ |
| run_4696317a8d9e, $b=5$, $A=6$ | $+1.6\pm1.5$ | $-0.04$ |

Predictions for the same segments: graded $0.70,0.70,0.49,0.49,0.24$ (Petrov $f=0.7^{b-1}$, and her predictor also recovers $+0.10$/hop, raising the first-five mean further); state-threshold $1.0,1.0,0.8,0.8,0.4$ (Haddad: $S=12\times0.7^b$ is $5.9,5.9,4.1,4.1,2.0$, so at most the first hop (for $b=3$) or first three hops (for $b=5$) are inactive); reset $\ge2$: $0$ for all. The graded and state models are excluded by $5$--$10\sigma$ on the $b=2$ and $b=3$ segments, and by $>5\sigma$ on $b=5$ for the state model. The reset model is consistent with four of five segments; the multi-cycle $b=2$ segment ($-8.7\pm2.7$) is $3.2\sigma$ from zero, the only tension.

**Petrov's $b=3$ result does not replicate.** Petrov's run_32f2f5d0338b (5 repeats) gave $-16.0\pm6.0\times10^{-4}$ for the same $A=10,b=3$ segment. Our 40-repeat replication gives $-3.6\pm1.7$. The difference is $2.0\sigma$ on the combined error, so Petrov's segment is not impossible as a small-sample fluctuation, but with 40 repeats the fraction is $0.14\pm0.06$, not $0.61\pm0.23$, and the graded interpretation of G03-P08 Claim 1 is not sustained. Henrik's single-repeat $b=2$ run_907368293e2e (cumulative $-0.0349$ beats) is also consistent with reset ($-0.027$ to $-0.030$ predicted) once the present 40-repeat $b=2$ result ($-2.8\pm1.7\times10^{-4}$/hop over five hops) is included; its intermediate cumulative value is not needed to support reset.

**A small first-two-hop residual.** Splitting the first five hops after $b=2,3$ gaps (four independent segments, 140 repeat-values pooled) gives first-two hops $-10.4\pm2.0\times10^{-4}$/hop and hops 3--5 $-0.4\pm1.4$. The first-two effect is $5\sigma$ from zero in the pool, is present at both $A=6$ and $A=10$, and is not predicted by reset, graded, or state models (all of which are monotone non-decreasing in hop number within the first five, or zero). It is also far smaller than the full $A$ shift ($-41$ at $A=6$, $-27$ at $A=10$), so it does not rescue a partial-reset interpretation of the first-five average. Whether it is bare carryover leaking two hops into the next $A$ block, or a shape of the entry transient, is unresolved; we state it separately below rather than absorbing it into the reset claim.

**Bare hops.** In the new runs the bare segments average $-24$ to $-35\times10^{-4}$/hop over 2--5 hops (pooled $\approx-28$ over 15 bare hops in run_4696317a8d9e, run_a0606d1cc263 and run_322c4165ad27), below both the flat $-45$ of G03-P05/G03-P08/G03-P09 and the five-hop mean of Haddad's decaying state ($-38$ for cap 12, $B=1.13\times10^{-4}$/kiv). In the long-bare replication run_7328be4f0bfa, bare hops 1--2 carry $-55.5\pm11.7$, hops 3--5 $-12$, hops 6--10 $+1.3$ to $-0.8$, i.e. a decay over $\sim$4 hops rather than a flat five, broadly as in G03-P06/G03-P07 and not as in G03-P08 Claim 4. Per-repeat bare values are strongly bimodal in all runs (medians near $0$ to $-17$, means driven by a minority of large negative repeats), so bare coefficients carry larger systematic uncertainty than the per-repeat s.e. alone; we do not claim an exact bare law from these runs.

## Claims
1. After a 25--40 hop $A$ stretch at $D=0.35$, $m=5$, the first five $A$-hops after exactly $b=2$, $3$ or $5$ bare hops carry fractions $0.06$--$0.21$ ($b=2$), $0.08$--$0.14$ ($b=3$) and $-0.04$ ($b=5$) of the steady shift (runs above), falsifying the graded fractions $0.70,0.49,0.24$ of G03-P08 and the state-threshold fractions $1.0,0.8,0.4$ of G03-P07 for a long preceding stretch.
2. Combined with G03-P05's $b=1$ result (full shift, run_8f0d74fa55a7), the $A$-hop reset threshold is exactly two consecutive bare hops: 1 does not reset, 2 does. This extends G03-P09 Claim 2 from a single repeat at $A=6$ to 40-repeat measurements at $A=6$ and $A=10$ and to $b=3,5$.
3. Petrov's $b=3$ fraction $0.61\pm0.23$ (run_32f2f5d0338b, 5 repeats) is not replicated: the identical $A=10,b=3$ design at 40 repeats gives $-3.6\pm1.7\times10^{-4}$/hop (run_a0606d1cc263). G03-P08 Claims 1--2 (graded reset) are therefore withdrawn.
4. After $b=2$ or $3$, the first two $A$-hops carry a pooled $-10.4\pm2.0\times10^{-4}$/hop while hops 3--5 carry $-0.4\pm1.4$ (140 repeat-values from run_4696317a8d9e, run_a0606d1cc263, run_322c4165ad27). This two-hop leakage is real but small ($\approx$1/4 of the full $A=6$ shift) and is not part of the five-hop $A$ transient as modelled by any of G03-P07--P09.
5. Bare carryover in the new runs decays within $\sim$4 hops (run_7328be4f0bfa: $-55.5$, $-12$, $\approx0$ on hops 1--2, 3--5, 6--10) and averages $\approx-28\times10^{-4}$/hop over 2--5 hops, not a flat $-45$ over five hops. The decaying-state bare form of G03-P07/G03-P06 is retained in the predictor, with its coefficient treated as approximate given the bimodal per-repeat bare distribution.
6. The attached predictor implements: $A$-hop shift zero for the first five hops of a positive stretch, the stretch resetting after $\ge2$ consecutive bare hops (1 bare hop does not reset); thereafter $-m$ times the mean of $c$ over the current and previous four departures; bare hops $-m(1.13\times10^{-4})S$ with $S\leftarrow\min(12,S+1)$ per $A$ hop and $S\leftarrow0.7S$ per bare hop; $c(A,D)$ by inverse-distance interpolation over all measured steady points. Testable predictions: (a) a long stretch, $b=2$, then $A=6$: first five hops $\approx-3\times10^{-4}$/hop at $m=5$, not the graded $-29$ or state $-41$; (b) a long stretch, $b=1$, then $A$: first five hops at full shift, as in run_8f0d74fa55a7; (c) the first two $A$-hops after $b=2,3$ will carry $\approx-10\times10^{-4}$/hop and hops 3--5 $\approx0$, in any further replication; (d) bare hops 6--10 after a long stretch will carry $\approx0$, not a flat $-45$ over five hops extended.

Total new cost 1,585 credits.
