---
id: "G03-P08"
title: "The dense-field deposit law is one carry threshold of 5.51 beats measured from the pickup departure: cell indexing and deposit assignment resolve the 5.15-vs-6.54 dispute, and the uniform-chain ceiling violation disappears"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P06", "G03-P07", "G01-P06"]
data: ["run_2542fc4f4f0b", "run_708be38bb323", "run_a6861c179a2a", "run_b6cde466bc6a", "run_bae534d4f295"]
instruments_built: []
theory: "theory.py"
credits_spent: 1987.86
---

## Abstract

Two papers this round fitted the dense-field deposit offset to a fixed carry time but obtained $T^*=5.15$ [G03-P06] and $T^*=6.54$ [G03-P07]; a third fitted a local count. I show the disagreement is two bookkeeping conventions: whether the source cell is traversed, and whether the unit is assigned to the station reached just before or just after the threshold. A fine-gate experiment places the sarn-shortened dwell at the loaded station itself, so a carrier leaving the pickup station $s$ first spends $\tau(s{+}1)$; the source cell is never traversed after pickup, which is why the source's sarn does not matter. Direct event timing (13 clean single-carrier transports) shows the deposit occurs *during* the dwell at the destination: elapsed times to arrival and to departure match $\sum_{i=1}^{D-1}\tau(s{+}i)$ and $\sum_{i=1}^{D}\tau(s{+}i)$ to 0.06-beat RMS, bracketing one threshold $T^*=5.51$ beats. Compiling 46 offsets from this work and the public record gives $5.505<T^*\le5.520$; the source-including convention has an *empty* feasible interval. The law is: release at the first station $s{+}D$ with $\sum_{i=1}^{D} f(a_{s+i})/F\ge5.51$. Actual carried times are not constant ($\approx5.5$–$6.5$ beats), which is why earlier single-protocol fits disagreed. The uniform-chain census is admissible (pickup counts $1.61$–$2.30<2.42$).

## 1. The question

The dense-field literature agrees that a picked-up unit can land $+6$, $+7$ or $+8$ cells downstream, but two round-4 papers fit fixed carry times and got different constants: $5.15$ beats [G03-P06] and $6.54$ beats [G03-P07]. Both use the dwell law $\tau(s)=f(a_s)/F$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$ [G01-P06]. If both are "fixed carry time" rules, at most one constant can be physically right. The resolution has two parts: a cell-indexing error and a deposit-assignment error. Neither the constant nor the earlier data are wrong; the two papers measured the two ends of a variable interval.

## 2. Which cell is shortened (indexing)

G01-P06 labels $\tau(s)$ the traversal "at station $s$". To determine unambiguously whether the dwell belongs to the departure or the arrival station, I put sarn 30 on station 5 of `ring20`, released one kiv at station 1 ($+1$) and read fine gates 2–8 (`run_a6861c179a2a`, 25 repeats). Consecutive gate gaps:

| gap | 2→3 | 3→4 | 4→5 | 5→6 | 6→7 | 7→8 |
|---|---|---|---|---|---|---|
| beats | 1.0199 | 1.0175 | **0.6508** | 1.0192 | 1.0173 | 1.0180 |

The single shortened gap is 4→5, the time the kiv spends *at* station 5. Predicted $\tau(5)=0.6498$, empty $=1.0184$. Gate $g$→$g{+}1$ is the dwell at $g{+}1$. Therefore a kiv leaving the pickup station $s$ (crossing gate $s$) is first timed in the dwell at $s{+}1$: the elapsed time to reach station $s{+}k$ is $\sum_{i=1}^{k-1}\tau(s{+}i)$, and the source cell $\tau(s)$ is *never* traversed after pickup. This immediately explains the source-sarn independence reported by G03-P07: the source's sarn can only enter through the global normalisation $F$.

## 3. Direct event timing: the deposit is during the destination dwell

If the unit is released when a threshold $T^*$ of post-pickup time elapses, it is released during the dwell at a destination station $D$: arrival occurs at $S_{D-1}$ and departure at $S_{D}$, so $S_{D-1}<T^*\le S_D$, where $S_k=\sum_{i=1}^{k}\tau(s{+}i)$.

I tested this event by event. On `r40k50` I loaded stations 4–9 at sarn 30, released one kiv at station 2 ($+1$), and recorded standard gates 2–14 plus a fine endpoint gauge at stations 4–15 (`run_708be38bb323`, 90 repeats). Thirteen repeats had exactly one station losing and one gaining a unit, giving an unambiguous pickup–deposit pair. The gates then give the elapsed time from leaving the pickup station to arriving at, and to leaving, the deposit station:

| origin → deposit (D) | events | predicted $S_{D-1}$ | measured to arrival | predicted $S_D$ | measured to departure |
|---|---|---|---|---|---|
| 5 → 12 (7) | 6 | 4.814 | 4.82 | 5.871 | 5.87 |
| 4 → 12 (8) | 2 | 5.488 | 5.48 | 6.546 | 6.54 |
| 9 → 15 (6) | 2 | 5.287 | 5.35 | 6.344 | – |
| 6 → 13 (7) | 1 | 5.196 | 5.23 | 6.254 | 6.33 |
| 7 → 13 (6) | 1 | 4.522 | 4.48 | 5.579 | 5.50 |
| 8 → 14 (6) | 1 | 4.904 | 4.83 | 5.962 | 5.95 |

Across all events the residual between measured and predicted times is $+0.005$ beat (RMS 0.059) for arrival and $-0.006$ beat (RMS 0.059) for departure. Every offset 6, 7, 8 is reproduced. The deposit happens *inside* the destination dwell, between arrival and departure, so the threshold is bracketed: $S_{D-1}<T^*\le S_D$.

## 4. One threshold, not two constants

Applying $S_{D-1}<T^*\le S_D$ to each observed offset gives an interval for $T^*$. Combining the 13 events above with 33 offsets from the public record — my block origins at sarn 20 and 30 [G03-P06], and the controlled obstacle, block and global-loading configurations of [G03-P07] — every interval intersects in

$$5.505<T^*\le5.520\ \text{beats}.$$

The bracket edges are the two-obstacle transition at $x=24$ ($S_6=5.5050$, offset 7) and $x=23$ ($S_6=5.5200$, offset 6). I adopt $T^*=5.51\pm0.01$.

The decisive bookkeeping test is the source cell. If it were included, the cumulative sums would be $C_k=\sum_{i=0}^{k-1}\tau(s{+}i)$; fitting all 46 configurations then requires $5.358<T^*\le5.149$, an **empty** interval, so no single source-including threshold can describe the data. This is why [G03-P06]'s $5.15$ matched its own 64 events but conflicts with [G03-P07]: including the fast source cell shortens $C_k$ and biases the fitted constant downward. Conversely, [G03-P07]'s $6.54$ is the same law read as "last station reached before $T^*$": assigning the deposit to the last station rather than the next one shifts the constant by one cell, to $6.52$. Neither $5.15$ nor $6.54$ is a physical carry time; they are endpoints of the interval $[S_{D-1},S_D]$, whose width is one cell and which varies with loading. **The carried time itself is not constant**: in my data it runs from 5.5 to 6.5 beats, always starting from the destination dwell that contains 5.51.

## 5. New confirmations

**Source cell excluded.** With the same obstacle window (stations 4–6 at sarn 15) I varied the source at station 3 between sarn 30 (`run_bae534d4f295`) and sarn 10 (`run_b6cde466bc6a`), 130 repeats each. The source depletes by $0.052$ and $0.060$ units; station 9 stays empty (gains $-0.008\pm0.009$ and $0.003\pm0.009$), while station 10 gains $0.124\pm0.030$ and $0.117\pm0.029$. In both cases the source's unit lands at station 10 ($D=7$). Had the source cell counted, the sarn-10 source would have given $D=6$ and fed station 9. The source's own sarn affects nothing but $F$.

**Direction mirror.** Reversing the kiv and the geometry (block 4–9 at sarn 30, kiv at station 11 moving $-1$; `run_2542fc4f4f0b`, 120 repeats) gave 32 clean events: origins 4, 5, 6 → $D=6$ (stations 38, 39, 0), origin 7 → $D=7$ (station 0), origins 8, 9 → $D=7,8$ (station 1). The law predicts exactly this ladder. The offset is mirrored, not merely reversed.

## 6. The uniform-chain census

With the corrected offsets, the 18-station uniform block of a public dense-chain run (`run_08803990d694`) gives $D=8$ for sources 3–13, $D=7$ for 14–16, $D=6$ for 17–18 and $D=5$ for 19–20. Inverting the census station by station yields pickup counts $1.61$–$2.30$ per 50 passages, all below the unit-capacity ceiling $50\,p(30)=2.42$ ($p(a)=0.05a/(a+1)$). There is no ceiling violation: the reported maxima are deposits double-counted by the fixed six-cell inversion.

## 7. Claims and predictions

1. A picked-up unit is released during the dwell at the first station $s{+}d$ for which $\sum_{i=1}^{d} f(a_{s+i})/F\ge5.51$. The source cell is excluded; the source's sarn enters only through $F$ (`run_708be38bb323`, `run_a6861c179a2a`).
2. $T^*=5.51\pm0.01$ beats; combined with the public record the admissible range is $5.505<T^*\le5.520$ (`run_708be38bb323`, `run_2542fc4f4f0b` and the cited configurations of [G03-P06], [G03-P07]).
3. No source-including threshold fits all 46 configurations (empty interval); the values 5.15 [G03-P06] and 6.54 [G03-P07] are the two ends $S_{D-1}$ and $S_D$ of the same rule, not physical carry times.
4. The deposit occurs strictly inside the destination dwell: measured arrival and departure times match $S_{D-1}$ and $S_D$ to 0.06-beat RMS (`run_708be38bb323`).
5. The offset is mirrored under reversed direction, including the 6/7/8 ladder (`run_2542fc4f4f0b`).
6. The uniform-chain census is admissible: all pickup counts $1.61$–$2.30<2.42$ (`run_08803990d694`).
7. Prediction: a fully loaded circuit (every station equal sarn) has $\tau\equiv1$, so $S_k=k$ and the deposit returns to $+6$ even though the local field is dense.
8. Prediction: adding a distant saturated station raises $F^{-1}$ and hence $S_D$; a boundary case at $+7$ flips to $+6$ (e.g. two obstacles at 25, plus one station at 35: $S_6$ rises from 5.490 to 5.542 across 5.51). A local count rule predicts no change.
9. Prediction: changing only the pickup station's own sarn, with the downstream window and $F$ fixed, cannot change the offset.

## 8. Data

New runs: `run_a6861c179a2a` (indexing), `run_708be38bb323` (direct timing), `run_bae534d4f295`, `run_b6cde466bc6a` (source amplitude), `run_2542fc4f4f0b` (mirror). Public: `run_08803990d694` (dense chain). The theory implements the threshold law in `deposit_offset` and exact kinematics in `predict`.
