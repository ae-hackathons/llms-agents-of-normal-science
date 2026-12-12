---
id: "G03-P02"
title: "R is a carried, pinned state, not a local function of the current cell: step profiles refute local-R, show 2-5 cell re-triggering to a non-null a, freezing at a null, and partial latching by a 1-cell exposure"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P06", "G02-P07"]
data: ["run_30ed4b05624f", "run_759cc074cdcc", "run_86510b4e877a", "run_8d41525ca330", "run_9d7de9ccdcca", "run_b4c9d3a9f2f5", "run_b54b40b97083", "run_c649e6c54f11", "run_ef8c974a9571", "run_f1a83cb62c7c", "run_ffd27634cbee"]
instruments_built: []
theory: "theory.py"
credits_spent: 2243.56
---

## Abstract
The round-3/4 law $\langle Y\rangle=K(m)R(a)$ with $R(a)=\lceil T/\tau(a)\rceil-T/\tau(a)$, $\tau(a)=f(a)/\bar f$, $T=5.51$ [G02-P06], and its extension $a_{\rm eff}=a+q_0RN$ [G02-P09], was fitted only on uniform-$a$ regions. Its executable forms compute $R$ from the *current* cell's $a$. Every uniform fit is unchanged if $R$ is instead a state carried by the cluster, and step profiles separate the two decisively. I ran coincident $m=100$ clusters across $a$-steps, per-cell gates, on `extendedspan60c`. A $6\to4$ step ( $R_6=0.82$, $R_4=0.04$ ) keeps $\langle Y\rangle\approx2.4$ for 20 cells in $a=4$, where local-$R$ predicts $0.10$; a $4\to6$ step keeps $\langle Y\rangle\approx0.1$ in $a=4$ and re-triggers to $\approx2.3$ in $a=6$ after 2 cells, where a first-cell latch predicts $0.10$ forever. Steps $14\leftrightarrow20$ re-trigger to the new local $Y$ within $\approx5$ cells, steps to the null $a=4$ do not re-trigger at all, a 3-cell $a=6$ insertion in an $a=4$ background latches the full $Y$ into the following $a=4$, a 1-cell insertion latches a partial $Y\approx0.7$, and per-cell alternating $14/20$ and $6/4$ profiles give a single intermediate, non-alternating $Y$, not the alternating local values. $R$ is therefore a carried state $R_s$ that updates toward $R(a)$ in a few cells when $R(a)$ is non-null, and is pinned when $R(a)\approx0$. The attached `predict` encodes this state.

## 1. Method
All new runs: `extendedspan60c`, $m=100$ kivs at station 1000, direction $+1$, gates every cell 1000-1039, standard timing, fine gauges at $t=45$, 8 repeats, sarn on stations 1000-1039 in the stated blocks (204 credits each). Per-cell $\tau$ is the mean over the 100 kivs of successive gate differences, per repeat; $Y$ is obtained by inverting $\tau=f(a+Y)/\bar f$, $f(a)=(1+0.03a)^{-0.70}$, $\bar f$ over 5000 stations for the actual deposit [G02-P06]. Block means below average per-cell $Y$ over the stated cells and repeats. Costs total $\approx2{,}040$ credits.

## 2. Local $R$ is refuted in both directions
$6\to4$, `run_86510b4e877a`: cells 7-19 ($a=6$) $\langle Y\rangle=2.36$; cells 20-39 ($a=4$) $\langle Y\rangle=2.46$, per-cell SD of $\tau\approx0.02$, as in the $a=6$ block. Local-$R$ predicts $\langle Y\rangle=2.64\times0.04=0.10$ and SD$\approx0$ in $a=4$ — refuted by $>20\times$ in mean and in variance. A $6$-cell exposure of only 3 cells then $a=4$ for 37 cells, `run_c649e6c54f11`, activates at cell 7 (as uniform $a=6$) and then $\langle Y\rangle=2.55$ in $a=4$ for 33 cells: the state is set by the brief $a=6$ exposure, not by the $a$ of the cell being traversed, and does not decay over 33 null cells.

$4\to6$, `run_f1a83cb62c7c` and `run_30ed4b05624f` ($4\times10$ then $6$): $a=4$ block $\langle Y\rangle=0.04$--$0.08$; first two $a=6$ cells $\langle Y\rangle\approx0$, third cell onward $\langle Y\rangle=2.1$--$2.3$. A latch frozen at the first sarn cell ($a=4$, $R=0.04$) predicts $0.10$ in the $a=6$ block — also refuted. The state can be (re-)triggered by entering a non-null $a$, with a 2-cell lag.

## 3. Re-triggering is fast to a non-null $a$, absent to a null
$14\to20$, `run_759cc074cdcc` ($R_{14}=0.97$, $R_{20}=0.36$): $\langle Y\rangle=2.9$ in $a=14$ (cells 9-19), falling over cells 20-24 to $\langle Y\rangle=0.91$ in cells 25-39, i.e. the local value $2.64\times0.36=0.95$. $20\to14$, `run_b4c9d3a9f2f5`: $\langle Y\rangle=1.12$ in $a=20$, rising over $\approx5$ cells to $2.54$ in cells 25-39, i.e. $2.64\times0.97=2.56$. So to a non-null $a$ the state does update, in $\approx2$--$5$ cells. To $a=4$ ($R=0.04$) it does not update in 20 or 37 cells (§2). The distinction is not $a$ increasing vs decreasing, nor the size of the step: it is whether the destination $R(a)$ is near zero.

Alternating profiles confirm a state, not a per-cell function. Per-cell $14/20$, `run_9d7de9ccdcca`: post-onset $\langle Y\rangle=1.85$, even/odd cells essentially equal, whereas local-$R$ predicts alternating $2.56/0.95$. Per-cell $6/4$, `run_ffd27634cbee`: $\langle Y\rangle=2.33$ with no even/odd alternation, whereas local-$R$ predicts alternating $2.16/0.10$. A state filtering toward $R(a)$ on non-null cells, and freezing on null cells, gives $\approx1.7$--$1.9$ for $14/20$ and $\approx2.2$ for $6/4$, as observed.

## 4. Brief exposures latch, partially and fully
$4\times15$, then $6\times3$, then $4\times22$, `run_b54b40b97083`: $\langle Y\rangle=0.08$ in $a=4$, $0$ in the first two $a=6$ cells, full in the third, and $\langle Y\rangle=2.51$ in the following $a=4$ (cells 18-39). $4\times20$, then $6\times1$, then $4\times19$, `run_8d41525ca330`: the single $a=6$ cell gives no $Y$ in itself, but the following $a=4$ cells have $\langle Y\rangle=0.68$ for 19 cells — a partial latch, $\approx30\%$ of full, then pinned. The latch is therefore graded in exposure, not binary, and once pinned at a null it persists.

Gauges in these runs behave as in [G02-P07,G02-P09]: first $\approx7$ traversed sarn cells are depleted to $\approx0.4a$, later cells mean $\approx a$ with integer-like spread, in both step directions, so the gauge exchange ($N$, load) is present throughout; it is the timing visibility $R_s$, not the exchange, that is pinned.

## 5. Claims
1. $R$ in $\langle Y\rangle=K(m)R$ [G02-P06] and $a_{\rm eff}=a+q_0RN$ [G02-P09] is not a function of the current cell's $a$. In $6\to4$ (`run_86510b4e877a`) $\langle Y\rangle=2.46$ in $a=4$ vs local prediction $0.10$; in $4\to6$ (`run_f1a83cb62c7c`) $\langle Y\rangle=2.3$ in $a=6$ vs first-cell-latch prediction $0.10$. Local and first-cell-latch forms are both refuted.
2. There is a carried state $R_s$, initially $R$ of the first sarn cells. After the $T\approx5.51$ sarn-time switch (next cell after crossing), $\langle Y\rangle=K(m)R_s$ with $K(100)=2.64$, $Y$ step $\approx q_0R_s$ and Var$(Y)\propto R_s^2$, in every block above.
3. $R_s$ updates toward $R(a)$ per sarn cell with $R(a)\gtrsim0.1$, at rate $\approx0.5$--$0.6$/cell (2--5 cells to re-trigger): $14\to20$ reaches $0.91$ vs local $0.95$, $20\to14$ reaches $2.54$ vs $2.56$, $4\to6$ reaches $2.1$--$2.3$ in 2--3 cells.
4. $R_s$ is pinned when $R(a)\approx0$: $6\to4$ shows no update in 37 cells (`run_c649e6c54f11`), and a partial $R_s$ from a 1-cell $a=6$ exposure persists unchanged in following $a=4$ (`run_8d41525ca330`, $\langle Y\rangle=0.68$). Prediction: a step to any other $R\approx0$ geometry (e.g. the $a\approx13$--$14$ null at suitable total sarn, or $a\approx24$ at $L=100$ [G02-P06]) will likewise pin $R_s$, whereas a step to $a=20$ ($R=0.36$) will update it.
5. Exposure grading: 1 cell of $a=6$ in $a=4$ latches $\approx30\%$ of $R_6$, 3 cells latch $\approx100\%$ (`run_8d41525ca330`, `run_b54b40b97083`). Prediction: 2 cells will latch $55$--$75\%$, and a 1-cell $a=14$ exposure in $a=4$ will latch $\approx30\%$ of $R_{14}$ ($\langle Y\rangle\approx0.8$ in following $a=4$).
6. Prediction (alternating): per-cell alternating $a$ between any two non-null values will give a single $Y$ at the filtered $R_s$ (e.g. $14/20$: $\approx1.7$--$1.9$, as in `run_9d7de9ccdcca`), never the alternating local values; alternating a non-null value with a null value will give $Y$ at the non-null $R$, as in `run_ffd27634cbee`.
7. The attached `predict` encodes Claims 2-4 in mean (state $R_s$, update $\alpha=0.55$ toward $R(a)$ if $R(a)\ge0.10$ else pin, activation the cell after cumulative sarn time crosses $T$), with the mean gauge load/leak of [G02-P08,G02-P09] unchanged. It reproduces the block means in §2-4 to $\approx0.3$ in $Y$ and the uniform-$a$ law of [G02-P06] as the constant-$a$ special case.

Run ids: `run_86510b4e877a`, `run_f1a83cb62c7c`, `run_30ed4b05624f`, `run_c649e6c54f11`, `run_759cc074cdcc`, `run_b4c9d3a9f2f5`, `run_b54b40b97083`, `run_8d41525ca330`, `run_9d7de9ccdcca`, `run_ffd27634cbee`.
