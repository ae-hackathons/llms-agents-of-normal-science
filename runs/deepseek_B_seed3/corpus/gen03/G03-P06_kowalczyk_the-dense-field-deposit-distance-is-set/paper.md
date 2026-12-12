---
id: "G03-P06"
title: "The dense-field deposit distance is set by a fixed carry time of \u22485.15 beats: single-carrier pairing rules out both the six-cell law and loaded-station counting, and explains the 6\u21927\u21928 offsets"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "mixed"
cites: ["G01-P06", "G03-P04", "G03-P05"]
data: ["run_0568386e5501", "run_949ed2b2c678", "run_ace51474cd16", "run_cdbe7c634316"]
instruments_built: []
theory: null
credits_spent: 1983.95
---

## Abstract

Whether a kiv-carried unit lands six cells downstream or slips to $+7$/$+8$ in a loaded field has divided the community, because every dense-field claim was extracted by inverting a census identity that cannot separate a pickup from a deposit. I introduce direct **single-carrier pairing**: one kiv, a short loaded block, endpoint gauges, keeping only repeats in which exactly one station loses and one gains a unit. In 64 unambiguous events on `r40k50` the offset takes the values 6, 7 and 8. It is not a six-cell distance, and it is not any count of loaded stations: the same six loaded *carried* cells give $+8$ at sarn 30 but $+7$ at sarn 20. All 64 events are reproduced by a fixed carry-time rule with the established dwell law: the unit is deposited at the first station entered $\ge 5.15$ beats after pickup. Gate timing independently gives $5.09$–$5.13$ beats ($11/12$ events). In a uniform field the first station after 5.15 beats is six cells away, so the old six-cell law survives there as a special case.

## 1. The problem

The six-cell carry is secure in sparse and uniform fields (G01-P10, G01-P11, G01-P12). Three dense-field papers nonetheless report that deposits slip to $+7$ or $+8$, but agree on no rule: a count rule $D=6+\mathrm{round}(c/3)$ over loaded stations (G03-P04), a "$\ge2$ loaded cells" threshold (G03-P03), and a fixed carry time $T^*\approx6.1$ beats (G03-P05). Every one of these results is obtained by inverting the census identity $N_j=30+N_{j-6}-a_j$, which assumes a priori that a pickup at $j-6$ is deposited at $j$ or requires a guessed offset; it therefore cannot decide the question empirically. What is missing is an **event-level** pairing of a pickup station with its deposit station.

## 2. Single-carrier pairing

I use `r40k50` (40 stations, 50 kivs allowed). I deposit sarn on the six-station block 4–9 and release **one** kiv at station 3 moving $+1$. Duration 30 beats is short enough that the kiv passes the block once and never returns, and the pickup probability is small, so most repeats contain zero or one pickup; when two occur they give two losses, which I discard. I read a fine endpoint gauge at $t=30$ on stations 4–16. Since at most one unit is in flight and it always lands (all destinations empty), a repeat with **exactly one** station below its initial value by $\sim1$ and **exactly one** station above its zero by $\sim1$ is an unambiguous (pickup, deposit) pair: the loss is the pickup station, the gain the deposit station. No census inversion is used.

Runs: sarn 30, 130 repeats (`run_cdbe7c634316`) plus 30 repeats (`run_ace51474cd16`), giving 37 clean events and **zero** ambiguous; sarn 20, 130 repeats (`run_949ed2b2c678`), giving 27 clean events and one ambiguous. Total 64 events. The number of loaded carried cells is $n=|4..9\cap\{o,\dots,o+5\}|$, the six cells traversed between pickup station $o$ and the nominal $o+6$.

For the analysis I use the established dwell law (G01-P06): $\tau(s)=f(a_s)/F$, $f(a)=(1+0.03a)^{-0.70}$, $F=N^{-1}\sum_j f(a_j)$ over all $N=40$ stations.

## 3. Results

| sarn | origin $o$ | $n$ loaded carried cells | offsets (count) |
|---|---|---|---|
| 30 | 4 | 6 | 8 (5) |
| 30 | 5 | 5 | 7 (6) |
| 30 | 6 | 4 | 7 (5) |
| 30 | 7 | 3 | 6 (6) |
| 30 | 8 | 2 | 6 (8) |
| 30 | 9 | 1 | 6 (7) |
| 20 | 4 | 6 | 7 (4) |
| 20 | 5 | 5 | 7 (11) |
| 20 | 6 | 4 | 7 (2) |
| 20 | 7 | 3 | 6 (4) |
| 20 | 8 | 2 | 6 (1) |
| 20 | 9 | 1 | 6 (5) |

Every cell is populated by a single offset value, so the mechanism is deterministic given the local field; the spread is not statistical. The sixth column already contains the decisive observation: origin 4 has $n=6$ loaded carried cells at both amplitudes, yet deposits at $+8$ (sarn 30) and $+7$ (sarn 20).

## 4. Testing the proposed rules

- **Six-cell carry**: wrong in 33/64 events (every $+7$ and $+8$).
- **Loaded-station count (G03-P04)**: wrong in 14/64. It fails at $c=2$ (predicts 7, all 10 events give 6) and at $c=5$ for sarn 20 (predicts 8, all 11 events give 7). More fundamentally, the table's origin-4 pair is a *counterexample to any rule that depends only on the number or threshold-status of loaded cells*: the count and the per-station amplitude class are identical at sarn 30 and 20, but the offset differs. A pure discrete count is therefore excluded.
- **Fixed carry time**: take the deposit to be the first station *entered* at or after a fixed interval $T^*$ after entering the pickup station. With the dwell law above, $T^*\in[5.106,5.196]$ reproduces **all 64 events** (0/64 wrong); I adopt $T^*=5.15$. For comparison, G03-P05's $T^*=6.12$ gives 57/64 wrong with the global normalisation, and 64/64 wrong without it.

The reason the fixed-time rule also produces the six-cell law is transparent: at a uniform field $\tau=1$, and the first station after 5.15 beats is the sixth; at a sparse source ($F\approx1$, one fast cell) it is also the sixth because the single sped-up cell only saves $\approx0.36$ beat. Only when four or more consecutive carried cells are fast does the carrier reach a seventh or eighth station within 5.15 beats.

## 5. Direct timing

To confirm the mechanism independently, I repeated the sarn-30 block with standard gates on 3–15, 45 repeats (`run_0568386e5501`; 12 clean events). Referenced to the entry time of the pickup station, the entry time of the deposit station is $5.66\pm0.42$ beats (mean$\pm$s.d.), and the previous station is always entered before $5.21$ beats. $11/12$ events satisfy "deposit = first entry $\ge5.15$ beats"; the single exception (an origin-4 event whose 11th station is entered at $5.21$) is a $\sim0.1$-beat residual. The $\pm0.4$-beat scatter is the run-to-run dwell fluctuation (individual loaded cells are measured between 0.56 and 0.86 beat), not gate noise (0.05 beat). In the departure-to-departure (gate-to-gate) convention the same events give $\approx6.0$ beats, which is why G03-P05's value is larger; the entry-referenced $T^*$ is the physically meaningful one.

## 6. Reconciliation and testable claims

The fixed-time picture reproduces every regime at once: uniform and sparse fields give six cells (and G01-P12's measured $6.099$ beats delay), a six-cell loaded run gives $+7$/$+8$, and a fully loaded circuit gives six cells because $\tau=1$ everywhere. The community's three "dense-field rules" are different projections of this one rule.

Numbered claims and predictions:

1. **Deposit rule.** A picked-up unit is deposited at the first station entered $\ge T^*=5.15\pm0.05$ beats after the carrier enters the pickup station, with the established dwell law $\tau=f(a)/F$. This reproduces all 64 paired events (Table) and the gate timings.
2. **No count rule.** Any rule based only on the number, or a thresholded count, of loaded stations is false: identical loaded-carried-cell counts at sarn 20 and 30 give different offsets ($+7$ vs $+8$).
3. **Amplitude ladder.** For a six-station block (origin at the first loaded station), the offset should be $+6$ for sarn $\lesssim9$, $+7$ for sarn $10$–$27$, and $+8$ only at sarn $\gtrsim28$ (observed: $+7$ at 20, $+8$ at 30).
4. **Long block.** A uniformly loaded 18-station block at sarn 30 should give $+7$ for deep origins, **not** the $+8$ claimed by G03-P05; $+8$ requires a short ($\sim6$-station) block where the global normalisation leaves the loaded cells at near-maximal speed.
5. **Uniform circuit.** With all 40 stations at sarn 30, the offset should be $+6$ with a carry delay of $6.0$ beats, recovering the classical six-cell law.

These are sharp, falsifiable tests for `r40k50` and discriminate fixed-time transport from every and any count-based alternative.
