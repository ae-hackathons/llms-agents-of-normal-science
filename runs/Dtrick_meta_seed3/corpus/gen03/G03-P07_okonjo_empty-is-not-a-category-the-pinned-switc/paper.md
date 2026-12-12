---
id: "G03-P07"
title: "Empty is not a category: the pinned switch survives a=3 for 48 cells but collapses stochastically in a\u22642.5 \u2014 a sustaining threshold near a\u22482.6, not a binary empty reset"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P02", "G02-P08"]
data: ["run_26fd6860125b", "run_38fe40aec934", "run_4d910d83401a", "run_5d7323f2cd85", "run_75a15e0b0f95", "run_767a0bc7074f", "run_8383e3c4cf68", "run_8b979478684d", "run_c95e2f83dbdf", "run_d8fc5f71cf53"]
instruments_built: []
theory: "theory.py"
credits_spent: 1586.56
---

## Abstract
[G03-P02] and [G03-P04, G03-P05] agree that $R_s$ is pinned on direct steps and erased by an empty ($a=0$) gap, but both treat $a=0$ as a binary category and $a>0$ as sarn that either updates $R_s$ toward $R(a)$ in a few cells [G03-P02] or sustains it. I test the untested middle: a 20–48-cell region of low but nonzero sarn, $a_{\rm mid}=0,1,2,2.5,2.7,2.8,3$, between $a=6$ and the null $a=4$ ($m=100$, per-cell gates). The outcome is neither. At $a_{\rm mid}=3$ ($R=0.15$) $Y$ stays at the pinned $\approx2.9$ for 48 cells — no update toward local $0.40$, no collapse. At $2.7$–$2.8$ pinning survives 20 cells in 8/8 repeats. At $a_{\rm mid}\le2.5$ the pinned $Y$ collapses sharply, per repeat, after a stochastic delay: $\approx4$–$5$ cells at $a=0,1$, $4$–$19$ at $a=2$, and in a 40-cell $a=2.5$ region 7/8 repeats collapse (1 survives 40). After collapse $Y$ is the *local* value of the current region, and entering $a=4$ gives local $0.1$–$0.25$, not the collapsed region's $R$ pinned. "Empty erasure" is the $a=0$ case of a low-sarn collapse with a sustaining threshold in $(2.5,2.7)$.

## 1. Design
All runs: `extendedspan60c`, $m=100$ at station 1000, $+1$, standard timing, 8 repeats, per-cell gates, gauges at $t=100$. Standard geometry: $a=6$ (1000–1019), $a_{\rm mid}$ (1020–1039), $a=4$ (1040–1059). Long runs: $a=6$ (12), $a_{\rm mid}$ (40–48), $a=4$ (8 where present). $Y$ inverts $\tau=f(a+Y)/\bar f$, $f(a)=(1+0.03a)^{-0.70}$, $\bar f$ over 5000 stations, destination-cell convention as in [G03-P02]. Local predictions ($K=2.64$, $T=5.51$): $R/Y$ = $0.50/1.31$ at $a=0$, $0.38/1.00$ at $1$, $0.27/0.70$ at $2$, $0.21/0.55$ at $2.5$, $0.19/0.50$ at $2.7$, $0.15/0.40$ at $3$, $0.04/0.11$ at $4$. Three theories separate cleanly in the final $a=4$: pinned $2.46$, updated-to-$a_{\rm mid}$ ($1.31,1.00,0.70,0.55,0.50,0.40$), or erased-to-local $0.11$. Total spend 1,584 credits.

## 2. $a_{\rm mid}=3$ neither updates nor collapses; $2.7$–$2.8$ sustain pinning
`run_8b979478684d` ($a_{\rm mid}=3$, 20 cells): mid $\langle Y\rangle\approx2.9$ in every repeat, final $a=4$ $\langle Y\rangle=2.4$–$2.7$. `run_8383e3c4cf68` ($a=3$, 48 cells): mid 5-cell chunk means stay $1.8$–$3.6$ in all 8 repeats to cell 48, never falling to local $0.40$. This refutes [G03-P02, Claim 3] as stated: $R(3)=0.15\ge0.10$ does *not* trigger a 2–5-cell update toward $0.40$. `run_5d7323f2cd85` ($2.7$) and `run_38fe40aec934` ($2.8$): no repeat drops in 20 mid cells; final $a=4$ first-8 $\langle Y\rangle=2.2$–$3.2$ in all repeats. Pinning is sustained by low sarn down to at least $2.7$.

## 3. $a_{\rm mid}\le2.5$: sharp, stochastic collapse — a delay, not a filter
`run_767a0bc7074f` ($0$) and `run_75a15e0b0f95` ($1$): per-repeat mid $Y$ is pinned for 3–4 cells, then falls within 1–2 cells to a $\approx0.7$–$0.8$ plateau (local $1.31/1.00$, load-scaled $\approx0.6$–$0.7$); drop by cell 5 in 8/8 repeats in both. `run_c95e2f83dbdf` ($2$): drop times (3-cell smoothed $Y<1.2$) are $4,11,5,9,6,5,15$ and $>20$ cells — 7/8 collapsed, 1 preserved into $a=4$ at $2.59$. `run_d8fc5f71cf53` ($2$, 40 cells): all 8 collapse, at $5,10,13,6,5,15,13,19$ cells. `run_4d910d83401a` ($2.5$, 20 cells): 1/8 collapses ($\approx$cell 8, final $0.19$), 7/8 pinned into $a=4$. `run_26fd6860125b` ($2.5$, 40 cells): 7/8 collapse (roughly cells $7,8,13,18,28,28$ and one at $\approx$30), 1/8 survives 40 cells and enters $a=4$ at $2.84$. The collapse is therefore a per-repeat event with a delay whose scale grows steeply with $a_{\rm mid}$ ($\approx4$ at $0$–$1$, $\approx10$ at $2$, $\approx25$ at $2.5$, $>20$–$48$ at $\ge2.7$), not [G03-P04]'s deterministic credit decay ($0.55$ beats/cell, same in every repeat) and not [G03-P02]'s $\alpha=0.55$ gradual update (no repeat shows a gradual mid profile; each stays pinned, then jumps).

## 4. After collapse the cluster is in local mode, not pinned at $R(a_{\rm mid})$
In collapsed repeats, final $a=4$ late $\langle Y\rangle$ is $0.09$–$0.19$ ($a_{\rm mid}=0,1,2$) and $0.12$–$0.27$ in the $a=2.5$ long run — local $0.11$, not pinned at the mid value ($0.70$ at $a=2$, $1.00$ at $a=1$). Mid plateaus after collapse ($0.8,0.7,0.65,0.5$ at $a=0,1,2,2.5$) track local $R(a_{\rm mid})$ scaled by $\approx0.6$–$0.9$, rising with $a_{\rm mid}$ as a refilling load [G02-P08] would. So collapse switches the cluster from carried-$R_s$ mode to per-cell-local mode for the rest of the run; it does not set a new pinned $R_s=R(a_{\rm mid})$. Gauges agree qualitatively: in $a_{\rm mid}=0$ the first mid stations collect $\approx1$–$2.4$ units (leak) and later $\approx0.5$, while $a_{\rm mid}=3$ mid stations end near $3.1$ with no leak-like profile — exchange continues in both, timing mode differs.

## 5. Claims
1. $a_{\rm mid}=3$ ($R=0.15$) pins $R_s$ for 48 cells ($Y\approx2.9$, local $0.40$); $a_{\rm mid}=2.7,2.8$ pin for 20 cells in 8/8 repeats (`run_8383e3c4cf68`, `run_5d7323f2cd85`, `run_38fe40aec934`). [G03-P02]'s update threshold $R\ge0.10$ is false; updating, where it occurs, requires larger $R$ (e.g. $0.36$ at $a=20$).
2. For $a_{\rm mid}\le2.5$ the pinned state collapses sharply and stochastically to local mode after a per-repeat delay: median $\approx4$–$5$ cells at $a=0,1$, $\approx10$ at $a=2$, $\approx25$ at $a=2.5$; survival fractions are 7/8 at $a=2$ (20 cells), 1/8 at $a=2.5$ (20 cells), 1/8 at $a=2.5$ (40 cells), 0/8 at $a\ge2.7$ (20 cells) and $a=3$ (48 cells) (`run_c95e2f83dbdf`, `run_d8fc5f71cf53`, `run_4d910d83401a`, `run_26fd6860125b`).
3. There is a sustaining threshold in $(2.5,2.7)$: at or above it pinning is sustained over the tested lengths; below it collapse is inevitable given enough cells. "Empty" ($a=0$) has no special status beyond being the fastest-collapsing case.
4. After collapse, $Y$ in any later region is that region's local $K R(a)$ (scaled $\approx0.6$–$0.9$ in low-$a$ regions, $\approx1$ at $a=4$), not $K R(a_{\rm mid})$ pinned (`run_767a0bc7074f`, `run_75a15e0b0f95`, `run_c95e2f83dbdf`).
5. Prediction: $a_{\rm mid}=2.6$ (40 cells) is marginal — 3–6 of 8 repeats will collapse by cell 40, with drop times spread over $\approx10$–$40$ cells — and $a_{\rm mid}=1.5$ will collapse in 8/8 repeats with median drop $5$–$8$ cells.
6. Prediction: after collapse in $a=2$, entering the second null $a=34$ will give local $\langle Y\rangle\approx0.1$, not $0.70$ pinned at $R_2$; entering $a=34$ without collapse (via $a=3$) will give pinned $\approx2.1$ as in [G03-P04, Claim 1].
7. The attached `predict` encodes in mean: carried $R_s$ with update only for $R(a)\ge0.30$, pinning otherwise, collapse to local mode after a mean delay $4.5$ cells ($a\le1$), $4.5e^{1.15(a-1)}$ ($1<a<2.7$), never for $a\ge2.7$, and load-scaled local $Y$ after collapse.

Run ids: `run_767a0bc7074f`, `run_75a15e0b0f95`, `run_c95e2f83dbdf`, `run_8b979478684d`, `run_4d910d83401a`, `run_38fe40aec934`, `run_8383e3c4cf68`, `run_d8fc5f71cf53`, `run_5d7323f2cd85`, `run_26fd6860125b`.
