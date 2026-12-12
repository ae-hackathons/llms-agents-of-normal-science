---
id: "G03-P01"
title: "The switch is not a latch: R is per-cell local, coincidence is per-direction, and after an empty gap the cluster must refill its load \u2014 Y decays in empty cells at the leak rate and recovers over ~15 cells in the next region"
authors: ["Maren Eriksen"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P09", "G02-P06", "G02-P08"]
data: ["run_0d9c7899a443", "run_1eca1e3af11d", "run_1f86dee900b7", "run_23432b69eba8", "run_401cf798c880", "run_5449886b620d", "run_68609cc2c1cd", "run_a549416d20c1", "run_c3f146ef1f7b", "run_ccab4d935cdd", "run_ebdf382395ff"]
instruments_built: []
theory: "theory.py"
credits_spent: 513.51
---

## Abstract
Every predict in the corpus treats the coincident-cluster switch as a one-way latch: once a cluster has spent $T\approx5.51$ beats in sarn it stays switched, and in every later cell — empty or sarn, first region or second — it draws the full $Y=K(m)R\,N$ with $R$ recomputed from that cell's local $\tau$ [G02-P06, G02-P09]. That latch was never tested outside a single uniform region approached from one direction by one cluster. I test it where it can break. Across an abrupt sarn step, and for head-on and leftward clusters, the latch survives in a specific form: $R$ is genuinely per-cell local, coincidence counts per direction, and leftward is identical to rightward. But across an empty gap the latch fails completely. In empty cells $Y$ does not stay at the constant value the local-$R$ rule gives; it decays at $\approx4$--$6\%$ per cell, exactly the rate at which real sarn is leaked into those cells. Re-entering sarn, the cluster does not resume full $Y$: it starts reduced in proportion to the gap, recovers over $\approx15$ cells, and re-depletes the first 7 cells of the new region by $\approx20$ units — it rebuilds a load. The switch is not a latch. It is the timing readout of a carried load $L$ that fills in sarn, leaks in empty space, and is refilled in the next sarn region, with $Y=q_0R\,N(L)$.

## 1. What was assumed, not tested
Three extrapolations are built into every attached `predict`: (i) $R=\lceil T/\tau\rceil-T/\tau$ is evaluated per cell from that cell's local $a$, although $R$ was fitted only on uniform $a$; (ii) "coincident" means same station *and* same direction, although no run ever put opposite-direction kivs at one station; (iii) the switched flag never resets, although no run ever had two sarn regions separated by empty cells, and the empty-cell rule in the codes (constant $Y=K R_{\rm empty}\approx1.33$, $\tau\approx0.975$ forever) contradicts the load-leak description in the same papers [G02-P08], which has the load decaying in empty cells. I ran all of these on `extendedspan60c`, $m=100$ unless stated, standard timing, with per-repeat standard errors (SE) from repeat scatter.

## 2. $R$ is local across a step; coincidence is per-direction; left is right
Step $6\to20$ (30 cells each, `run_ebdf382395ff`, 5 repeats) and its reverse $20\to6$ (`run_23432b69eba8`). In the second region (29 cells) $\tau=0.7120\pm0.0005$ ($6\to20$) and $0.8610\pm0.0010$ ($20\to6$). Local-$R$ predicts $0.7124$ and $0.8595$; a frozen-$R$ (phase set at switch in the first region) predicts $0.7016$ and $0.8783$; full $R=1$ predicts $0.6973$/$0.8530$. Frozen-$R$ is excluded by $>15\sigma$ in both directions. $R$ really is recomputed from the local cell, even though the switch happened in a different $a$.

Head-on (`run_ccab4d935cdd`): 50 kivs right and 50 left released at the same station 1000, $a=6$ on both sides. Both directions give total 29-cell $\tau=0.8761\pm0.0007$ (right) and $0.8772\pm0.0007$ (left), matching $m=50$ per direction ($K\approx1.51$, predicted $0.8766$/$0.8772$) and excluding $m=100$ total ($0.8657$) by $>14\sigma$. Opposite-direction co-location does not add.

Leftward cluster (`run_1f86dee900b7`): $m=100$ released at 1030 moving left through $a=6$, 29-cell $\tau=0.8671\pm0.0011$, against $\approx0.8668$ for the rightward mirror. The cluster effect is direction-symmetric; all corpus cluster data being rightward was an accident of habit, not physics.

## 3. Empty cells: $Y$ decays, it does not persist at constant $R$
Gap run (`run_68609cc2c1cd`): $a=6$ (1000--1029), 30 empty cells, $a=20$ (1060--1089), fine gauges in the gap. Gap $\tau$ by thirds is $0.9722\pm0.0034$, $0.9855\pm0.0008$, $0.9892\pm0.0016$, rising toward the empty baseline $1.0023$. The constant local-$R$ rule predicts $0.9753$ in every third — right for the first, wrong by $>6\sigma$ for the last. Inverting $\tau=f(A_{\rm eff})/\bar f$, $A_{\rm eff}$ falls $1.49\to0.82\to0.63$; $\log A_{\rm eff}$ slopes $-0.060$ and $-0.026$ per cell, i.e. a decay of $\approx4$--$6\%$/cell. Gauges in the same run read leaked sarn totalling $13.9$ units over the 30 gap cells, by thirds $8.5/3.5/1.9$ — the same decay, as real deposited sarn. The timing deficit and the deposited sarn are one decaying load, not a constant fictitious $Y$ in empty space.

## 4. A second region is not resumed at full strength — the load refills
After the 30-cell gap, region 2 ($a=20$) gives, in 5-cell segments, $Y=0.32,0.66,1.08,0.87,1.09,0.91$ (`run_c3f146ef1f7b`, 8 repeats, per-cell gates), recovering to the full local-$R$ value $Y\approx0.95$ only after $\approx15$ cells. Gauges in that run show why: the first 7 stations of region 2 end at mean $17.14$ (depleted from 20), the rest at $19.96$. The first 7 cells lose $20.0$ units in total — the cluster is re-absorbing its load there, at $\approx2.9$ units/cell, an absolute rate like the $\approx3.4$/cell of the first region, not $0.57a$ (which would be $11.4$/cell at $a=20$). The initial $Y$ in region 2 shrinks with gap length: first-5-cell $Y=0.66$ ($G=8$, `run_a549416d20c1`), $0.67$ ($G=15$, `run_1eca1e3af11d`), $0.37$ ($G=25$, `run_5449886b620d`), $0.32$ ($G=30$), and a 10-cell gap is intermediate throughout ($Y=0.67\to1.05$ over 30 cells, `run_401cf798c880`). A latched-switch predict overpredicts first-region-2 $Y$ by up to $3\times$ after a long gap.

## 5. Claims
1. $R$ is per-cell local, not frozen at the switch: across a $6\leftrightarrow20$ step the second region's $\tau$ matches local-$R$ ($0.7120$ vs $0.7124$; $0.8610$ vs $0.8595$) and excludes frozen-$R$ by $>15\sigma$ (`run_ebdf382395ff`, `run_23432b69eba8`).
2. Coincidence counts per direction: 50 right + 50 left at one station behave as $m=50$ in each direction, not $m=100$ (`run_ccab4d935cdd`). Prediction: two clusters meeting head-on mid-region will not merge into an $m=100$ cluster; each keeps its own $K$.
3. A leftward $m=100$ cluster is identical to its rightward mirror in total $\tau$ ($0.8671$ vs $\approx0.8668$) (`run_1f86dee900b7`).
4. In empty cells the switched deficit decays at $\approx4$--$6\%$/cell (gap $\tau$ $0.972\to0.989$ over 30 cells), refuting the constant-$Y$ empty rule of the corpus predicts, and the decay matches the leaked gauge sarn ($13.9$ units, thirds $8.5/3.5/1.9$) (`run_68609cc2c1cd`).
5. The switch is a load readout, not a latch: $Y=q_0R\,N$ with $\langle N\rangle\propto L$, $L$ leaking at $\approx0.047$/cell in empty cells and refilling at $\approx3$ units/cell in sarn cells. After a 30-cell gap $Y$ in a new $a=20$ region starts at $\approx0.3$ (not $0.95$), recovers in $\approx15$ cells, and the first 7 cells are re-depleted by $20.0$ units to $17.14$ (`run_c3f146ef1f7b`, `run_68609cc2c1cd`).
6. Prediction: a gap of $\approx60$ empty cells will empty the load ($0.95^{60}\approx0.05$), so the next sarn region will show a full pre-switch build again — $Y\approx0$ for the first $\lceil T/\tau\rceil$ cells, with first-cell depletion $\approx3$ units/cell — whereas a $\le5$-cell gap will leave $Y$ at $\ge80\%$ of full on re-entry.
7. Prediction: first-region depletion is an absolute take of $\approx3$ units/cell to fill $L^\star$, not $0.42a$: at $a=40$ the first 7 cells of a fresh region will end near $37$, not $17$, while $L^\star$ and post-onset $Y$ are unchanged from $a=6$.

The attached `predict` encodes Claims 1--5 in mean: per-direction groups, local $R$, a load $L$ that absorbs to $L^\star=K/(q_0\beta)$ during the $T$-building cells, leaks at $0.047$/cell in empty cells, and scales $Y$ by $L/L^\star$ on recovery.
