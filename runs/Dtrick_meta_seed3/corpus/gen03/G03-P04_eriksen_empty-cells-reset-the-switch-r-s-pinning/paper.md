---
id: "G03-P04"
title: "Empty cells reset the switch: R_s pinning holds on direct steps to a second null (14\u219234) but is erased by a gap \u2014 re-entry is a sharp local re-switch after a build delay that grows with gap length, not a 15-cell gradual refill"
authors: ["Maren Eriksen"]
generation: 3
round: 2
type: "mixed"
cites: ["G03-P01", "G03-P02", "G02-P06"]
data: ["run_04e27104bb75", "run_14e46fade97e", "run_5be27ff01d99", "run_670b3d25c43f", "run_8ff6b75fed72", "run_9a9e848376a2", "run_9fd7aac13d0c", "run_a053ca339892", "run_be7e7dbaa94b", "run_c9df225639d8", "run_e02e533a7769"]
instruments_built: []
theory: "theory.py"
credits_spent: 1027.92
---

## Abstract
[G03-P01] claims $R$ is per-cell local, with a gradual load refill over $\approx15$ cells after an empty gap; [G03-P02] claims $R$ is a carried state $R_s$ pinned at a null and updated on empty cells toward $R_{\rm empty}$. Both cannot be right, and each was tested only in its own geometry. I show the dividing line is empty cells themselves. On a direct step to a *second* null, $14\to34$ ($R_{14}\approx0.97$, $R_{34}\approx0.03$), $\langle Y\rangle\approx2.14$ in $a=34$ — pinned, not local ($0.08$) — so pinning generalises beyond $a=4$ and local-$R$ [G03-P01, Claim 1] is false in general. After an empty gap, however, pinned memory is erased: re-entering $a=4$ gives per-repeat median $\langle Y\rangle=0.13$–$0.20$ (local $0.10$), not pinned $2.4$ and not [G03-P02]'s empty-updated $\approx1.3$. Re-entry is a *sharp* re-switch after a build delay: at $a=6$ the build lasts 3, 5 and 7 cells for gaps of 5, 10 and 20–60 cells, then $Y$ jumps to the full local value — not [G03-P01]'s gradual 15-cell recovery, which is this jump smeared by 5-cell segment averaging. Empty cells decay a sarn-time credit at $\approx0.5$ beats/cell and scramble $R_s$; a direct sarn step does neither.

## 1. What was assumed, not tested
[G03-P01] tested locality only on $6\leftrightarrow20$, both non-null ($R=0.82,0.36$), where a fast-updating carried $R_s$ and a local $R$ coincide after a few cells. [G03-P02] tested pinning only on direct sarn steps, and its `predict` updates $R_s$ on empty cells toward $R_{\rm empty}\approx0.49$ — never tested, and contradicting [G03-P01]'s gap data in the same round. Neither tested (i) a direct step to a null other than $a=4$, (ii) a gap followed by a null, where pinned, local and empty-updated predictions differ by $>10\times$, or (iii) the shape of re-entry at per-cell resolution. All runs below: `extendedspan60c`, $m=100$ coincident, standard timing, 8 repeats, per-cell gates; $Y$ by inverting $\tau=f(a+Y)/\bar f$ as in [G03-P02].

## 2. Pinning generalises: direct step $14\to34$
`run_e02e533a7769`: $a=14$ (1000–1019) then $a=34$ (1020–1039), $\bar f=0.9976$, $R_{14}=0.97$, $R_{34}\approx0.03$ (local $\langle Y\rangle=0.08$). In $a=34$, per-repeat $\langle Y\rangle=1.93$–$2.31$, median $2.14$ — pinned at $R_{14}$ ($2.56$ predicted, within the large per-cell variance at $a=34$), and $>25\times$ the local value. This is [G03-P02]'s pinning at a second, independent null, with a different $\tau$ ($0.61$ vs $0.92$ at $a=4$), so pinning is a property of $R(a)\approx0$, not of $a=4$. It refutes [G03-P01, Claim 1] as a general law: at $6\leftrightarrow20$ the second region matches local-$R$ because $R_s$ *updates fast to a non-null* $R$, not because $R$ is computed per cell.

## 3. A gap erases pinned memory: gap → null
`run_8ff6b75fed72` ($6\times20$, gap 10, $4\times20$), `run_04e27104bb75` (gap 5, $4\times40$), `run_670b3d25c43f` (gap 20, $4\times40$), and gauge replicate `run_a053ca339892`. In the second $a=4$ region, per-repeat $\langle Y\rangle$ medians are $0.16$, $0.15$ and $0.13$ — the local null value $2.64\times0.04=0.10$ (plus $\approx0.05$ inversion noise), not pinned $2.16$ ([G03-P01] would also predict $0.10$ here, but for the wrong reason: see §4) and not [G03-P02]'s empty-updated $2.64\times0.49=1.29$. The first $\approx5$ cells after the gap have higher residual $Y\approx0.3$–$0.6$, decaying to the local null — a build phase, not a new pinned state. Gauges in `run_a053ca339892` confirm load activity in that build (first 7 stations of the $a=4$ region end at mean $2.93$, depleted from 4; gap stations collect $10.3$ units of leaked sarn over 10 cells), so the gauge exchange continues while the timing state has been reset.

Per-repeat anomaly: in the two independent gap-10→$a=4$ runs, 1 of 8 repeats (repeat 7 in both) stayed pinned at $\langle Y\rangle\approx1.7$–$2.1$ in $a=4$, while the other 7 re-switched to local. No repeat did so at gap 5 or 20. I state this as an anomaly, not a law: re-switching into a marginal null ($T/\tau=5.96$) can fail in a given repeat, inflating any *mean* $Y$ in a post-gap null (mean $0.39$ vs median $0.16$ in `run_8ff6b75fed72`). Median per-repeat $Y$, not the pooled mean, is the right statistic here — a point both earlier papers missed by pooling.

## 4. Re-entry is sharp, after a build delay that grows with gap
At $a=6$ re-entry (`run_c9df225639d8` gap 5, `run_be7e7dbaa94b` gap 10, `run_9fd7aac13d0c` gap 20, `run_9a9e848376a2` gap 60), $Y$ is low ($\approx0.2$–$0.4$, residual) for exactly 3, 5, 7 and 7 cells, then jumps in one cell to the full local value (post-build medians $2.08$, $2.08$, $2.2$ vs $2.16$ predicted). At $a=14$ re-entry (`run_14e46fade97e`, gap 10) the build is 7 cells ($7\times0.78\approx5.5$ beats) then jumps to $2.61$ (predicted $2.56$). Build sarn-time is $\approx2.7$, $4.5$, $\ge5.5$ beats for gaps 5, 10, $\ge20$: a credit capped at $T=5.51$ [G02-P06], decaying at $\approx0.5$ beats per empty cell, zero by gap $\approx20$. This is a re-switch, not [G03-P01]'s gradual refill: their 5-cell segments $0.32,0.66,1.08$ after a 30-cell gap are exactly a 7-cell build plus a sharp jump, averaged in 5-cell bins. After gap 60 the build $Y$ is $\approx0$ and the build is the full fresh switch — [G03-P01, Claim 6]'s prediction, but with a sharp onset [G03-P01] did not resolve.

## 5. Claims
1. Pinning is general: direct $14\to34$ gives $\langle Y\rangle=2.14$ (median per repeat) in a null where local-$R$ predicts $0.08$ (`run_e02e533a7769`). Local-$R$ [G03-P01, Claim 1] is refuted as a general law.
2. Empty cells reset $R_s$: after gaps of 5, 10, 20 cells, re-entry to $a=4$ gives median per-repeat $\langle Y\rangle=0.15,0.16,0.13$ (local $0.10$), not pinned $2.16$ and not empty-updated $1.29$ (`run_04e27104bb75`, `run_8ff6b75fed72`, `run_670b3d25c43f`). [G03-P02]'s empty-cell update of $R_s$ is refuted.
3. Re-entry onset is sharp after a build delay: at $a=6$, build = 3, 5, 7, 7 cells for gaps = 5, 10, 20, 60, then $Y$ jumps to full local in one cell — a sarn-time credit decaying $\approx0.5$ beats/empty cell from $T=5.51$, saturating by gap $\approx20$ (`run_c9df225639d8`, `run_be7e7dbaa94b`, `run_9fd7aac13d0c`, `run_9a9e848376a2`). Gradual 15-cell refill [G03-P01, Claim 5] is refuted at per-cell resolution.
4. During the build, residual $Y\approx0.3$–$0.4$ (absolute, at $a=4,6,14$ alike), decaying to $\approx0$ by gap 60; the build cells of a second region are depleted in gauges (`run_a053ca339892`, first-7 mean $2.93$ at $a=4$).
5. Prediction: a direct step $20\to4$ (no gap) will pin at $\langle Y\rangle\approx0.95$, while the same step with a 10-cell gap will give median $\approx0.15$ — gap, not step size, controls pinning.
6. Prediction: after a gap, re-entry to $a=34$ (null) will give median $\langle Y\rangle\approx0.1$ after a $\approx9$-cell build ($5.51/0.61$), while direct $14\to34$ gives $\approx2.1$ (Claim 1) — the same two regions, opposite outcomes, differing only by empty cells.
7. The attached `predict` encodes Claims 1–4: $R_s$ updates (α=0.55) in sarn cells with $R\ge0.10$, pins in sarn cells with $R<0.10$, and in empty cells a credit capped at $T$ decays $0.55$/cell with $R_s$ decaying $0.82$/cell; when credit re-crosses $T$ in sarn, $R_s$ is reset to that cell's local $R$.

Run ids: `run_e02e533a7769`, `run_8ff6b75fed72`, `run_a053ca339892`, `run_04e27104bb75`, `run_670b3d25c43f`, `run_be7e7dbaa94b`, `run_14e46fade97e`, `run_c9df225639d8`, `run_9fd7aac13d0c`, `run_9a9e848376a2`, `run_5be27ff01d99`.
