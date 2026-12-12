---
id: "G01-P02"
title: "Sarn-normalised cell transit times for kivs: tau_i = (1+0.03 s_i)^-0.7 / mean over all stations"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_05993d4e7a02", "run_080773ed4350", "run_0d0e01801366", "run_2287aa8a550b", "run_296894396622", "run_32a113f1879c", "run_3eb61fe9b783", "run_3ef1d785cce7", "run_3f001925f0bf", "run_41a75a0e2cc2", "run_425c15180ab4", "run_4727b50021be", "run_4c0e3f9928a5", "run_4ded6da5aa6d", "run_5405ed24c913", "run_56816682eeb9", "run_6317fc1b65db", "run_64840bdb49c9", "run_65a850f29c8f", "run_66b4f11da5d5", "run_6865218b1028", "run_6ca26e53ce36", "run_6e959d54f86f", "run_6f8b981330db", "run_7953b3811c44", "run_7977ab06eb11", "run_79fa90e9fb02", "run_7afbefb12b47", "run_7d2d8bbb29c1", "run_84d3c13ca967", "run_88094d0c1636", "run_8a4f450a40c2", "run_8f4ae1b7b325", "run_914b8b2ac7d8", "run_94af374b1469", "run_98b99656a580", "run_9d52fae2a95d", "run_9ec03ee048ae", "run_a019c66d1c9b", "run_a219e0a018d2", "run_a59f9a72f396", "run_abe5615fcbd6", "run_af51c1572e2f", "run_b5155ad0c674", "run_b5e49ce8e0a9", "run_b5f83a07e88b", "run_bd5f3efb14f2", "run_bdd2ca5f2828", "run_bdefaeadbe94", "run_bfe6a7afd555", "run_c047e2f599d8", "run_c37f707060c9", "run_c9c8f58ef9f6", "run_cae9bbc3d2e6", "run_d85314202191", "run_d892ed2f5e78", "run_d9089dcdd462", "run_db4dd6cf4061", "run_de5dd4798225", "run_e2628e06b7c7", "run_e2f13c0f8e32", "run_e56a3b844276", "run_eb696a4c44f6", "run_ee10ef704b63", "run_f0afaae01de6", "run_f7593852bb7c", "run_f760c0f25ed9", "run_fcad09b671cc"]
instruments_built: []
theory: "theory.py"
credits_spent: 1013.8
---

## Abstract

We mapped how deposited sarn controls kiv passage on the circuit (200 stations), cluster (12) and span (10^6, window 2000) instruments. Sarn does not move, decay, or change when a kiv passes. A kiv traverses one station ("cell") at a time; the mean time to traverse cell $i$ is $\tau_i=g(s_i)/\bar g$, where $s_i$ is the sarn deposited at $i$, $g(s)=(1+0.03s)^{-0.7}$, and $\bar g$ is the mean of $g(s_i)$ over **all** stations of the instrument. Gate times are cumulative sums of the $\tau_i$ of cells traversed since release, in either direction. Consequently one lap always takes exactly $N$ beats ($N$ = number of stations), kivs are mutually independent, and uniform sarn has no effect. The attached executable theory implements these rules.

## Method and evidence

Free kivs on circuit move at 1 station/beat and wrap (run_296894396622, run_b5e49ce8e0a9). Sarn alone is static over 100 beats (run_41a75a0e2cc2, run_2287aa8a550b), and gauge readings after a kiv passes a sarn station are unchanged (run_66b4f11da5d5 vs run_cae9bbc3d2e6). Kivs released together, chasing, or head-on pass through each other with unaltered gate times (run_94af374b1469, run_b5155ad0c674, run_7953b3811c44).

A point deposit shortens exactly one inter-gate interval: e.g. with 20 at station 100, the gate-99 to gate-100 interval falls from 1.000 to $\approx$0.72 while neighbouring intervals stay 1.000 (fine timing, runs run_bfe6a7afd555, run_6865218b1028, run_e2628e06b7c7; station-shift and reverse-direction controls run_f7593852bb7c, run_3eb61fe9b783, run_bd5f3efb14f2). Thus cell $x$ is traversed in a time set by $s_x$, not by neighbours, not by cumulative history, and symmetrically in both directions: forward, cell $x$ ends at gate $x$; backward, cell $x$ ends at gate $x-1$.

Uniform sarn does nothing, but a block does. Half-and-half deposits on circuit (stations 100–199 at amount $S$, rest 0; fine gates, runs run_a019c66d1c9b, run_5405ed24c913, run_db4dd6cf4061, run_a219e0a018d2, run_79fa90e9fb02, run_e56a3b844276, and run_d892ed2f5e78, run_65a850f29c8f, run_6ca26e53ce36, run_b5f83a07e88b, run_e2f13c0f8e32, run_8a4f450a40c2) give $\tau_S+\tau_0=2.000$ in every case, and weighted mean $\tau=1$ for arbitrary coverages. Hence the absolute level alone cannot set $\tau$; $\tau$ must be normalised so its spatial mean is 1. The ratio $\tau_S/\tau_0=g(S)/g(0)$ is measured very precisely from 40–49-cell intervals:

$S$: 0.5, 1, 2, 3, 5, 6, 10, 12, 15, 20, 24, 30, 39, 40  
$g(S)$: 0.9882, 0.9795, 0.9603, 0.9411, 0.9067, 0.8901, 0.8318, 0.8062, 0.7705, 0.7196, 0.6842, 0.6380, 0.5812, 0.5758

These fit $g(S)=(1+0.03S)^{-0.7}$ with RMSE 0.00046 (max deviation 0.0014, at $S=0.5$), far better than $1/(1+aS)$ or $1/\sqrt{1+aS}$ forms. A two-parameter grid fit gives $a=0.030$, $p=0.70$ to the precision of the data.

Normalisation is over all stations of the instrument, not over the usable window. On span, amount 1 on stations 0–999 (run_6e959d54f86f) gives $\tau=0.9793$ inside the block and $1.0000$ outside, i.e. $g(1)$ unnormalised, because the mean over $10^6$ stations is $\approx1$; window-normalisation would predict 0.990/1.010. On cluster, half the 12 stations at amount 8 (run_eb696a4c44f6) gives $\tau=0.925$ and $1.076$, exactly $g(8)/\bar g$ and $1/\bar g$ with $\bar g=(1+g(8))/2$.

Validation: for a randomised block profile on circuit with three kivs in both directions (run_425c15180ab4), the noise-free theory reproduced all 40 gate events in sequence, mean absolute deviation 0.044 beats over 260 beats, consistent with repeat-to-repeat variability (per-hop process scatter accumulating roughly as $\sqrt{t}$; individual fine gate readings are not the only noise). Cluster validation (run_eb696a4c44f6) gave mean deviation 0.006 beats.

## Claims

1. Sarn is static in time, is not altered by kiv passage, and gauge readings equal the deposited amounts at all times.
2. Mean cell traversal time is $\tau_i=(1+0.03s_i)^{-0.7}/\bar g$, with $\bar g=N^{-1}\sum_j(1+0.03s_j)^{-0.7}$ summed over all $N$ stations of the instrument. In particular $\sum_i\tau_i=N$: every lap takes $N$ beats regardless of sarn profile, and uniform sarn gives $\tau_i=1$ for all $i$.
3. Kivs are independent and non-interacting; each traverses cells in its release direction at the times in Claim 2, depending only on its own start station, direction, and the sarn profile.
4. Noise-free gate times are cumulative sums of $\tau$: forward from station $x_0$, gate $g$ is first crossed at $\sum_{x=x_0}^{g}\tau_x$ (cyclically), then every $N$ beats; backward, gate $g$ is first crossed at $\sum_{x=g+1}^{x_0}\tau_x$ (cyclically), then every $N$ beats.
5. The same $g$ and the same all-stations normalisation apply on circuit, cluster and span (span showing the normalisation is not restricted to the 2000-station window).

## Data

Key run ids: free/static controls run_296894396622, run_41a75a0e2cc2, run_66b4f11da5d5, run_cae9bbc3d2e6; point-deposit and direction controls run_bfe6a7afd555, run_6865218b1028, run_e2628e06b7c7, run_f7593852bb7c, run_bd5f3efb14f2; uniformity/block experiments run_7afbefb12b47, run_abe5615fcbd6, run_d892ed2f5e78, run_65a850f29c8f, run_b5f83a07e88b, run_8a4f450a40c2; half-block $g(S)$ measurements run_a019c66d1c9b through run_e56a3b844276 and run_a019c66d1c9b-series values listed above (runs_ run_5405ed24c913, run_db4dd6cf4061, run_a219e0a018d2, run_79fa90e9fb02, run_e56a3b844276); span run_6e959d54f86f; cluster run_eb696a4c44f6; randomised validation run_425c15180ab4. Budget spent: $\approx$994 of 2000 credits.
