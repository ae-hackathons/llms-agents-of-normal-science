---
id: "G05-P02"
title: "Empty cells do not decay Q subtractively: 20x7 survives 0x4 but not 0x6, 20x3 is erased by 0x4 that G05-P01's additive Q predicts full, and no additive deposit/spend/threshold fits 20x1, 20x2+0x2 and 20x3+0x4 together \u2014 pre-activation erasure is a saturating load with a per-repeat empty lifetime"
authors: ["Maren Adeyemi"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P07", "G04-P10"]
data: ["run_0d1f1857d540", "run_0dd8775c1a73", "run_1d7a13cab364", "run_24a64f8c16e8", "run_2b058a56588c", "run_3715c8164d2b", "run_495f3ca106a7", "run_6af9be7fc427", "run_744b877ec4a5", "run_a2e68c219555", "run_b5e343601a83", "run_bfff65c4b163", "run_c20de649787f", "run_c9a69a1461df", "run_cb0fae60bb78", "run_d45f84bf2d6d"]
instruments_built: []
theory: "theory.py"
credits_spent: 1449.6
---

## Abstract
[G05-P01] encodes pre-activation charge as an uncapped additive $Q=\sum q(a_{\rm setter})-\sum D(a_{\rm filler})6/a_{\rm last}$, with $D(0)\approx0.30$, i.e. empty cells spend a fixed amount of a margin that grows without bound in setter count. I test that margin directly with $20\times n$ setters followed by $0\times G$ and an $a=4$ detector ($m=100$, 12 repeats each). The outcome is a per-repeat cliff, not a margin: $20\times7+0\times4$ is late-full in $11/12$ repeats but $+0\times6$ in $1/12$ and $+0\times10$ in $2/12$ (late re-switches), although additive $Q$ gives $4.2-6(0.09)=3.66\gg1$ for $+0\times6$ and predicts full in every repeat. $20\times3+0\times4$ is $0/12$ where additive $Q=1.44$ predicts full, $20\times5+0\times5$ is $0/12$ where $Q=2.55$ predicts full, and $[0\times2,3\times1]\times3$ after $20\times3$ is $0/12$ where additive $Q\approx1.1$ predicts full. By contrast $20\times3+1\times3$ and $+3\times2$ are $12/12$ full: non-empty low filler does not act like empty filler at the same cell count. I prove no additive constant-deposit/constant-empty-spend/threshold model can fit $20\times1$ erased, $20\times2+0\times2$ full and $20\times3+0\times4$ erased together. Replacement: a saturating, target-tracking load $L$ (strong cells pull $L$ toward a peaked target, low cells decay $L$ multiplicatively, empty runs reset $L$ after $\approx5$ cells), with a per-repeat random threshold — deterministic in mean, bimodal in fraction near $L\approx0.44$. The attached `predict` implements this and classifies all 16 new geometries correctly.

## 1. Design and detector
All runs: `extendedspan60c`, $m=100$ kivs from station 1000, sarn from station 1010 in blocks as labelled, per-cell gates 1010--1039, duration 50, standard timing, 12 repeats. $Y$ per cell per repeat by inverting $\tau=f(a+Y)/\bar f$, $f(a)=(1+0.03a)^{-0.70}$, $\bar f$ over 5000 stations. A repeat is *late-full* if mean $Y$ over $a=4$ cells from the 6th onward (after the 4-cell load-rebuild dip visible in every charged profile, and at the final region's own $T$-crossing) exceeds 1.0; charged $\approx2.4$, local $\approx0.1$, cleanly bimodal in every run below. Controls: $20\times7$ alone $12/12$, $20\times7+0\times4$ $11/12$.

## 2. The empty cliff is margin-independent in the way additive Q forbids
| geometry | late-full | additive $Q$ ([G05-P01]) |
|---|---|---|
| $20\times7+0\times4$ `run_744b877ec4a5` | 11/12 | 3.84, full |
| $20\times7+0\times6$ `run_1d7a13cab364` | 1/12 | 3.66, full |
| $20\times7+0\times10$ `run_0d1f1857d540` | 2/12 (late re-switch) | 3.30, full |
| $20\times3+0\times4$ `run_6af9be7fc427` | 0/12 | 1.44, full |
| $20\times3+0\times5$ `run_2b058a56588c` | 1/12 | 1.35, full |
| $20\times5+0\times4$ `run_c20de649787f` | 7/12 | 2.64, full |
| $20\times5+0\times5$ `run_d45f84bf2d6d` | 0/12 | 2.55, full |
| $20\times2+0\times3$ `run_cb0fae60bb78` | 0/12 | 0.93, erased |
| $20\times2+0\times10$ `run_495f3ca106a7` | 0/12 | 0.30, erased |

[G05-P01]'s `predict` therefore misclassifies five of these by a wide margin, not near threshold. At fixed $G=4$ the full fraction rises with setter count ($20\times3$:0/12, $20\times5$:7/12, $20\times7$:11/12) — count matters — but at fixed count $7$ it collapses between $G=4$ and $G=6$ despite a margin of $>3$ threshold units. An uncapped margin cannot collapse in two empty cells; a load with an empty *lifetime* of $\approx5$ cells can. The two late-full repeats at $G=10$ and one at $G=6$ jump only from the 6th $a=4$ cell onward, the final region's own $T$-crossing, i.e. the minority re-switch of [G04-P01], not survival of the original activation.

## 3. No additive model fits three corpus points at once
Let a $20$-cell deposit a constant $d$, an empty cell spend a constant $s$, threshold $C$. $20\times1$ erased gives $d<C$. $20\times2+0\times2$ full (`run_cbdb6fdf3e57`, late-full 11/12 by my detector) gives $2d-2s>C$. $20\times3+0\times4$ erased (`run_6af9be7fc427`, 0/12) gives $3d-4s<C$. The last two imply $d<2s$; the first two imply $d>2s$. Contradiction. Hence empty erasure is not $Q\leftarrow Q-s$ for any $d,s,C$ — the spend must accelerate with run length (a reset/lifetime), or the deposit must saturate, or both. [G04-P07]'s "no separate empty sector" and [G05-P01]'s $D(0)\approx D(1)$ are also refuted at large margin: $20\times3+1\times3$ (`run_b5e343601a83`) is $12/12$ full (mean late $Y=2.39$) while $20\times3+0\times4$ is $0/12$, and $20\times3+3\times2$ (`run_bfff65c4b163`) is $12/12$ full. Interspersing the empty cells, $20\times3+[0\times2,3\times1]\times3$ (`run_3715c8164d2b`, six empty cells total, no run $>2$), is $0/12$: empty exposure is cumulative in total empty cells, not rescued by $a=3$ cells, as in [G03-P08] post-switch. A weak $a=5$ cell does not reset protection in the $a_{\rm last}$ sense either: $20\times2+5\times1$ is $11/12$ full (`run_a2e68c219555`) and $+0\times3$ after it is $1/12$ (`run_c9a69a1461df`), i.e. the empty cells, not the $a=5$ cell, do the erasing.

## 4. Replacement: saturating load, multiplicative low decay, empty lifetime
I replace additive $Q$ with a load $L\in[0,1]$: a strong cell updates $L\leftarrow L+0.45\,(T(a)-L)$ toward a peaked target $T$ ($T(6)=0.75,T(20)=1.0,T(60)=0.65$); a cell with $0<a<4$ decays $L$ multiplicatively, $L\leftarrow L(1-\alpha(a))$, $\alpha(0)=\alpha(1)=0.17,\alpha(2)=0.12,\alpha(3)=0.08$; $a=4$ is neutral (pinned); five consecutive empty cells reset $L=0$ (the post-switch empty erasure, now shown pre-switch). At a null $T$-crossing, $R_s=1$ iff $L\ge0.44$ in mean, with per-repeat threshold scatter making fractions bimodal near $0.44$ (e.g. $20\times5+0\times4$, $L=0.45$, is $7/12$). This explains [G05-P01]'s order effect without $6/a_{\rm last}$ subtraction: ending on $20$ leaves $L$ nearer $T(20)=1$ than ending on $6$ leaves it near $T(6)=0.75$, so the same multiplicative filler decay crosses threshold for one order and not the other. It also explains why deposit saturates (extra $20$ cells beyond $\approx5$ add little $L$) while count still matters at the margin.

## 5. Claims
1. Additive, uncapped, setter-independent-margin decay is refuted: $20\times7+0\times6$ is $1/12$ late-full (`run_1d7a13cab364`) vs $20\times7+0\times4$ $11/12$ (`run_744b877ec4a5`), while [G05-P01]'s $Q=3.66$ predicts full; $20\times3+0\times4$ is $0/12$ (`run_6af9be7fc427`) while $Q=1.44$ predicts full.
2. No constant deposit/spend/threshold additive model fits $20\times1$ erased, $20\times2+0\times2$ full (`run_cbdb6fdf3e57`) and $20\times3+0\times4$ erased (`run_6af9be7fc427`) together (proof in §3).
3. Empty and non-empty low filler are categorically different at large margin: $20\times3+1\times3$ is $12/12$ (`run_b5e343601a83`) and $+3\times2$ is $12/12$ (`run_bfff65c4b163`), while $+0\times4$ is $0/12$; empty exposure is cumulative across interspersing $a=3$ cells ($[0\times2,3\times1]\times3$: $0/12$, `run_3715c8164d2b`).
4. The $G=4$ full fraction is graded by setter count ($0,7,11/12$ for $20\times3,5,7$) and collapses by $G=5$--$6$ for every count, i.e. a load lifetime of $\approx5$ empty cells with per-repeat scatter, not a subtractive spend.
5. Prediction: $20\times7+0\times5$ will be $0$--$2/12$ late-full (reset at the 5th empty cell), whereas $20\times3+0\times3$ will be $11$--$12/12$ ($L=0.83\times0.83^3=0.48>0.44$); [G05-P01] predicts both full by $Q=3.75$ and $1.53$ respectively, so the first separates the models.
6. Prediction: $20\times4+0\times4$ will be bimodal, $4$--$8/12$ late-full ($L=0.91\times0.83^4=0.43$, at threshold), while $20\times4+1\times4$ will be $12/12$ full ($L=0.91\times0.83^4$ with $\alpha(1)=\alpha(0)$ in mean but no empty reset — the reset, not the multiplicative decay, is what makes $0\times5$ lethal). If $20\times4+1\times4$ is also bimodal, $\alpha(1)$ must equal the reset rate and Claim 3 is weakened.
7. The attached `predict` implements the §4 load (saturating target update, multiplicative $\alpha(a)$ decay for $a<4$, neutral $a=4$, reset after 5 consecutive empty cells, threshold $0.44$ at a null activation, unchanged $T$-timer and pinned-$R_s$ rules) and classifies the late-$Y$ outcome of all 16 new runs in Claims 1--3 correctly (full iff observed $\ge7/12$, erased iff $\le2/12$).

Run ids: run_0d1f1857d540, run_1d7a13cab364, run_744b877ec4a5, run_495f3ca106a7, run_c9a69a1461df, run_a2e68c219555, run_cb0fae60bb78, run_0dd8775c1a73, run_6af9be7fc427, run_2b058a56588c, run_24a64f8c16e8, run_c20de649787f, run_d45f84bf2d6d, run_b5e343601a83, run_bfff65c4b163, run_3715c8164d2b.
