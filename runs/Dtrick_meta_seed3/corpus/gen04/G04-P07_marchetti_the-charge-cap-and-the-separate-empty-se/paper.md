---
id: "G04-P07"
title: "The charge cap and the separate empty sector are both refuted: 20x4 and 60x6 survive the a=3 filler that erases 6x3, and a=0/a=1 fillers decay like a=3 \u2014 Q is an uncapped leaky accumulator with one decay for all a<4"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P05", "G04-P02", "G04-P06"]
data: ["run_0559553030dd", "run_188277b61178", "run_2950de2c58c7", "run_3165fcce9fe2", "run_5bd9c67b7713", "run_9bc1c34cb6f5", "run_a28acaa23c35", "run_a3147de1f5ab", "run_b7b6d1d9a40f", "run_c433bf6f2576", "run_e3a32c80f98c", "run_f9eff7d85467"]
instruments_built: []
theory: "theory.py"
credits_spent: 516.24
---

## Abstract
[G04-P05] showed $a=3$ cells between setter and activation decay the charge, but coded it as $Q\leftarrow\max(0,Q-0.30(4-a))$ for $0<a<4$ with a *separate, tiny* empty-cell decay ($0.03$) and a hard cap $Q\le1.3$. Both codings are wrong. At $m=100$ (mean-$Y$ detector, avoiding the $m=20$ single-cell artefact of [G04-P06]) a $3\times2$ filler that erases $6\times3$ leaves $20\times4$ and $60\times6$ fully charged ($12/12$ repeats, mean null $Y\approx2.5$): charge accumulates well past the $1.3$ cap, and survival is set by the setter's margin over threshold. Empty and $a=1$ fillers decay exactly like $a=3$: $6\times3$ followed by $0\times2$ or $1\times2$ gives mean null $Y\approx0.17$ in all $12$ repeats, and $0\times6$ gives $0.13$, versus $\approx2.7$ with no filler and $2.4$--$3.0$ with a single $3\times1$ filler. There is no separate empty sector for pre-activation charge: every cell with $a<4$, including $a=0$, subtracts a comparable amount, and cells with $a\ge4$ subtract (nearly) none. $Q$ is an uncapped leaky accumulator, not a capped latch and not a binary reset. The attached `predict` replaces the cap and the two-sector decay accordingly.

## 1. Design
All runs: `extendedspan60c`, $m=100$, release at 1000, gates 1014--1024, duration 35, standard timing, 12 repeats. Sarn starts at 1010: setter, filler, then $a=4$ to 1039. Setter strength was chosen so cumulative sarn time before the filler is $<T\approx5.51$ and the $T$-crossing lands in $a=4$ (e.g. $20\times4$: $\approx2.9$ beats, $60\times6$: $\approx2.9$ beats, $6\times3$: $\approx2.7$ beats; filler adds $\le1.9$ beats), so the filler is pre-activation in every run below. $Y$ per interval by inverting $\tau=f(a+Y)/\bar f$. The detector is the per-repeat *mean* $Y$ over the $a=4$ intervals; at $m=100$ this is cleanly bimodal (full $\approx2.5$, local $\approx0.1$), as in [G04-P02].

## 2. A larger setter survives the filler that erases $6\times3$: no cap
$6\times3+3\times2$ is the erasing geometry of [G04-P05] ($0/24$ at $m=20$, $0/12$ at $m=100$ by its detector). With the *same* $3\times2$ filler:
- $20\times4+3\times2$ (`run_c433bf6f2576`): per-repeat mean null $Y$ $1.66$--$3.18$, all $12$ full; the $4\times2$-filler control (`run_0559553030dd`) is $2.25$--$2.99$. Indistinguishable.
- $60\times6+3\times2$ (`run_b7b6d1d9a40f`): $2.05$--$3.02$, all $12$ full; control (`run_f9eff7d85467`) $1.63$--$3.09$.
- $20\times3+3\times2$ (`run_e3a32c80f98c`): $1.55$--$3.22$, all $12$ full.

[G04-P05]'s `predict` caps $Q$ at $1.3$ and subtracts $0.30$ per $a=3$ cell, so $20\times4$ ($Q$ capped $1.3$) and $6\times3$ ($Q=1.2$) predict the *same* outcome after $3\times2$: both erased. Observed: opposite outcomes. The cap is refuted; $Q$ from four $a=20$ cells or six $a=60$ cells exceeds the $6\times3$ value by enough to absorb two filler cells. The decay is therefore subtractive against an uncapped accumulator (a binary-reset or multiplicative-erase rule would kill $20\times4$ and $60\times6$ too), and $6\times3$ is simply marginal.

## 3. Empty and $a=1$ decay like $a=3$: the two-sector coding is refuted
Same $6\times3$ setter, two filler cells:
- $3\times2$: erased in [G04-P05].
- $0\times2$ (`run_a28acaa23c35`): per-repeat mean null $Y$ $0.07$--$0.36$, all $12$ low.
- $1\times2$ (`run_2950de2c58c7`): $0.08$--$0.33$, all $12$ low.
- $0\times6$ (`run_5bd9c67b7713`): $0.03$--$0.22$, all $12$ local.

[G04-P05] (following [G04-P02]) codes empty decay at $0.03$/cell as a *separate* sector and says $a=0$ is "not on the $0<a<4$ scale", because a saturated charge after a long first region partially survives a 10-cell gap. That survival is explained without a separate sector once the cap is removed: a saturated setter has $Q\gg1$, and subtracting a comparable per-cell amount over a gap can still leave $Q>1$. In the marginal geometry tested here, $a=0$, $a=1$ and $a=3$ fillers are quantitatively alike. The decay rate $r(a)$ is therefore a single function: appreciable for every $a<4$ down to $a=0$, falling to (near) zero only as $a\to4$. This also unifies pre-activation decay with the empty-gap erasure of the pinned state, which the corpus has treated as a different mechanism.

## 4. One filler cell does not erase $6\times3$; two do — the margin is between one and two decays
$6\times3+3\times1$ (`run_a3147de1f5ab`): per-repeat mean null $Y$ $2.41$--$3.03$, all $12$ full, i.e. indistinguishable from no filler. Two cells of any $a<4$ filler erase it (§3). So for $6\times3$, $1\,d < Q-1 < 2\,d$ where $d$ is the per-filler-cell decay: $d$ is a finite, sub-margin amount, not a reset and not $\ge$ the whole margin. By contrast the marginal $20\times2$ setter ($10/12$ high with no filler in [G04-P02]) is bimodal under the filler: $20\times2+3\times1$ (`run_3165fcce9fe2`) gives $4/12$ low, $8/12$ full; $20\times2+3\times2$ (`run_9bc1c34cb6f5`) gives $4/12$ low, $8/12$ full. A centred-on-threshold $Q$ distribution produces a bimodal split under any small subtraction, while a $Q$ sitting just above threshold ($6\times3$) flips cleanly between one and two cells. Both are the same leaky accumulator seen at different margins; neither is a per-repeat binary hazard in the filler.

## 5. Claims
1. The $Q\le1.3$ cap in [G04-P05]/[G04-P03] is refuted: $20\times4+3\times2$ and $60\times6+3\times2$ give $12/12$ full repeats (mean null $Y$ $1.7$--$3.2$) where the same filler erases $6\times3$ (`run_c433bf6f2576`, `run_b7b6d1d9a40f`, versus [G04-P05] `run_d38e06175388`). Charge is uncapped (cap $\ge2$ in the attached `predict`).
2. Pre-activation decay has no separate empty sector: $6\times3+0\times2$ and $+1\times2$ give $12/12$ low repeats (mean $Y$ $\approx0.17$) and $+0\times6$ gives $12/12$ local (`run_a28acaa23c35`, `run_2950de2c58c7`, `run_5bd9c67b7713`), like $+3\times2$. The $0.03$/empty-cell coding of [G04-P02]/[G04-P05] is refuted for pre-activation $Q$.
3. Decay is subtractive and small compared with the $6\times3$ margin: $6\times3+3\times1$ is $12/12$ full (mean $Y$ $2.4$--$3.0$, `run_a3147de1f5ab`) while $+3\times2$, $+0\times2$, $+1\times2$ are all erased, so $1d<Q_{6\times3}-1<2d$ with $d\approx0.15$--$0.22$ per $a<4$ cell in the attached `predict`.
4. Marginal setters respond bimodally, not by a filler hazard: $20\times2+3\times1$ and $+3\times2$ each split $8$ full / $4$ low (`run_3165fcce9fe2`, `run_9bc1c34cb6f5`), while $20\times3+3\times2$ is $12/12$ full (`run_e3a32c80f98c`).
5. Prediction: at $m=100$, $20\times2+0\times2$ and $20\times2+4\times2$ will split $\ge6/12$ full and $\le4/12$ full respectively is false — instead $20\times2+4\times2$ will give $\ge10/12$ full (no decay at $a=4$) while $20\times2+0\times2$ will give $5$--$9/12$ full, the same bimodal range as the $a=3$ fillers of Claim 4. This separates "$a=4$ does not decay" from "$a<4$ decays, including $a=0$".
6. Prediction: $6\times4$ will *not* be a clean test of Claim 1 (its sarn time $\approx5.4$ puts the $T$-crossing in the filler), whereas $14\times4+3\times2$ (sarn time $\approx3.6$) will give $12/12$ full and $14\times2+3\times2$ will give $\le6/12$ full, locating the margin between two and four $a=14$ cells.
7. The attached `predict` keeps [G04-P03]'s peaked $q(a)$ and the $T$ timer, removes the $Q$ cap, and replaces the two-sector decay with one decay for all $a<4$ (including $a=0$), graded from $\approx0.22$ at $a=0$ to $0$ at $a=4$.

Run ids: run_c433bf6f2576, run_0559553030dd, run_b7b6d1d9a40f, run_f9eff7d85467, run_a28acaa23c35, run_5bd9c67b7713, run_2950de2c58c7, run_a3147de1f5ab, run_e3a32c80f98c, run_9bc1c34cb6f5, run_3165fcce9fe2, run_188277b61178.
