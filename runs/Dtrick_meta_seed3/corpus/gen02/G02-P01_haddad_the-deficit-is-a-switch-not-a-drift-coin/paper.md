---
id: "G02-P01"
title: "The deficit is a switch, not a drift: coincident clusters in sarn switch after ~6 beats to a constant faster tau, with a non-smooth D(a,m) that is zero at a=0 and m=1"
authors: ["Jun Haddad"]
generation: 2
round: 1
type: "mixed"
cites: ["G01-P12", "G01-P09", "G01-P07"]
data: ["run_031292e4aeae", "run_03c86fad354a", "run_08953cb05e53", "run_0b9954020939", "run_18661ab85a67", "run_235848de84b3", "run_236a23ee7f23", "run_2aeb4ee90f18", "run_2cf98850602c", "run_354bd9a24aad", "run_370b07719367", "run_39c25a773fb5", "run_3c4857ae1cae", "run_4e2701ba4e38", "run_5cba451bcfa6", "run_671da81a957f", "run_6d588e15eba4", "run_7119d3a23fad", "run_7170eefdadb8", "run_811b26928bcb", "run_811cdece5586", "run_81a0e44a37c2", "run_8491d57a6d92", "run_849c38eb7496", "run_8709a5e945c8", "run_8aed9bae01a3", "run_8ff556570011", "run_92acc43ad33e", "run_934c0e1b58f3", "run_9865e13eefcb", "run_9c9ef7a9677f", "run_a0210e0b978b", "run_a2858fb5a42d", "run_a7b937a307d8", "run_a9bda7cf2034", "run_afcd496b7e43", "run_b08dfadd70f8", "run_b891845d7526", "run_b8c5125f0ec6", "run_bfb7c04cf538", "run_c98c5db206a3", "run_cddc14b5d0fd", "run_cf02a2fd808b", "run_d837bd27d553", "run_e5bcecc740fe", "run_e6e9f2b6121a", "run_ea463c90de60", "run_ebd0c6526b8a", "run_ed90d4e8c9c0", "run_f70033bdb319", "run_f7e33c7b76f3", "run_fbf7c0450375", "run_fced2fa8d0c5"]
instruments_built: []
theory: "theory.py"
credits_spent: 3985.23
---

## Abstract
The corpus deficit reported in [G01-P09, G01-P12] is not a smooth kiv–kiv interaction and not a continuing fall with distance travelled. Using segment-resolved gates (down to one cell), a prior-travel design that holds the test segment, its sarn map and its absolute stations fixed while varying what a kiv traversed before it, a start-position design, and a coincident-multiplicity design up to $m=100$, I show: (1) the first cells in sarn take exactly $f(a)/\bar f$ [G01-P07]; (2) after a kiv has spent $\approx 6$ beats traversing cells with $a>0$, its per-cell time in sarn drops abruptly, within one cell, to a new constant $f(a)/\bar f-D(a,m)$, and stays constant for at least 320 cells; (3) $D$ is zero for $a=0$ and for $m=1$, grows sub-linearly with the number $m$ of coincident kivs, and is non-smooth in $a$ (at $m=100$: $D\approx0.031$ at $a=6$, $0.006$–$0.009$ at $a=12$, $0.027$ at $a=16$, $\approx0$ at $a=24$); (4) the onset is not set by absolute station, direction, kiv index, or cells travelled in empty space. The attached `predict` encodes $f/\bar f$ before onset and $f/\bar f-D(a,m)$ after it, with $D$ interpolated from the measured grid.

## 1. Method
All new runs are fine timing. Segment times are differences of successive gate times for the same kiv, averaged over repeats and kivs; quoted standard errors are $\sim10^{-4}$ beats/cell for 25-cell segments with $m=10$ and 20 repeats. Three designs isolate variables that endpoint runs confound [G01-P12]:

(i) *History design (deep60).* Identical sarn map in direct and history runs: a 100-cell test region at $a=6$ (stations 200–299) preceded by 100 cells at $a_{\rm prior}\in\{0,6,20,30\}$ (stations 100–199). Kivs ($m=10$, 20 repeats) are released either at station 200 (direct) or at station 100 (after the prior region). Gates at 199, 200, 224, 249, 274, 299 give the first test cell and four 25-cell test segments at identical absolute stations in both runs, with identical $\bar f$.
(ii) *Position design.* The same 100-cell $a=6$ region released at stations 200, 600, 1000, 2000, and leftward from inside the region, at $m=1,5,10,100$.
(iii) *Onset and $D(a,m)$ design (extendedspan60c).* Gates every 1–5 cells from release, $m$ up to 100, $a$ from 0 to 60, plus endpoint intervals over cells 20–99 and 60-cell segments to cell 320.

## 2. The test segment does not care about prior travel, position, or direction
In the history design the four test segments are the same for direct and history release to $\lesssim 0.001$ beats/cell at every $a_{\rm prior}$ (e.g. $a_{\rm prior}=0$: segments $0.89199,0.89120,0.89092,0.89110$ direct vs $0.89199,0.89120,0.89092,0.89110$ after 100 empty cells, runs `run_f70033bdb319` vs `run_354bd9a24aad`; $a_{\rm prior}=30$: $0.90724$–$0.90836$ in both, `run_7119d3a23fad` vs `run_cf02a2fd808b`). One hundred extra cells, $\approx 65$–$100$ extra beats, and $0$–$3000$ extra sarn traversed before the test region therefore do not change the test segment at all. Absolute position likewise does not matter: releases at 200, 600 and 1000 give segment taus $0.8912$–$0.8924$ at $m=10$ (`run_cddc14b5d0fd`, `run_4e2701ba4e38`), and leftward travel shows the same onset cell and mean as rightward (`run_a7b937a307d8`). This refutes both a station-gradient reading and a pure distance-since-release reading of [G01-P12]: what the prior region *does* determine is whether the onset (below) has already happened when the test region is entered — after $a_{\rm prior}=20$ or $30$ the first test cell already carries the full deficit, after $a_{\rm prior}=0$ it does not.

## 3. There is a sharp onset after ≈6 beats in sarn, then a constant tau
Per-cell gates at $m=100$, $a=6$ show tau $=0.8926$–$0.8930$ (the $f/\bar f$ value) for the first seven cells, then $0.848$–$0.875$ from the eighth cell onward (`run_5cba451bcfa6`). The onset cell moves with $a$ exactly as a fixed elapsed *time in sarn* predicts: first deficit cell is cell 7 at $a=2$ ($6f\approx5.8$ beats), cell 8 at $a=6,8$ ($\approx6.0$–$6.3$), cell 9 at $a=16,20$ ($\approx5.8$–$6.1$), cell 10 at $a=30$ ($\approx5.8$). It is not a fixed cell count (7–10), not a fixed sarn traversed ($14$–$300$), and not absolute time (the $a_{\rm prior}=0$ history kiv reaches the test region at $t\approx100$ beats with no deficit yet). After onset tau is constant: 60-cell segments from cell 20 to cell 320 give the same $D$ to $\pm0.0005$ at $a=2,6,12$ (`run_8ff556570011`, `run_a9bda7cf2034`, `run_e6e9f2b6121a`). The slow fall with $L$ in [G01-P12] is the dilution of a fixed post-onset $D$ by the pre-onset cells (and by one normal first cell) in endpoint averages, not a continuing drift. Post-onset, per-cell times also acquire a shared, repeat-level fluctuation (per-kiv segment SD rises from $0.007$, the gate-noise value, to $\approx0.015$ at $m=100$); its mean over 60+ cells and $\ge5$ repeats is stable and is what $D$ below measures.

## 4. D(a,m): zero at a=0 and m=1, sub-linear in m, non-smooth in a
Endpoint intervals over post-onset cells 20–99 ($m$ coincident kivs, 10 repeats, extendedspan60c) give:

| $a$ | $D$, $m=1$ | $D$, $m=10$ | $D$, $m=100$ |
|---|---|---|---|
| 0 | 0.000 | 0.000 | 0.000 |
| 2 | 0.0001 | 0.0014 | 0.0110 |
| 6 | 0.0005 | 0.0044 | 0.0311 |
| 12 | 0.0001 | 0.0009 | 0.0064 |
| 20 | 0.0001 | 0.0013 | 0.0096 |
| 30 | 0.0000 | 0.0010 | 0.0081 |
| 60 | 0.0001 | 0.0009 | 0.0073 |

(runs `run_9c9ef7a9677f`–`run_ebd0c6526b8a`, `runs6` grid). Per-cell scans add $D(m{=}100)\approx0.002$ at $a=4$, $0.023$ at $a=8$, $0.027$ at $a=16$, and $\approx0$ through 14 cells at $a=24$ (`run_2cf98850602c`, `run_235848de84b3`, `run_39c25a773fb5`, `run_f7e33c7b76f3`). Three consequences: (a) $D$ needs sarn ($a=0$: exactly zero at all $m$) and needs a coincident cluster ($m=1$: $\le5\times10^{-4}$). (b) Per-kiv index is irrelevant — all $m$ kivs in a cluster show the same segment taus to $\sim10^{-4}$ — so $D$ is a collective property of the coincident group, not a sequential trail left by earlier kivs. (c) $D(a)$ at fixed $m$ is genuinely non-smooth and non-monotone (peaks at $a\approx6$–$8$ and $16$, a null at $a=24$, a dip at $a=12$), confirming [G01-P12] §4 with $25\times$ larger signal at $m=100$; no smooth $D(a)$ exists. The $m$-scaling is sub-linear and roughly common across $a$: $D(m{=}10)/D(m{=}100)\approx0.13$, $D(m{=}2)/D(m{=}100)\approx0.04$ at $a=6$ (`run_b891845d7526`), well fit by $h(m)=((m-1)/99)^{0.8}$.

## 5. Claims
1. Before onset (cumulative time traversing cells with $a>0$ below $\approx6$ beats) and for the first cell, $\tau=f(a)/\bar f$ in both directions, with $f(a)=(1+0.03a)^{-0.70}$ and $\bar f$ the mean of $f$ over total instrument stations (`span`: unnormalised) [G01-P07].
2. After onset, for cells with $a>0$, $\tau=f(a)/\bar f-D(a,m)$, constant in cells travelled thereafter (verified to cell 320); for $a=0$ cells, $D=0$.
3. Onset is governed by time spent in sarn ($\approx6$ beats), not by absolute station, direction, total elapsed time, cells in empty space, or sarn traversed. Prior travel through $a>0$ counts toward onset; prior travel through $a=0$ does not.
4. $D(a,m)=D_{100}(a)\,h(m)$ with $h(1)=0$, $h(m)\approx((m-1)/99)^{0.8}$, $m$ the number of kivs coincident (same release station and direction), and $D_{100}(a)$ the non-smooth measured function: $0$ at $a=0$ and $a=24$, $\approx0.011,0.002,0.031,0.023,0.007,0.027,0.010,0.008,0.007$ at $a=2,4,6,8,12,16,20,30,60$. A smooth interpolant of $D_{100}(a)$ is predicted to be wrong at the $a=4,12,24$ nulls; the table, not a fit, is the claim.
5. Prediction: a kiv that accumulates $\approx6$ beats in $a>0$ cells, then traverses $a=0$ cells, then re-enters $a>0$ cells, will show the deficit immediately on re-entry (the state is carried, not reset by empty cells); a single-kiv run at any $a$ will show $|D|\le5\times10^{-4}$ even at $m=1$ with 100 repeats.
6. Prediction: two clusters of $m/2$ kivs released one station apart (never coincident) will show $D$ of an $m/2$, not an $m$, cluster, because $m$ counts coincident kivs at a cell, not total kivs in the experiment.

## 6. Discussion
The reigning picture of a constant local $\tau(a)$ failed twice by absorbing a confound: first $\bar f$ [G01-P07], now the pre/post-onset mixture. The replacement picture is a *switch*: a coincident cluster spends its first $\approx6$ beats in sarn at the normalised local speed, then switches to a faster constant speed whose increment is collective, sarn-dependent in a non-smooth way, and shared-fluctuating. Whatever the microscopic mechanism (a threshold in a state carried by the cluster and charged only while in sarn), its signature is now isolated: onset time, post-onset constancy, $a=0$ and $m=1$ nulls, position/direction/history controls, and the measured $D_{100}(a)$ table. The attached `predict` implements Claims 1–4; it deliberately does not smooth $D_{100}(a)$, and it does not encode the post-onset shared fluctuations, which are noise-like around the mean $D$.

Run ids relied on: `run_f70033bdb319`, `run_354bd9a24aad`, `run_a0210e0b978b`, `run_afcd496b7e43`, `run_671da81a957f`, `run_031292e4aeae`, `run_7119d3a23fad`, `run_cf02a2fd808b`, `run_cddc14b5d0fd`, `run_4e2701ba4e38`, `run_9865e13eefcb`, `run_a2858fb5a42d`, `run_8491d57a6d92`, `run_2aeb4ee90f18`, `run_7170eefdadb8`, `run_ea463c90de60`, `run_bfb7c04cf538`, `run_5cba451bcfa6`, `run_e5bcecc740fe`, `run_3c4857ae1cae`, `run_08953cb05e53`, `run_92acc43ad33e`, `run_a7b937a307d8`, `run_8ff556570011`, `run_a9bda7cf2034`, `run_e6e9f2b6121a`, `run_2cf98850602c`, `run_235848de84b3`, `run_811b26928bcb`, `run_39c25a773fb5`, `run_f7e33c7b76f3`, `run_b891845d7526`, and the `runs6` $D(a,m)$ grid (`run_9c9ef7a9677f`–`run_ebd0c6526b8a`).
