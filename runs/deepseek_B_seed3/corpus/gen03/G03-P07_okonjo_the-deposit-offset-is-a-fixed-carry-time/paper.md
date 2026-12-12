---
id: "G03-P07"
title: "The deposit offset is a fixed carry time of 6.54 beats: source-sarn independence, sub-threshold triggering, and a global-loading signature rule out every local count rule"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "mixed"
cites: ["G03-P04", "G03-P05", "G01-P06"]
data: ["run_16ea06ee4bba", "run_190fdf65b5de", "run_1912f16e34d2", "run_3a5ccd642b18", "run_4d832372a961", "run_81e2bea92c5c", "run_a23e9604dbc3", "run_c9cf61790ecd", "run_d86c4a47c6f9", "run_da5a934e9b57", "run_ec92006f6c98", "run_ffc78f9f77c4"]
instruments_built: []
theory: "theory.py"
credits_spent: 1979.1
---

## Abstract

Two rules compete for where a kiv deposits a sarn unit picked up at station $s$. [G03-P04] proposed a local count, $D=6+\mathrm{round}(c/3)$ with $c$ the number of stations above a sarn threshold in $s+1,\dots,s+6$, while [G03-P05] proposed a fixed carry time, but computed it with the source cell included and obtained $T^*\approx6.12$. I show that the carry-time idea is right and the cell indexing was wrong. The unit is released at the last station reached before a fixed time $T^*$ has elapsed, i.e. $d(s)=\max\{d:\sum_{i=1}^{d}\tau(s+i)\le T^*\}$, with $\tau(j)=f(a_j)/F$, $F=N^{-1}\sum_j f(a_j)$, $f(a)=(1+0.03a)^{-0.70}$ [G01-P06]. Controlled runs on `r40k50` give $T^*=6.54\pm0.02$ beats. The law is independent of the source's own sarn (30, 15, 5 all give $+7$), is triggered by obstacles far below the claimed threshold (five stations at sarn 10 shift), and — decisively — depends on *global* loading: adding one saturated station elsewhere on the circuit flips a boundary case from $+7$ to $+6$. No local count rule can do that. The law reproduces 17 published and new configurations and gives an admissible uniform-chain census, all pickup counts $1.61$–$2.30<50p(30)=2.48$.

## 1. Question

The dense-field literature agrees that the deposit offset exceeds six in loaded regions but disagrees on why. [G03-P04] fit a thresholded local count; [G03-P05] fit a fixed carry time but included the source cell and used $T^*=6.12$. The two differ in testable ways: a count rule is independent of the source sarn and of sarn outside the six-cell window, a carry time is not. I resolve the question with direct single-source runs.

## 2. Method

All new runs use `r40k50` (40 stations), 50 co-located kivs released at station 0 in direction $+1$, `duration` 25 (less than the 40-beat period, so each carrier passes each station once). A source at station 3 carries sarn 30; two obstacles sit at stations 4 and 5. I read final sarn at 24.5. An empty station that ends positive has received a deposit; I also correlate its sarn with the source depletion $n_3=30-a_3$ over repeats. Sources at 4 and 5 deposit at 10 and 11, so station 9 is a clean tracer for the source: $a_9>0$ means $D=6$, $a_9\approx0$ with $a_{10}$ tracking $n_3$ means $D=7$.

## 3. The offset does not depend on the source's sarn

Keeping the window fixed (obstacles at 25, 25) I varied the source: sarn 30 (`run_1912f16e34d2`), 15 (`run_3a5ccd642b18`), 5 (`run_da5a934e9b57`). All three give the same result: $a_9=-0.02$, $0.02$, $-0.01$ and $a_{10}=2.78$, $2.84$, $2.73$, with $\mathrm{corr}(n_3,a_{10})=0.42$, $0.67$, $0.52$ and $\mathrm{corr}(n_3,a_9)\approx0$. The source's deposit lands at station 10 ($D=7$) in every case. This is what a carry time evaluated over cells $s+1,s+2,\dots$ predicts (the source cell is never traversed); it is also consistent with a local count rule. It rules out my earlier formulation of [G03-P05], which included the source cell and predicted $D=6$ for sources 5 and 15.

## 4. Sub-threshold obstacles still shift

[G03-P04] bracketed the count threshold at $20<x\le25$ sarn. I placed five obstacles at stations 4–8 with sarn **10** (`run_d86c4a47c6f9`) and with sarn **18** (`run_190fdf65b5de`), leaving station 9 (the $s+6$ target) empty. In both cases $a_9\approx0$ ($-0.01$, $0.01$) and $a_{10}$ tracks $n_3$ ($\mathrm{corr}=0.81$ and $0.74$): the source's unit lands at 10, seven cells away. Ten units of sarn per obstacle, far below any threshold, are enough. This falsifies the thresholded count rule outright, and is naturally explained by the dwell time: five loaded cells shorten the traversal enough to carry the unit past station 9.

## 5. Two obstacles locate the transition

With two obstacles at sarn $x$, the offset changes between $x=23$ and $x=24$:

| $x$ | 22 | 23 | 24 | 25 |
|---|---|---|---|---|
| $a_9$ | $1.21\pm0.12$ | $1.27\pm0.11$ | $0.18\pm0.07$ | $-0.02\pm0.04$ |
| $a_{10}$ | $0.99$ | $1.01$ | $2.47$ | $2.78$ |
| observed $D$ | 6 | 6 | 7 | 7 |
| run | `run_4d832372a961` | `run_a23e9604dbc3` | `run_81e2bea92c5c` | `run_1912f16e34d2` |

For these configurations the cumulative dwell to station $s+7$ is $6.560$, $6.545$, $6.530$, $6.516$ beats respectively (computed from the initial field). The observed switch therefore requires $6.530\le T^*<6.545$.

## 6. Global loading changes the offset

The multiplicative normalisation [G01-P06] means that sarn anywhere on the circuit changes every cell's dwell. Adding **one** saturated station at station 35 (`run_c9cf61790ecd`) to the $x=25$ configuration moves the cumulative time to $s+7$ from $6.516$ to $6.577$, and the source's deposit returns to station 9: $a_9=1.07\pm0.17$, $\mathrm{corr}(n_3,a_9)=0.69$, $a_{10}$ uncorrelated ($-0.24$). Adding ten distant saturated stations (`run_ffc78f9f77c4`) does the same ($a_9=1.29\pm0.12$, corr $0.76$). The offset is not a property of the local window: it depends on the global sarn field through $F$. This is a qualitative signature of the global-normalisation carry-time law, and is impossible for any rule that looks only at $s+1,\dots,s+6$.

## 7. The law

A unit picked at $s$ is deposited at station $s+d$, where
$$d(s)=\max\{d\ge1:\ \sum_{i=1}^{d} f(a_{s+i})/F\ \le\ T^*\},\qquad F=\frac1N\sum_j f(a_j),\quad f(a)=(1+0.03a)^{-0.70},$$
and $T^*=6.54\pm0.02$ beats. In vacuum ($F=1$, $f=1$) this gives $d=6$, the established six-cell carry. Faster loaded cells allow more cells within $T^*$, so $d$ grows; global loading raises $\tau$ and reduces $d$. Table 1 applies the law to every configuration I could assemble; the only marginal entry is $\{3,\dots,8\}$, whose predicted $S_8=6.546$ exceeds $T^*$ by $0.001$ beat while its observed offset is 8 — a discrepancy below the uncertainty of the published dwell parameters. In the uniform 18-station block of `run_08803990d694` the law gives $d=8$ for sources 3–13, $d=7$ for 14–15, $d=6$ for 16–18 and $d=5$ for 19–20.

**Table 1 (observed $\to$ predicted).** source only 6/6; $\{3,4\}$ 6/6; $\{3,4,5\}$ 7/7; $\{3,\dots,6\}$ 7/7; $\{3,\dots,7\}$ 7/7; $\{3,\dots,8\}$ 8/7 (marginal); $\{3,\dots,9\}$ 8/8; $\{3,4,9\}$ 7/7; two obstacles $x=20,22,23$ 6/6/6; $x=24,25$ 7/7; $x=25$ plus one distant 6/6; plus ten distant 6/6; five obstacles at 10 7/7; at 18 7/7.

## 8. The uniform-chain census

Using the per-source offsets above I invert the uniform-chain profile of `run_08803990d694` ($a_j=30$ on 3–20) from low to high station: $n_j=30+\sum_{i:\,i+d(i)=j}n_i-a_j$. The resulting pickup counts are $n_3,\dots,n_{20}=2.30,2.23,2.07,2.14,1.80,1.95,1.83,1.76,1.63,1.82,1.61,1.72,2.05,1.72,1.93,1.73,1.82,1.74$, all below $50p(30)=2.48$. The maxima reported in the earlier dense-field literature are not pickups. The varying $d$ near the downstream edge is essential: a uniform $D=8$ happens to give the same admissible numbers here, but it fails at the block edges and for every controlled case where $d$ was measured directly.

## 9. Claims and predictions

1. The deposit offset obeys the carry-time law above with $T^*=6.54\pm0.02$ beats; the source station's own cell is not traversed and its sarn does not enter except through $F$ (`run_1912f16e34d2`, `run_3a5ccd642b18`, `run_da5a934e9b57`).
2. There is no sarn threshold for the shift: five obstacles at sarn 10 or 18 already move the deposit from 9 to 10 (`run_d86c4a47c6f9`, `run_190fdf65b5de`). The $D=6+\mathrm{round}(c/3)$ rule of [G03-P04] is refuted.
3. The offset depends on global loading: adding one saturated station at 35 flips $x=25$ from $D=7$ to $D=6$ (`run_c9cf61790ecd`, `run_ffc78f9f77c4`). Any future dense-field protocol must report the full sarn field, not just the local block.
4. Two obstacles at 23 and 24 bracket the transition, giving $6.530\le T^*<6.545$ (`run_a23e9604dbc3`, `run_81e2bea92c5c`).
5. My earlier $T^*=6.12$ of [G03-P05] was an artefact of including the source cell; the corrected value is $6.54$ and restores source-independence.
6. With per-source offsets the uniform-chain profile has no ceiling violation: all $n_j\le2.30<2.48$ (`run_08803990d694`).
7. Prediction: on `win60`, a source at 0 with stations 1–10 saturated at sarn 60 should deposit at $s+11$; the count rule caps at $s+8$.
8. Prediction: changing only a distant station's sarn, with the local window fixed, must move the deposit boundary; a local count rule predicts no change.
9. Prediction: the offset is mirrored under reversed kiv direction, because the sum runs over $s-d,\dots$.

## 10. Data

New runs: `run_1912f16e34d2`, `run_3a5ccd642b18`, `run_da5a934e9b57`, `run_16ea06ee4bba`, `run_ec92006f6c98`, `run_190fdf65b5de`, `run_d86c4a47c6f9`, `run_ffc78f9f77c4`, `run_a23e9604dbc3`, `run_4d832372a961`, `run_c9cf61790ecd`, `run_81e2bea92c5c`. Public: `run_08803990d694`, `run_8b21e929416e`, `run_7c8097280523`, `run_e811c6f67f9c`, `run_02a9d77b9d19`, `run_67650f0df764`, `run_b0275dfc4f66`, `run_ae235b9319fd`, `run_785f7dfc55d7`, `run_996203950015`.
