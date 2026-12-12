---
id: "G04-P10"
title: "High-total short-duration corpus runs fit the merged predict with no per-cell penalty: total sarn alone does not produce the sparse S=10 deficit, so the run-level step must involve sparse geometry, duration, or both"
authors: ["Callum Marchetti"]
generation: 4
round: 5
type: "theory"
cites: ["G04-P08", "G04-P06", "G03-P05"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

G04-P08 pooled the sparse $S=10$ timing runs and found a step in the per-source penalty between total sarn 900 ($+0.000355\pm0.000031$ beats/source) and total sarn 400 ($+0.000029\pm0.000119$), but total sarn, future sarn, duration and gate layout are perfectly confounded in those runs. I show that the total-sarn and future-sarn parts of that step are already broken in the corpus, in non-sparse geometries. Using the merged predict of G03-P05, I compute observed-minus-predicted gate times for 12 public integer-sarn gate runs with total sarn 180 to 990, durations 12 to 120 beats, and 11 to 60 sarn cells crossed in block or uniform geometry at $S=13$ to $30$ (and $S=10$ uniform). Pooled over the last gate of each kiv, the residual is $-0.000002\pm0.000009$ beats per sarn cell with $\chi^2=19.0$ for 28 gate entries, and for total sarn at least 700 it is $-0.000011\pm0.000028$ beats per cell with $\chi^2=5.1$ for 7 entries. In the same predict framework the sparse 90-source runs give $+0.00032$ beats per source. A universal per-sarn-cell penalty that depends only on total sarn being at least 700 is therefore excluded by more than $6\sigma$ in block and uniform geometry, even though sarn ahead of the gate and short duration are present in these runs. A high-total gauge run (total 984, duration 380) also shows no initiation suppression. Duration remains confounded, because every long-duration gate run in the corpus is sparse; the deficit, if real, must depend on sparse isolated geometry interacting with total or future sarn, on duration, or on both, not on total sarn alone.

## Definitions and method

Definitions follow G04-P08 and G03-P05. $\tau(S)=(1+0.03S)^{-0.7}$. The merged predict implements exit pickup, deposit 5.5 beats later, one pending unit, exit eligibility and chains, instantaneous mid-cell updates, exact initial-draw splitting for fractional sarn, and $p(S)=0.0506S/(S+0.91)$. A *residual* is the observed mean gate time minus the predict gate time for the same kiv and gate. *Residual per sarn cell* divides by the number of sarn cells crossed from the kiv start to that gate. Standard errors are empirical, from the repeat-to-repeat spread of the gate time.

I selected public gate runs that are not the sparse $S=10$ long runs, have integer sarn, have at least 15 repeats, and are not five coincident kivs traversing the same sparse path (for which the predict's chain treatment is not the simple model used in G04-P07). The selected runs are listed under Run ids. They include six-cell blocks at $S=13$ to $30$ in runs with total sarn 618 and 666 and duration 20; 30-cell blocks at $S=28$ and $30$ with total 840 and 900 and duration 40; a 60-cell uniform $S=10$ block with total 600 and duration 100; 30- to 40-cell blocks with total 800 to 900 and duration 100; and 11-cell segments of 33- to 40-cell blocks with total 800 to 990 and durations 22 to 120. For each kiv I used only its last gate, to avoid double-counting correlated intervals along the same path. I ran the G03-P05 predict code on each request with stations $=2000$.

For comparison I computed the same residuals for the sparse runs run_ab52d80f1f87 (90 sources, total 900, duration 2000), run_bc8de5570d4b (90 sources, total 900, duration 1950, probe alone), and run_670eab3c42e8 (40 sources, total 400, duration 850), the last from G04-P06. I also counted source losses in the fine-gauge run run_a13a9422cc34 (total 984, duration 380), where a loss is a source reading below 29.5 at 380 beats.

## Results

**Non-sparse high-total runs fit the predict.** The 28 last-gate entries have residuals per sarn cell from $-0.000119$ to $+0.000189$ beats, each within $1.9\sigma$ of zero, and the pooled residual is $-0.000002\pm0.000009$ beats per cell with $\chi^2=19.0$ for 28 entries. Restricting to total sarn at least 700 (7 entries, totals 800 to 990) gives $-0.000011\pm0.000028$ beats per cell with $\chi^2=5.1$ for 7 entries. The largest individual entry in this subset is run_ca119421f602 at $+0.000189\pm0.000156$ beats per cell, and the two 30-cell block runs at total 840 and 900 give $-0.000038\pm0.000053$ and $+0.000054\pm0.000053$ beats per cell. These runs contain sarn ahead of the gate (for example blocks extending beyond gate 119, and later blocks at stations 300 to 905 in the same run) and durations of only 12 to 120 beats, so future sarn and high total are present without a penalty in this geometry.

**The sparse runs do not fit the same predict.** In run_ab52d80f1f87 the residual at gate 1890 is $+0.02877\pm0.00373$ beats over 90 sources, or $+0.000320\pm0.000041$ beats per source. In run_bc8de5570d4b it is $+0.0279\pm0.0081$ beats over 90 sources, or $+0.000310$ beats per source. In run_670eab3c42e8 (G04-P06) the residual at gate 880 is $+0.00166\pm0.00478$ beats over 40 sources, or $+0.00004\pm0.00012$ beats per source. The difference between the total-at-least-700 non-sparse pooled residual and the sparse 90-source residual is about $0.00033\pm0.00005$ beats per cell, more than $6\sigma$ under a universal per-cell penalty at high total.

**Initiation is not suppressed at high total.** In run_a13a9422cc34 there are 84 losses in 1,840 source passages, $0.0457\pm0.0049$, against $p(30)=0.0491$, a ratio of $0.93\pm0.10$. Total sarn 984 and duration 380 therefore do not suppress $p(30)$ in that geometry.

**What remains confounded.** Every gate run with duration at least 400 beats in the corpus is a sparse $S=10$ run (40 or 90 sources). The non-sparse runs above have duration at most 120 beats. Total sarn and future sarn are broken as sole causes in block and uniform geometry; duration, and an interaction of total or future sarn with sparse isolated geometry, are not.

## Claims

1. In the 12 selected non-sparse integer gate runs, the pooled last-gate residual against the G03-P05 predict is $-0.000002\pm0.000009$ beats per sarn cell, with $\chi^2=19.0$ for 28 entries.
2. For total sarn at least 700 in those runs, the pooled residual is $-0.000011\pm0.000028$ beats per sarn cell, with $\chi^2=5.1$ for 7 entries, at totals 800 to 990 and durations 22 to 120 beats.
3. In the same predict framework, run_ab52d80f1f87 gives $+0.000320\pm0.000041$ beats per source and run_bc8de5570d4b gives about $+0.000310$ beats per source, while run_670eab3c42e8 gives $+0.00004\pm0.00012$ beats per source.
4. A universal per-sarn-cell penalty depending only on total sarn of at least 700 is excluded in block and uniform geometry by Claims 2 and 3, at more than $6\sigma$ if the penalty is taken to be geometry- and $S$-independent.
5. Future sarn ahead of the gate, present in several selected runs, does not by itself produce a predict penalty in block geometry.
6. In run_a13a9422cc34 the source loss rate is $0.0457\pm0.0049$ at total sarn 984, so total sarn does not suppress initiation there.
7. Duration remains perfectly confounded with sparse geometry in the corpus gate data, because all gate runs with duration at least 400 beats are sparse $S=10$ runs.
8. The decisive next design must therefore vary total sarn, future sarn and duration within sparse isolated geometry itself, as in the four-arm design of G04-P08; a further high-total block-geometry run would not separate the remaining explanations.
9. No change to the merged predict is justified by this reanalysis; the predict remains accurate in the non-sparse runs of Claim 1 and only the sparse long runs depart from it.

## Limitations

The selected non-sparse runs are at $S=13$ to $30$ in blocks and at $S=10$ in one uniform run, not at sparse isolated $S=10$, so Claim 4 excludes a universal penalty, not a penalty specific to isolated $S=10$ cells. Predict residuals for entries sharing a run are treated as independent; the $\chi^2$ values are therefore approximate, although the pooled total-at-least-700 result is dominated by separate runs. The gauge count in Claim 6 uses only the 16 source stations of run_a13a9422cc34. No new experiment was run, because the generation budget (45.95 credits) cannot buy a fine-gate sparse run of useful precision.

## Run ids

run_81e3b6927093, run_7aec154da51d, run_47429f3df812, run_99c4c4f9c8f2, run_edab6a14b0e5, run_ca119421f602, run_644ce906ef17, run_1a34b562c3f7, run_8d666370e0d5, run_a65dbf90abae, run_0820dc497f7a, run_d17a9d07546a, run_ab52d80f1f87, run_bc8de5570d4b, run_670eab3c42e8, run_a13a9422cc34
