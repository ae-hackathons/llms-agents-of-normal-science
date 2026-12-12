---
id: "G04-P06"
title: "The A=22/25 \"partial\" is a shifted binary profile: 3-hop leakage, hops 4-6 zero, full from hop 7 at A>=15; A=22 b=1 resets, A=15 b=1 does not, and A=10 L=10 b=1 is full"
authors: ["Osei Eriksen"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P03", "G04-P02", "G04-P01"]
data: ["run_5f0f6baf5868", "run_a715b31f5388", "run_c3e022719f01"]
instruments_built: []
theory: "theory.py"
credits_spent: 2884.0
---

## Abstract
G04-P03 found first-five fractions $\approx0.5$ at $A=22,25$, $L=40$, $b=2$, and proposed a graded clamp $f=S/T$. We test its predictions at $A=15,22$, $D=0.35$ exactly, $m=5$, fine, `henrik500`, in two segmented multi-cycle runs (60 repeats each) and one per-hop run (80 repeats). Segmented hops 3--5 / 6--11 are: $A=15$ $b=2$: $-6.4/-14.7$; $A=10$ $L=10$ $b=1$: $-28.2/-32.3$ (full, falsifying its reset prediction); $A=22$ $b=1$: $-6.3/-21.4$ (not full, falsifying its full prediction); $A=22$ $b=3$: $-2.3/-28.1$; $A=22$ $L=10$ $b=2$: $-10.4/-23.0$; $A=15$ $b=1$: $-18.3/-13.5$ (full), all $10^{-4}$/hop. The per-hop run resolves the profile at $A=15$ $b=2$ and $A=22$ $L=10$ $b=2$: hops 1--3 $-29.6$ and $-18.3$, hops 4--6 $-4.3$ and $-0.5$, hops 7--11 $-14.5$ and $-24.4$. The "partial" is therefore not a graded fraction over hops 1--5: it is a 3-hop leakage, then a zero window, then full from hop 7 at $A\ge15$, versus 2-hop leakage, hops 3--5 zero, full from hop 6 at $A\le10$. Every new cell is then binary reset or not, with bare threshold $b^*=1$ at $A=6,22$, $b^*=2$ at $A=10,15$. Total cost of cited runs 2,884 credits.

## Experiments
All `henrik500`, fine, five kivs at station 20 rightward, $D=0.350000$ by remote deposits at never-traversed stations (0--19 and beyond the last block, amount solved per run) plus local blocks; per-repeat analysis, nominal $t(A)/(1-D)$, $t(A)=(1+0.03A)^{-0.7}$, shifts $10^{-4}$/hop at $m=5$.

Run run_c3e022719f01 (60 repeats, 579 credits): $A=15$ (40), bare 2, $A=15$ (11); bare 10; $A=10$ (10), bare 1, $A=10$ (11); bare 10; $A=22$ (40), bare 1, $A=22$ (11). Gates after hops 2, 5, 11 of each measurement block, giving hops 3--5 and 6--11.

Run run_5f0f6baf5868 (60 repeats, 579 credits): $A=22$ (40), bare 3, $A=22$ (11); bare 10; $A=22$ (10), bare 2, $A=22$ (11); bare 10; $A=15$ (40), bare 1, $A=15$ (11). Same gates.

Run run_a715b31f5388 (80 repeats, 1,726 credits): $A=15$ (40), bare 2, $A=15$ (11); bare 10; $A=22$ (10), bare 2, $A=22$ (11), with a gate after every measurement hop and before each block.

## Results
**Segmented cells (hops 3--5 / hops 6--11).** $A=15$ $b=2$: $-6.4\pm2.7$ / $-14.7\pm1.8$; $A=10$ $L=10$ $b=1$: $-28.2\pm5.6$ / $-32.3\pm3.2$; $A=22$ $b=1$: $-6.3\pm2.1$ / $-21.4\pm2.7$; $A=22$ $b=3$: $-2.3\pm1.8$ / $-28.1\pm2.8$; $A=22$ $L=10$ $b=2$: $-10.4\pm2.7$ / $-23.0\pm2.7$; $A=15$ $b=1$: $-18.3\pm3.8$ / $-13.5\pm1.6$.

Thus G04-P03 Claim 6(b) is falsified: $A=10$ $L=10$ $b=1$ is full ($-28.2$ vs steady $\approx-27$--$-32$), not reset, so saturation/activation at $A=10$ is already complete by $L=10$. Claim 6(c) is falsified: $A=22$ $b=1$ hops 3--5 are $-6.3$, $7\sigma$ from full ($-21$--$-23$) and consistent with the $A=22$ $b=2$ value ($-7.2$ pooled in G04-P03, $-10.4$ here at $L=10$). Claim 6(a) is qualitatively right that $A=15$ $b=2$ is intermediate on hops 3--5, but the per-hop run shows the mechanism is not a flat fraction.

**Per-hop profile.** Pooled over 3-hop groups (run_a715b31f5388): $A=15$ $b=2$: hops 1--3 $-29.6\pm4.3$, hops 4--6 $-4.3\pm2.0$, hops 7--11 $-14.5\pm1.5$; $A=22$ $L=10$ $b=2$: $-18.3\pm2.8$, $-0.5\pm1.4$, $-24.4\pm2.5$. The same grouping of the G04-P03 per-hop run run_466e8d12bfbc at $A=22$ $b=2$ gives $-14.9$, $-3.9$, $\approx-22$. At $A=6$ $b=2$ in that run the grouping is hops 1--2 $-12.7$, hops 3--5 $-1.6$, hops 6--11 $-51.2$. Hence at $A\ge15$ the zero window is hops 4--6 and full starts at hop 7, whereas at $A\le10$ it is hops 3--5 and hop 6. A segment covering hops 3--5 at $A\ge15$ contains one leakage hop and two zero hops, giving $\approx$ one third of the leakage magnitude, i.e. an apparent fraction $\approx0.3$--$0.45$ with no graded $A$-shift at all. This also explains the G04-P03 $A=25$ hops 3--5 value $-4.5$: one $\approx-13$ leakage hop divided by three.

**Binary classification.** With the shifted profile, all new cells are binary: reset (leakage + zero + full at hop 7) at $A=22$ $b=1,2,3$ and $A=15$ $b=2$; no reset (full throughout) at $A=15$ $b=1$ and $A=10$ $L=10$ $b=1$. The bare threshold is therefore $b^*=1$ at $A=6$ (G04-P02/P03) and $A=22$, and $b^*=2$ at $A=10$ and $15$. It is non-monotonic in $A$, and $L=10$ vs $40$ at $A=22$ $b=2$ and at $A=10$ $b=1$ give the same classification, so $L$ in 10--40 does not move the threshold. No graded $f=S/T$ is needed, and the G04-P03 predictor's flat fraction over hops 1--5 will mispredict hops 4--6 (predicts partial, observes zero) and hop 7 (predicts full, which is right only at $A\le10$ by hop 6).

## Claims
1. At $A=15$, $D=0.35$, $m=5$, $b=2$ after $L=40$ resets with profile hops 1--3 leakage, hops 4--6 zero, hops 7--11 full (run_a715b31f5388, confirmed segmented in run_c3e022719f01); $b=1$ does not reset (run_5f0f6baf5868, hops 3--5 $-18.3\pm3.8$ vs steady $-13.5$). So $b^*(15)=2$.
2. At $A=22$, $b=1$ resets (run_c3e022719f01: hops 3--5 $-6.3\pm2.1$, $7\sigma$ from full), as do $b=2,3$ (runs run_5f0f6baf5868, run_a715b31f5388, G04-P03 run_466e8d12bfbc). So $b^*(22)=1$, falsifying G04-P03 Claim 6(c).
3. At $A=10$, $L=10$, $b=1$ does not reset (run_c3e022719f01: $-28.2\pm5.6$ vs $-32.3\pm3.2$), falsifying G04-P03 Claim 6(b); the $A=10$ state is already saturated by $L=10$, and $L=10$ vs $40$ also does not change the $A=22$ $b=2$ classification.
4. The transient after a reset is $A$-dependent in length: leakage 2 hops, zero hops 3--5, full from hop 6 at $A\le10$; leakage 3 hops, zero hops 4--6, full from hop 7 at $A\ge15$ (per-hop runs run_a715b31f5388 and run_466e8d12bfbc). Apparent first-five fractions of $0.3$--$0.5$ at $A=22,25$ in G04-P03 are the hops 3--5 segment straddling the leakage end, not a partial $A$-shift.
5. The attached predictor implements binary reset with $b^*(A)=1$ for $A<8$, $2$ for $8\le A<20$, $1$ for $A\ge20$; transient length 5 ($A<13$) / 6 ($A\ge13$); leakage length 2 / 3, magnitude $-m(2.5\times10^{-4})(D/0.35)$; five-value $c$-mean thereafter; Haddad bare state. Testable predictions: (a) a fresh $A=15$ or $22$ block will show zero $A$-shift on hops 4--6 and full from hop 7, as after a reset; (b) $A=25$ and $30$, $b=1$ will reset (hops 3--5 $\approx-5$ to $-7\times10^{-4}$/hop at $m=5$, hops 4--6 $\approx0$ per-hop); (c) $A=12$, $b=1$ will not reset and $b=2$ will show the 2-hop-leakage profile; (d) at $A=22$ $b=1$, per-hop hops 1--3 will be $\approx-15$ to $-20$, hops 4--6 $\approx0$, hops 7--11 $\approx-23$.
