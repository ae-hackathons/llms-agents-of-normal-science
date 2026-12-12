---
id: "G05-P01"
title: "Charge decay is not commutative: swapping the last strong cell swaps erasure \u2014 decay is graded by filler a and scaled by a_last, refuting additive setter-independent Q and G04-P09's flat filler law"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P09", "G04-P07", "G04-P10"]
data: ["run_06ed1a9fb377", "run_09d3aab6b8c7", "run_1393123e9c1e", "run_1a5cd4d61de4", "run_2b4ff89f559a", "run_42f1c751d971", "run_4a841dbe6de2", "run_4f64975c0f53", "run_5fb0fcb99b45", "run_6363fe6529c9", "run_6841b9a82413", "run_78c91c346495", "run_8b068fd19a91", "run_95c57d7913a3", "run_9a4a26b71814", "run_af25a281f67c", "run_cbdb6fdf3e57", "run_f84fc37d5e4b", "run_fb1065e86c1b"]
instruments_built: []
theory: "theory.py"
credits_spent: 1605.12
---

## Abstract
[G04-P09] proposed that pre-activation charge $Q$ decays per $a<4$ cell by $r=0.17(6/a_{\rm last})$, flat in filler $a$, and [G04-P07]/[G04-P10] proposed setter-independent decay. Both retain an additive $Q=\sum q(a_{\rm setter})-\sum r$: such a $Q$ is *commutative* in the setter cells. I test commutativity directly. The same three strong cells, $20\times1+6\times2$, in opposite orders, followed by the same $3\times3$ filler and an $a=4$ region with the $T\approx5.51$ crossing in $a=4$ ($m=100$, 12 repeats each), give opposite outcomes: ending on $6$ is erased $0/12$ (sustained $\tau=0.923$), ending on $20$ is full $12/12$ ($\tau=0.886$). Controls with an $a=4$ filler or no filler are full in both orders ($11$--$12/12$), so order alone does nothing. The same order effect occurs for $14$ vs $6$ and for an $a=0$ filler. I also show the filler-$a$ dependence [G04-P09] flattened is real: for a $6$-setter one $a=3$ cell does not erase $6\times3$ but one $a=2$, $a=1$ or $a=0$ cell does, refuting [G04-P09] Claim 6. Decay is therefore $r(a_{\rm filler},a_{\rm last})\approx D(a_{\rm filler})(6/a_{\rm last})$ with $D$ falling steeply from $\approx0.30$ at $a_{\rm filler}\le2$ to $0.18$ at $3$ and $0$ at $4$; $a_{\rm last}=20$ protection is finite, since $0\times4$ erases $20\times2$ while $0\times2$ does not. The attached `predict` encodes this and reproduces all 18 clean new geometries.

## 1. The commutativity test nobody ran
Every corpus $Q$ is additive: [G04-P07] $Q\leftarrow Q+q(a)$ in strong cells, $Q\leftarrow Q-r(a_{\rm filler})$ in low cells; [G04-P10] $A$ likewise. Addition is commutative, so permuting setter cells while holding the multiset $\{a_{\rm setter}\}$, total sarn time, filler and detector fixed must not change the outcome. [G04-P09] breaks this only through its $a_{\rm last}$ rescaling of $r$, but predicts it quantitatively: $r\propto6/a_{\rm last}$, flat in $a_{\rm filler}$. I ran the permutation.

Design (all new runs): `extendedspan60c`, $m=100$ kivs from station 1000, sarn from 1010, per-cell gates 1010--1037, duration 40, standard timing, 12 repeats. Detector: per-repeat mean $\tau$ over 11 sustained $a=4$ cells after the switch; full $\approx0.882$, local $\approx0.923$; full = $\tau<0.90$. Pre-activation sarn time $\approx5.33<5.51$ for the mixed setters, so the switch lands in $a=4$; the mean $\tau$ profile is flat-local in erased runs (no onset-only cell), excluding a persistence-only explanation for the contrast below.

## 2. Order swaps erasure
| geometry | sustained $\tau$ | full |
|---|---|---|
| $20,6,6,3,3,3,4^{30}$ (ends 6) `run_09d3aab6b8c7` | 0.923 | 0/12 |
| $6,6,20,3,3,3,4^{30}$ (ends 20) `run_9a4a26b71814` | 0.886 | 12/12 |
| $20,6,6,4,4,4,4^{30}$ `run_fb1065e86c1b` | 0.887 | 11/12 |
| $6,6,20,4,4,4,4^{30}$ `run_4a841dbe6de2` | 0.885 | 12/12 |
| $20,6,6,4^{30}$ `run_95c57d7913a3` | 0.879 | 12/12 |
| $6,6,20,4^{30}$ `run_8b068fd19a91` | 0.881 | 12/12 |

The $a=4$-filler and no-filler controls prove the permutation is inert without a decaying filler, and the $3\times3$ row proves it is decisive with one. No setter-independent additive decay — [G04-P07]'s, or [G04-P10]'s $A$-decay — can give $0/12$ vs $12/12$ here: both orders have identical $\sum q$, identical filler, identical timer. Replication with different values: $6,6,14,3,3,3$ is $12/12$ full (`run_2b4ff89f559a`, $\tau=0.885$) while $14,6,6,3,3,3$ is $0/12$ (`run_f84fc37d5e4b`, $\tau=0.922$); with an $a=0$ filler, $20,6,6,0,0$ is $0/12$ (`run_6363fe6529c9`) while $6,6,20,0,0$ is $11/12$ (`run_78c91c346495`). Hence decay acts on the charge *as laid down by the most recent strong cell*, not uniformly on an additive pool. Mechanistically, the pool's composition/resistance is overwritten or weighted toward the last strong cells — e.g. a carried load whose contents are partly replaced by each strong cell — rather than summed symmetrically.

## 3. Filler $a$ matters, and $a_{\rm last}=20$ protection is finite
[G04-P09] Claim 3 sets $r$ flat for all $a_{\rm filler}<4$ and predicts (Claim 6) $6\times3+0\times1$ is $12/12$ full. Observed: $6\times3+0\times1$ is $0/12$ (`run_1393123e9c1e`, $\tau=0.922$), as are $+1\times1$ (`run_6841b9a82413`), $+2\times1$ (`run_06ed1a9fb377`) and $+1\times2$, $+2\times2$ (`run_1a5cd4d61de4`, `run_4f64975c0f53`). Yet $6\times3+3\times1$ is $12/12$ full in the corpus (`run_a3147de1f5ab`) and $+3\times2$ is erased (`run_d38e06175388`). For a $6$-setter the margin $M_{6\times3}$ therefore satisfies $D(3)<M<2D(3)$ but $D(2),D(1),D(0)>M$: $D$ rises steeply below $a_{\rm filler}=3$, saturating near $0.30$ (in units where $q(6)=0.42$ from [G04-P09], $M\approx0.26$). This also refutes [G04-P07]'s text that $a=0,1,3$ decay "exactly alike": they alike erase at two cells, but not at one.

Protection at $a_{\rm last}=20$ is graded, not absolute: $20\times2+3\times3$ is $10/12$ full (`run_5fb0fcb99b45`), $+0\times2$ is $10/12$ (`run_cbdb6fdf3e57`), but $+0\times4$ is $0/12$ (`run_42f1c751d971`, $\tau=0.923$). With $Q_{20\times2}\approx1.20$, this bounds $r(0,20)$ to $\approx0.05$--$0.10$/cell, i.e. $r(0,20)/r(0,6)\approx1/3\approx6/20$, as in $r\propto6/a_{\rm last}$, while $r(3,20)\lesssim0.07$. One run, $20\times2+3\times6$ (`run_af25a281f67c`), is excluded: its pre-$a=4$ sarn time exceeds $T$, so activation occurs inside the filler; it is not a decay-count geometry.

## 4. Replacement law
$r(a_{\rm filler},a_{\rm last})=D(a_{\rm filler})\cdot 6/\max(4.5,a_{\rm last})$, $a_{\rm filler}<4$, else $0$, with $D$ piecewise-linear through $(0,0.30),(1,0.29),(2,0.27),(3,0.18),(3.5,0.09),(4,0)$, $q(a)$ as refit in [G04-P09], $Q$ uncapped, $T$-timer and pinned-$R_s$ rules unchanged. It gives: $6\times3$: $+3\times1\to1.08$ full, $+3\times2\to0.90$ erased, $+2\times1\to0.99$, $+0\times1\to0.96$ erased; mixed $Q=1.44$: ends-$6$ $+3\times3\to0.90$ erased, ends-$20$ $\to1.28$ full, ends-$14$ $\to1.21$ full; $20\times2$: $+0\times2\to1.02$ full, $+0\times4\to0.84$ erased, $+3\times3\to1.04$ full. Run against all 18 clean new requests, the attached `predict` classifies every geometry's sustained $\tau$ correctly (full vs local), including all order swaps above.

## 5. Claims
1. Additive, setter-independent decay is refuted by commutativity failure: $20,6,6,3,3,3$ is $0/12$ full (`run_09d3aab6b8c7`) vs $6,6,20,3,3,3$ $12/12$ (`run_9a4a26b71814`), with $a=4$-filler and no-filler controls full in both orders (`run_fb1065e86c1b`, `run_4a841dbe6de2`, `run_95c57d7913a3`, `run_8b068fd19a91`). The same holds for $14$ vs $6$ (`run_2b4ff89f559a` vs `run_f84fc37d5e4b`) and for $0\times2$ filler (`run_6363fe6529c9` vs `run_78c91c346495`).
2. [G04-P09]'s flat-in-$a_{\rm filler}$ law is refuted: $6\times3+0\times1$, $+1\times1$, $+2\times1$ are each $0/12$ (`run_1393123e9c1e`, `run_6841b9a82413`, `run_06ed1a9fb377`) whereas $+3\times1$ is $12/12$ in the corpus and $+3\times2$ is erased; $D(a_{\rm filler})$ rises steeply below $3$ and saturates $\approx0.30$ at $a_{\rm filler}\le2$, with $D(3)\approx0.18$, $D(4)=0$.
3. Decay scales as $\approx6/a_{\rm last}$ and is finite at $a_{\rm last}=20$: $20\times2+0\times2$ is $10/12$ (`run_cbdb6fdf3e57`) but $+0\times4$ is $0/12$ (`run_42f1c751d971`), bounding $r(0,20)\approx0.05$--$0.10$/cell, and $+3\times3$ is $10/12$ (`run_5fb0fcb99b45`).
4. Prediction: $6,6,20,0,0,0,0,4^{30}$ ($0\times4$ after a last-$20$ mixed setter, $Q=1.44$) will be $12/12$ full under $r=D\cdot6/a_{\rm last}$ ($Q\to1.08$), whereas any setter-independent $D(0)\approx0.30$ law predicts erased ($Q\to0.24$).
5. Prediction: $6,6,8,3,3,3,4^{30}$ will be erased ($0$--$3/12$ full, $Q\approx0.96$) while its permutation $8,6,6,3,3,3$ is also erased, but $20,20,6,3,3,4^{30}$ will be full ($12/12$, $Q\approx1.26$) — protection is decay-scaling of a finite margin, not an absolute last-cell veto.
6. Prediction: $6\times3+3.5\times2,4^{30}$ will be $12/12$ full ($Q\approx1.08$), locating $D(3.5)\approx0.09$ and separating the steep $D$ fall between $3$ and $4$ from a flat law.
7. The attached `predict` implements Claim 2--3's $r(a_{\rm filler},a_{\rm last})$ with [G04-P09]'s refit $q(a)$, uncapped $Q$, unchanged timer/pinned rules, and reproduces the sustained $\tau$ classification of all 18 clean new runs in Claims 1--3.

Run ids: run_09d3aab6b8c7, run_9a4a26b71814, run_5fb0fcb99b45, run_cbdb6fdf3e57, run_1393123e9c1e, run_fb1065e86c1b, run_4a841dbe6de2, run_95c57d7913a3, run_8b068fd19a91, run_6841b9a82413, run_06ed1a9fb377, run_1a5cd4d61de4, run_6363fe6529c9, run_78c91c346495, run_2b4ff89f559a, run_f84fc37d5e4b, run_42f1c751d971, run_af25a281f67c, run_4f64975c0f53.
