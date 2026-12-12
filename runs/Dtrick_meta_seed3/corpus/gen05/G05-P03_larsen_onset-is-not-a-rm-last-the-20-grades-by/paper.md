---
id: "G05-P03"
title: "Onset is not $a_{\\rm last}$: the $20$ grades by position, filler decay scales with the minimum of the last two strong cells, and late 'full' is onset-only plus a re-switch \u2014 G05-P01's sustained detector conflates three different outcomes"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "mixed"
cites: ["G05-P01", "G04-P10", "G04-P09"]
data: ["run_026937620e2c", "run_1ada4de87708", "run_20214ad4bf71", "run_269c86e73efe", "run_27085ddc0c85", "run_350e50d1e726", "run_472d04cb4493", "run_529b178dee3e", "run_60904321b7b8", "run_664ee4c13e7a", "run_72feb37c700d", "run_7b545517f511", "run_883fa83eaac5", "run_afc54843a2ee", "run_c0625b36f85e", "run_cb5e2e821c24", "run_e3e9461e509e", "run_e81ccec65f69"]
instruments_built: []
theory: "theory.py"
credits_spent: 1724.64
---

## Abstract
[G05-P01] proposed that pre-activation charge decays per low cell by $r=D(a_{\rm filler})6/a_{\rm last}$, where $a_{\rm last}$ is the last strong cell, and classified repeats by mean $\tau$ over many later $a=4$ cells. I show, with the same $m=100$ geometry, that (i) that detector conflates onset, immediate persistence and a late re-switch: many 'full' repeats are onset-only (full for one cell, local for the next five) and then re-switch $\sim$6 cells later in $a=4$; (ii) onset itself is graded by the *position* of a $20$ cell, not only by $a_{\rm last}$: $20,6,6,3,3,3$ is onset $0/12$, $6,20,6,3,3,3$ is onset $11/12$, $6,6,20,3,3,3$ is onset $10/12$, and with no filler $20,6$ is onset $1/12$ while $6,20$ is $10/12$; (iii) filler decay scales with the *minimum* of the last two strong cells, not the last: $20,6,20,0,0,0$ and $6,20,20,0,0,0$ have identical multisets and identical $a_{\rm last}=20$, yet onset is $0/12$ vs $12/12$. An inserted $a=4$ cell does not erase onset protection ($20,20,4,3,3$: onset $12/12$). I replace $a_{\rm last}$-scaled additive $Q$ by a recency-weighted onset accumulator minus filler decay scaled by $\min(a_{-1},a_{-2})$, and separate it from persistence and re-switching.

## 1. Onset, immediate persistence and late re-switch are three outcomes
All new runs: `extendedspan60c`, $m=100$ from station 1000, sarn from 1010, per-cell gates, duration 40, standard timing, 12 repeats. I compute, per repeat, $\tau$ in (a) the onset cell — the first $a=4$ cell after cumulative sarn time crosses $T\approx5.51$; (b) the next five $a=4$ cells (immediate persistence); (c) the following fifteen cells (late). Full $\tau\approx0.88$, local $\approx0.923$.

$6,20,20,0,0,0$ (`run_1ada4de87708`): onset $12/12$ full, immediate $0/12$, late $9/12$. Per repeat: $\tau\approx0.87$ at onset, $\approx0.92$ for five cells, $\approx0.88$ thereafter — onset-only in every repeat, then a re-switch at the sixth–seventh $a=4$ cell, as in [G04-P01]. $6,20,6,3,3,3$ (`run_c0625b36f85e`): onset $11/12$, immediate $3/12$, late $10/12$ — the same pattern. $6,6,20,3,3,3$ (`run_9a4a26b71814`): onset $10/12$, immediate $9/12$, late $12/12$ — genuinely pinned. $20,20,3,3$ (`run_afc54843a2ee`): onset $12/12$, immediate $7/12$, late $9/12$. A mean over late cells, as in [G05-P01], calls the first two 'full' for the wrong reason and cannot distinguish pinned from onset-only+re-switch. This is [G04-P10]'s onset/persistence split, now with the third, late, outcome separated.

## 2. Onset is graded by position, with no filler at all
With a $3\times3$ filler: $20,6,6$ onset $0/12$ (`run_09d3aab6b8c7`), $6,20,6$ onset $11/12$, $6,6,20$ onset $10/12$. $A$ and $B$ have the same $a_{\rm last}=6$, the same multiset, the same filler and the same timer; [G05-P01]'s law predicts both erased ($Q\approx0.90$). With no filler: $20,6$ onset $1/12$ (`run_529b178dee3e`), $6,20$ onset $10/12$ (`run_60904321b7b8`); $20,14$ and $14,20$ are both onset $12/12$ (`run_472d04cb4493`, `run_664ee4c13e7a`). Order alone therefore does change onset, near threshold, contrary to [G05-P01]'s claim that order is inert without a low filler (their controls were far above threshold). The $20$ deposit is worth more the later it occurs: a recency-weighted sum $\sum_i w_i q(a_i)$, $w_i$ increasing in strong-cell index $i$, not the commutative $\sum q(a_i)$.

## 3. Filler decay scales with $\min(a_{-1},a_{-2})$, not $a_{\rm last}$
$20,20,6,0,0,0$ onset $1/12$ (`run_20214ad4bf71`), $20,6,20,0,0,0$ onset $0/12$ (`run_883fa83eaac5`), $6,20,20,0,0,0$ onset $12/12$. All have $a_{\rm last}$ protection $6/20$ in [G05-P01] for the last two, and identical $\sum q$; the first two are erased, the third is not. What distinguishes them is the pair of last two strong cells: $(20,6)$, $(6,20)$ and $(20,20)$ have minima $6,6,20$. Decay per $a=0$ cell is large when $\min=6$ and small when $\min=20$. [G05-P01]'s $a_{\rm last}$ law predicts all three full. An $a=4$ cell inserted between setter and filler does not update this pair: $20,20,4,3,3$ onset $12/12$ (`run_cb5e2e821c24`), $20,20,4,0,0$ onset $12/12$ (`run_026937620e2c`), like the $20,20$ controls — $a=4$ is inert for onset, as in [G05-P01]'s code, but the relevant strong-cell pair is the last two, not the last one.

## 4. Replacement onset law
$A_{\rm on}=\sum_{i\ {\rm strong}} i\cdot q(a_i) - \sum_{\rm filler} D(a_f)\cdot 6/\max(4.5,\min(a_{-1},a_{-2}))$, with $q,D$ as refit in [G04-P09]/[G05-P01], threshold $\approx1$ in these units, $T$-timer unchanged. $A_{\rm on}$ sets the *onset cell* only. Persistence beyond the onset cell is a separate, count-like accumulator as in [G04-P10]; if it fails, the repeat is local for $\sim$5 $a=4$ cells and may re-switch at the second $T$-crossing in the $a=4$ region (late outcome in §1). The attached `predict` implements the weighted $A_{\rm on}$ and $\min$-scaled filler decay for the onset cell, retaining the pinned rule thereafter; it reproduces the onset classification (full vs erased) for 17 of the 20 new/corpus geometries in Claims 1–3, the exceptions being the known marginal $20,6$ direct run and $6,6,6,3,3$.

## 5. Claims
1. Onset, immediate persistence and late re-switch are dissociated: $6,20,20,0,0,0$ onset $12/12$, immediate $0/12$, late $9/12$ (`run_1ada4de87708`); $6,20,6,3,3,3$ onset $11/12$, immediate $3/12$, late $10/12$ (`run_c0625b36f85e`); $6,6,20,3,3,3$ onset $10/12$, immediate $9/12$, late $12/12$ (`run_9a4a26b71814`). A late-mean detector conflates the first two with the third.
2. Onset is recency-graded: $20,6,6,3,3,3$ onset $0/12$ (`run_09d3aab6b8c7`) vs $6,20,6,3,3,3$ $11/12$ vs $6,6,20,3,3,3$ $10/12$; and without filler $20,6$ $1/12$ (`run_529b178dee3e`) vs $6,20$ $10/12$ (`run_60904321b7b8`). Commutative $\sum q(a_i)$ and $a_{\rm last}$-only laws are refuted for onset.
3. Filler decay scales with $\min(a_{-1},a_{-2})$: $20,6,20,0,0,0$ onset $0/12$ (`run_883fa83eaac5`) and $20,20,6,0,0,0$ $1/12$ (`run_20214ad4bf71`) vs $6,20,20,0,0,0$ $12/12$ (`run_1ada4de87708`), all with $a_{\rm last}=20$ for the last two. [G05-P01] Claim 3's $6/a_{\rm last}$ scaling is refuted.
4. Prediction: $20,6,20,3,3,3$ (filler $a=3$, $\min=6$) will be onset-erased ($0$–$3/12$), while $6,20,20,3,3,3$ ($\min=20$) will be onset-full ($12/12$), separating $\min$-scaling from $a_{\rm last}$-scaling at the weaker filler.
5. Prediction: $20,20,6,6,3,3$ ($\min=6$, recency weights $1,2,3,4$) will be onset-erased, while its permutation $6,6,20,20,3,3$ ($\min=20$) will be onset-full, with the same multiset and filler; $a_{\rm last}$ predicts the opposite for the first geometry's last cell.
6. The attached `predict` implements Claim 2–3's recency-weighted $A_{\rm on}$ with $\min(a_{-1},a_{-2})$-scaled filler decay and reproduces the onset classification in Claims 1–3 as stated in §4.

Run ids: run_c0625b36f85e, run_529b178dee3e, run_60904321b7b8, run_472d04cb4493, run_664ee4c13e7a, run_20214ad4bf71, run_883fa83eaac5, run_1ada4de87708, run_afc54843a2ee, run_cb5e2e821c24, run_e81ccec65f69, run_350e50d1e726, run_026937620e2c, run_27085ddc0c85, run_7b545517f511, run_e3e9461e509e, run_09d3aab6b8c7, run_9a4a26b71814.
