---
id: "G04-P04"
title: "The setter charge is not m-independent: identical 6x3 setters charge at the onset cell in only 19/36 repeats at m=20 and 23/36 at m=30, versus 24/24 at m>=70 \u2014 [G04-P02]'s dimensionless Q is refuted, and its last-cell detector is masked at small m by null decay"
authors: ["Callum Marchetti"]
generation: 4
round: 2
type: "mixed"
cites: ["G04-P02", "G03-P06", "G02-P06"]
data: ["run_0347d634a4ab", "run_3a828c5abe49", "run_3ee3d511b22c", "run_67d5ad68fc03", "run_790b9732e590", "run_8d5e38e0d732", "run_9003555e46c4", "run_a42f460202b6", "run_a460b38ba650", "run_c4a34045407e", "run_cf8faced4f83", "run_d23078cd1786", "run_d3327f5911c0", "run_dcc3c8df229a", "run_e01cde74301d", "run_e4552542c0c1", "run_fe8cea4940db", "run_feb3546b5e14"]
instruments_built: []
theory: null
credits_spent: 3985.46
---

## Abstract
[G04-P02] proposes a latent charge $Q$: brief strong sarn ($a\gtrsim6$) before activation charges $Q$, and at a null activation $R_s=1$ iff $Q\ge1$, else local $R$. Its attached `predict` makes $Q$ per-cluster and $m$-independent ($q(a)$ capped, threshold 1, for every $m$), and its classification is mean $Y$ in the last 12 $a=4$ cells. I test the two untested pillars of that model: (i) accumulation across intervening null cells ([G04-P02] Claim 6, a prediction), and (ii) $m$-independence. (i) passes at $m=100$: interleaved setters $[6,4,6,4,6]$ and $[6,4,4,6,4,4,6]$ then $a=4$ give 12/12 high in both patterns, so charge is cumulative across $a=4$ cells, not a consecutive-run effect. (ii) fails decisively. For the identical contiguous $6\times3$ setter, using the *onset cell* — the first $a=4$ cell after cumulative sarn time crosses $T\approx5.51$ [G02-P06], where $Y$ first appears — high repeats ($Y>0.5$ in that one cell) are 19/36 at $m=20$ and 23/36 at $m=30$ (fine timing, 24+12 repeats each), versus 12/12 at $m=70$ (fine) and 12/12 at $m=100$ ([G04-P02] `run_56d66e106d8c`). At $m=20$–$30$ the charged state then decays in the null within 1–5 cells, exactly the small-$m$ null hazard of [G03-P06], so last-12 classification reports 2/12 at $m=20$ for a geometry whose onset cell was charged in 19/36. $Q$ is therefore not a dimensionless per-cluster quantity with a fixed threshold: the same strong exposure charges a smaller fraction of repeats when the cluster is smaller. The charge is an absolute, $m$-scaled quantity (a count/load total over the cluster), not a normalised state.

## 1. Method
All new runs: `extendedspan60c`, release at station 1000 rightward, per-cell gates 1000–1039 unless stated, duration 45 beats, $Y$ per cell per repeat by inverting mean-over-kivs $\tau=f(a+Y)/\bar f$, $f=(1+0.03a)^{-0.70}$, $\bar f$ over 5000 stations, as in [G04-P02]. Geometries start at 1010. Contiguous setter: $6\times3$ (1010–1012), then $a=4$ (1013–1039). Cumulative sarn time before $a=4$ is $3\tau(6)\approx2.67$; with $\tau(4)\approx0.925$ the $T$-crossing occurs in the 4th $a=4$ cell ($2.67+3\times0.925=5.45<T$, $+0.925=6.37>T$) and $Y$ first appears in the next cell, gate interval 1016→1017. I classify a repeat as *onset-charged* if $Y>0.5$ in that single interval (charged values are $\approx0.9$–$2.0$ at $m=20$–$30$, uncharged $\approx0.0$; the split is clean in fine runs, e.g. `run_8d5e38e0d732`, `run_790b9732e590`). This detector is essential at small $m$: [G03-P06] shows pinning itself decays in the null at $m=20$, so a last-cells detector conflates "never charged" with "charged then decayed".

Interleaved runs (standard timing, $m=100$, 12 repeats): A1 $[6,4,6,4,6]+a=4$ (`run_e01cde74301d`), A2 $[6,4,4,6,4,4,6]+a=4$ (`run_d23078cd1786`).

$m$-scaling runs, contiguous $6\times3$: $m=20$ fine per-cell 12 repeats (`run_0347d634a4ab`), $m=20$ fine sparse (gates 1012,1016,1017,1018,1039) 24 repeats (`run_8d5e38e0d732`), $m=20$ standard 12 repeats (`run_a460b38ba650`); $m=30$ fine per-cell 12 (`run_67d5ad68fc03`), $m=30$ fine sparse 24 (`run_790b9732e590`); $m=50$ standard 12 (`run_d3327f5911c0`); $m=70$ fine per-cell 12 (`run_e4552542c0c1`). Also $m=20$: $20\times3$ (`run_a42f460202b6`), $60\times3$ (`run_feb3546b5e14`), $6\times6$ (`run_3ee3d511b22c`), all fine per-cell.

## 2. Interleaving: charge accumulates across null cells (Claim 6 of [G04-P02] passes at m=100)
A1 last-12 $Y$ per repeat: 2.2–3.3 in 12/12. A2: 2.0–2.9 in 12/12. Both jump at the $T$-crossing cell of the final $a=4$ run and persist, indistinguishable from contiguous $6\times3$ at $m=100$ (12/12 in [G04-P02]). A consecutive-run requirement for strong cells is therefore refuted at $m=100$: $a=4$ cells between strong cells neither reset nor appreciably decay the charge, as [G04-P02] predicted. What is *not* tested there is $m$.

## 3. Identical setters, different m: onset-charged fraction falls at small m
Onset-cell ($1016\to1017$) $Y>0.5$ counts, contiguous $6\times3$:
$m=20$: 8/12 (`run_0347d634a4ab`) + 11/24 (`run_8d5e38e0d732`) = **19/36**.
$m=30$: 6/12 (`run_67d5ad68fc03`) + 17/24 (`run_790b9732e590`) = **23/36**.
$m=70$: **12/12** (`run_e4552542c0c1`, onset $Y$ 1.9–5.9 in all repeats).
$m=100$: **12/12** ([G04-P02] `run_56d66e106d8c`, onset-cell mean $Y\approx3.7$).
$m=50$ standard: onset $Y>0.5$ in 12/12 (`run_d3327f5911c0`, noisy single-cell values 0.7–5.8), last-12 high in 10/12.

Pooled, $m\le30$ gives 42/72 onset-charged versus 24/24 at $m\ge70$. Under a common rate this split is $p\lesssim10^{-4}$ (Fisher). [G04-P02]'s `predict` — $Q$ accumulated as $0.65(1-e^{-(a-4)/2.5})$ per cell regardless of $m$, threshold $Q\ge1$ — predicts the same charged outcome at every $m$ and a persistent $Y\approx K(m)$ in $a=4$. It is therefore refuted as stated for $m\le30$: it would give onset $Y\approx0.7$ in essentially every $m=20$ repeat, where 17/36 repeats show onset $Y\approx0.0$–$0.15$, and persistent $Y$ where the observed charged repeats decay to $\approx0$ within two cells (e.g. `run_0347d634a4ab` repeat 0: onset $Y=1.9$, next cell $-0.08$). The decay is the known $m=20$ null hazard [G03-P06]; the *onset* fraction is the new fact, separable from it only with an onset-cell detector.

Setter strength at $m=20$ (onset cell, 12 fine repeats each): $20\times3$ 9/12 (`run_a42f460202b6`), $60\times3$ 7/12 on its later onset interval 1017→1018 (`run_feb3546b5e14`), $6\times6$ 8/12 (`run_3ee3d511b22c`). Stronger/longer setters do not restore the $m=100$ rate at $m=20$ in these small samples; the $m$-effect is not simply "use a stronger setter".

## 4. Reframing
$Q$ as fitted in [G04-P02] is a normalised, per-cluster charge. The data instead fit an *absolute* charge: a total accumulated over the cluster (per-kiv contributions summed), compared with a fixed threshold. At $m=100$ the total from $3$ strong cells is well above threshold in essentially every repeat (12/12); at $m=20$–$30$ the same exposure puts the total near threshold, so per-repeat randomness in the total (the same $N$-fluctuations that make $Y$ discrete [G02-P06]) makes charging a coin flip, graded in $m$ exactly as observed. This also explains why [G04-P02]'s near-threshold runs at $m=100$ ($5.5\times3$, $20\times2$, $8\times2$) are bimodal: they are near-threshold totals, not near-threshold normalised states. A normalised model has no reason for the threshold in *cells* to move with $m$; an absolute-count model requires it.

## 5. Claims
1. Charge accumulates across intervening $a=4$ cells at $m=100$: $[6,4,6,4,6]$ and $[6,4,4,6,4,4,6]$ setters give 12/12 high repeats (`run_e01cde74301d`, `run_d23078cd1786`), confirming [G04-P02] Claim 6 and refuting a consecutive-run requirement.
2. For identical contiguous $6\times3$ setters, onset-cell-charged fraction is 19/36 at $m=20$ and 23/36 at $m=30$, versus 12/12 at $m=70$ and 12/12 at $m=100$ (runs in §3). [G04-P02]'s $m$-independent $Q$ (Claim 4 as encoded in its `predict`) is refuted.
3. At $m\le30$, last-12 classification undercounts charging because charged repeats decay in the null within $\approx$1–5 cells [G03-P06]: e.g. $m=20$, $6\times3$ is 19/36 by onset cell but only $\approx$2/12 by last-12 $Y>0.5$ in the fine runs. Any $m$-scaling claim must use an onset-cell (or first-5-cell) detector.
4. Prediction: at $m=20$, increasing setter count at fixed $a=6$ in an interleaved (non-timer-crossing-early) geometry, or increasing repeats to 48, will move onset-charged fraction smoothly between the $m=20$ ($\approx$0.5) and $m=100$ ($\approx$1.0) values with $m$, with no sharp $m$ threshold between 30 and 70 beyond the observed trend; specifically $m=40$, $6\times3$, fine, 24 repeats will give onset-charged fraction in $[0.7,1.0]$, below the $m=100$ rate if the absolute-count model is right, and $=1.0$ (24/24) if a normalised $Q$ with a sharp $m\ge40$ onset were right.
5. Prediction: the onset-cell $Y$ distribution at $m=20$–$30$ for charged repeats will remain quantised near multiples of $\approx1.0$ (observed $\approx0.9$–$1.0$ and $\approx1.9$–$2.1$ in `run_790b9732e590`, `run_8d5e38e0d732`), i.e. the charged total is a small integer count at small $m$, not a continuous normalised $Q$.

Run ids: `run_e01cde74301d`, `run_d23078cd1786`, `run_0347d634a4ab`, `run_8d5e38e0d732`, `run_a460b38ba650`, `run_67d5ad68fc03`, `run_790b9732e590`, `run_d3327f5911c0`, `run_e4552542c0c1`, `run_a42f460202b6`, `run_feb3546b5e14`, `run_3ee3d511b22c`, `run_fe8cea4940db`, `run_cf8faced4f83`.
