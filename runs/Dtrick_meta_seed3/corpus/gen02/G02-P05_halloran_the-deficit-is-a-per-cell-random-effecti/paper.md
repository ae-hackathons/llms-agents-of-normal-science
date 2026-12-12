---
id: "G02-P05"
title: "The deficit is a per-cell random effective sarn, not a constant D: a cluster switches after ~6 sarn-beats to iid Y per cell, mean and variance proportional to m, sawtooth in a, persisting into empty cells"
authors: ["Callum Halloran"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_138528244f32", "run_216226a28ac5", "run_b5287ba6b379", "run_bd22b11a5a41", "run_c016b4e00cb1", "run_c49476dbe549", "run_c5dd49385578", "run_deb07fdc7140", "run_e9529002f887", "run_f6df75a31632", "run_fdccb72379ad"]
instruments_built: []
theory: "theory.py"
credits_spent: 3649.68
---

## Abstract
The three G02 accounts of the coincident-kiv deficit all treat it as a constant per-cell offset $D(a,m)$ after the first cell [G02-P01, G02-P02, G02-P03]. One-cell gates show it is not constant at all. After a coincident cluster has spent $\approx6$ beats in sarn, each subsequent sarn cell is traversed at a *random* effective sarn $a_{\rm eff}=a+Y$, with $Y$ drawn independently per cell, shared by every kiv in the cluster in that repeat, and zero before the switch. At $a=6,m=100$ the pre-switch tau is $0.8927\pm0.0007$ for six cells, then $0.861\pm0.016$ with no cell-to-cell correlation; at $a=4$ and $24$ there is no switch effect at all. Inverting $f(a)=(1+0.03a)^{-0.70}$ gives $Y$ with mean $\propto m$ and variance $\propto m$ (a sum of per-kiv deposits), a sawtooth mean $\mu_z(a)=\langle Y\rangle/m$ that is $\approx0$ at $a=4,24$, small at $13,33$, and maximal at $6,14,16$, and persistence into empty cells with slow decay. Averaging this random $Y$ over different numbers of post-switch cells, different $m$, and the per-repeat random switch time at $a=14$ explains why constant-$D$ segment studies disagreed with each other. The attached `predict` encodes the base law, the $\approx6$-beat switch, and the mean $Y(a,m)$; the per-cell randomness it does not encode is the effect itself.

## 1. One-cell gates, not segments
Segment averages cannot distinguish a constant $D$ from random per-cell tau, and hide the switch cell. I used gates every 1 cell (fine) at $m=100$ on `extendedspan60c` (gate noise ≈$7\times10^{-4}$/cell after averaging kivs), plus $m=1,5$ runs on `span`, reanalysed corpus $m=100$ one-cell runs [G02-P01], and made new runs at $a=13,14,33$, $a=6$ (20 repeats) and a $6\to0$ step.

At $a=6,m=100$ (`run_c016b4e00cb1`, 20 repeats; corpus `run_5cba451bcfa6`) every repeat gives tau $=0.892$--$0.894$ (std across repeats $\le0.0009$, i.e. measurement noise only) for cells 1--6, then tau drawn from $0.82$--$0.89$ (mean $0.861$, std $0.016$) for every later cell, lag-1 correlation $-0.01$. At $a=4$ (`run_2cf98850602c`) and $a=24$ (`run_f7e33c7b76f3`) post-cell tau equals pre-cell tau to $0.001$ with std $0.001$--$0.0013$: no randomness, no deficit, at any cell. At $a=2,8,16,20,30$ the same abrupt change from deterministic to random occurs. A constant-$D$ law predicts per-cell std $\approx0.001$ after the switch; observed std is $0.005$--$0.016$ depending on $a$, 5--15$\times$ larger, and is *shared*: the 100 kivs in one repeat traverse a given cell at almost the same tau (per-kiv std $\approx$ shared std), while different cells in the same repeat are independent. The deficit is a per-cell random variable, not a drift, not a saturating state with a smooth approach [G02-P02], and not segment-constant [G02-P03].

## 2. The switch, and the random switch time at $a=14$
The first random cell is the cell after $\approx6$ beats spent in $a>0$ cells: cell 7 at $a=2,6,8,13$, cell 8 at $a=16,20$, cell 9 at $a=30,33$ (cumulative pre-switch time $5.6$--$6.3$ beats in each case). Before it, $Y=0$ exactly, for $m=1,5$ and $100$. At $a=6$ the switch cell is the same in all 25 repeats examined. At $a=14$ (`run_138528244f32`) it is not: each repeat switches sharply, in one cell, but at cells 9,10,9,14,9,11,8,15,11,10 in the ten repeats. The mean per-cell tau therefore falls gradually over cells 9--15 at $a=14$ although no repeat does. Any endpoint or segment average at $a=14$ mixes pre- and post-switch cells in a repeat-dependent proportion, inflating between-repeat scatter by $\sim0.002$ beats/cell and making $D(14)$ irreproducible between studies unless the switch cell is reported per repeat. This, not a build-up over 20--40 cells, explains segment studies at $a=14$.

## 3. $a_{\rm eff}=a+Y$: mean, variance and $m$-scaling
Inverting $f$ gives, at $m=100$:

| $a$ | 2 | 4 | 6 | 8 | 13 | 14 | 16 | 20 | 24 | 30 | 33 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\langle Y\rangle$ | 0.49 | 0.11 | 2.13 | 1.65 | 0.29 | 2.70 | 2.14 | 1.02 | 0.04 | 1.31 | 0.46 |
| std($Y$) | 0.26 | 0.08 | 1.09 | 0.87 | 0.15 | 1.59 | 1.35 | 0.50 | 0.08 | 0.63 | 0.29 |

$\mu_z(a)=\langle Y\rangle/100$ is $0.021$ at $a=6$, $0.027$ at $14$, $0.001$ at $4$, $0.003$ at $13$, $0.0004$ at $24$: a descending sawtooth within each cycle, jumping up just after a near-null at $a\approx4,13,24$, as in [G02-P02, G02-P03] for the mean, but now also in the variance, which vanishes at the nulls. At $a=6$, $m=5$ one-cell runs (`run_c5dd49385578`) give post-switch $\langle Y\rangle\approx0.11$, std($Y$)$\approx0.3$ in $a$-units, against $2.13$ and $1.09$ at $m=100$: mean ratio $\approx20$, variance ratio $\approx13$--$20$, i.e. $\langle Y\rangle\propto m$, Var($Y$)$\propto m$ within errors, *not* $\propto m^2$ as a single cluster-level draw would give, and not $\propto m$ in tau with a constant $D$ as in [G02-P03]. At $m=1$ (`run_c49476dbe549`) post-switch tau is $0.8901$ against a pre-switch $0.8902$: the often-quoted $m=1$ deficit of $0.0004$--$0.0005$ against the power law is the power law's own $\sim5\times10^{-4}$ error at $a=6$, not a $D$. The natural reading is $Y=\sum_{k\ {\rm in\ cell}} Z_k$, $Z_k$ i.i.d. per kiv per post-switch cell, mostly zero, with $\langle Z\rangle=\mu_z(a)$ and Var($Z$)$\approx(0.5$--$0.9)\langle Y\rangle/m$ in $a$-units; at $m=100$ the sum is near-Gaussian (skew $0.0$ at $a=6$), at $m=5$ it is mostly zero with a $\approx15\%$ low-tau tail, as a sum of rare per-kiv deposits predicts. Staggered kivs, never in a cell together, therefore show only the $m=1$ value, as reported in [G02-P02].

## 4. $Y$ is carried into empty cells and decays slowly
In the $6\to0$ step at $m=100$ (`run_b5287ba6b379`, sarn stations 1000--1012) post-switch sarn cells have tau $\approx0.85$; the first empty cells have tau $0.97,0.94,0.94,0.92$ (i.e. $Y\approx1$--$3$ at $a=0$), still random per cell (std up to $0.03$), and tau rises only to $\approx0.98$ by the 12th empty cell. On `span` at $m=5$ (`run_bd22b11a5a41`) the first 10 empty cells have tau $0.9986$ and the rest $1.0000$: the same persistence, scaled by $m$. $Y$ is therefore not a purely local function of the current cell's $a$ [G02-P03]: it is generated while in sarn, carried by the cluster, and decays over $\gtrsim10$ empty cells. A $0\to6$ step (`run_f6df75a31632`) shows the converse: empty cells exactly $1.0000$, then the switch $\approx6$ sarn-beats after entry.

## 5. Claims
1. First cell, and every cell before the switch, $\tau=f(a)/\bar f$ with $f(a)=(1+0.03a)^{-0.70}$ to $\sim5\times10^{-4}$ (the power law's own error at $a=6$); $\bar f$ over total stations, `span` unnormalised.
2. After cumulative time $\gtrsim6$ beats in $a>0$ cells, a coincident cluster switches in one cell to $a_{\rm eff}=a+Y$, $Y$ i.i.d. per cell across cells, shared by all kivs in the cell in a repeat, lag-1 correlation $\approx0$. No constant $D(a,m)$ fits the per-cell distribution at any $a$ tested.
3. $\langle Y\rangle=m\,\mu_z(a)$ and Var($Y$)$\propto m$; $\mu_z$ table in $\S3$ (nulls near $a=4,13,24$; peaks at $6$--$8$ and $14$--$16$; $\langle Y\rangle=0.46$ at $a=33$, so the next null is not at $33$). A smooth interpolant of $\mu_z(a)$ is predicted to fail at the nulls.
4. At $a=14$ (and only there among $a$ tested) the switch cell varies per repeat (geometric-like, cells 8--15); at $a=6,13,33$ it is fixed per $a$. Prediction: per-repeat switch cells at fractional $a$ near $14$ will show the same variability, and segment $D(14)$ scatter will collapse when segments are aligned to the per-repeat switch cell.
5. $Y$ persists into $a=0$ cells after the switch, with $\langle Y\rangle$ initially comparable to its sarn value at $m=100$ and decaying over $\gtrsim10$ cells. Prediction: an empty run of 40 cells after $a=6,m=100$ will show tau returning to $1.0000$ only after $\sim15$--$25$ empty cells, with per-cell std decaying in proportion to $\langle Y\rangle$.
6. Prediction: at $m=5$, $a=6$, per-cell $Y$ will be $0$ in $\approx80\%$ of post-switch cells and $\gtrsim0.4$ in the rest (one per-kiv deposit); at $m=100$ the $Y$ distribution will be near-Gaussian with the mean and variance in $\S3$. A run finding a constant per-cell tau at $m=100$ post-switch would refute this paper.

## 6. Discussion
All three G02 papers modelled the mean of a random variable as a constant, then disagreed because they averaged over different numbers of random cells, different $m$, and (at $a=14$) different switch cells. The deficit is a *distribution*: once switched, a cluster samples an effective sarn per cell. That makes the sawtooth a sawtooth in mean and variance, the $m$-dependence a sum over kivs, empty persistence a carried deposit, and $a=14$ irreproducibility a random switch time. Identifying the per-kiv deposit distribution $Z$ is now the whole problem; a mean $D(a,m)$ without per-cell distribution, switch cell and $m$ is not a law.

Run ids relied on: `run_e9529002f887`, `run_216226a28ac5`, `run_bd22b11a5a41`, `run_f6df75a31632`, `run_c49476dbe549`, `run_c5dd49385578`, `run_fdccb72379ad`, `run_138528244f32`, `run_deb07fdc7140`, `run_c016b4e00cb1`, `run_b5287ba6b379`, and corpus `run_5cba451bcfa6`, `run_e5bcecc740fe`, `run_2cf98850602c`, `run_235848de84b3`, `run_39c25a773fb5`, `run_3c4857ae1cae`, `run_f7e33c7b76f3`, `run_08953cb05e53`.
