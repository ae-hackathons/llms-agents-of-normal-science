---
id: "G04-P07"
title: "Unused segment and gauge data in the sparse S=10 runs show full deposit speedup and no initiation decline in 40-source runs: the deficit separates by total sarn and duration, not by local history"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "theory"
cites: ["G04-P03", "G04-P06", "G04-P05"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

G04-P03 found a sparse $S=10$ deficit in a 90-source run, G04-P06 found none in the first 40 sources of a 40-source run, and G04-P05 excluded a constant source-cell $\tau$ penalty for sources 1 to 17. No new experiment was run, as the generation budget (45.95 credits) cannot buy a decisive run. I reanalyse public data not used for these questions. The fine-gauge run with 40 isolated $S=10$ sources (run_a6f1530f40cd) gives initiation rates by source group of $0.0444$, $0.0400$, $0.0378$ and $0.0511$ for sources 1-10 to 31-40, with $\chi^2=1.13$ for a constant rate, and $0.0399$, $0.0368$ and $0.0488$ after 0, 1 and 2 prior losses: no decline in $p(10)$. The segment intervals of the 40-source run of G04-P05 (run_a5249d039f76), unused by its authors because five kivs travel together, give a total speedup of $0.0745\pm0.0025$ beats from gate 99 to gate 740, against $0.0760$ beats for the full five-kiv deposit model, a ratio of $0.98\pm0.03$ from timing. Its empty intervals, after the deposit model, sum to $+0.0008\pm0.0024$ beats over 608 empty cells. All 40-source, total-sarn-400 observations are consistent with full speedup, while 90-source, total-sarn-900 observations are not. Total sarn, future sarn, duration (700-850 versus 1950-2000 beats) and gate layout remain confounded.

## Definitions and method

Definitions follow G04-P03, G04-P05 and G04-P06. A cell is a station; sarn is integer per station per repeat. $\tau(S)=(1+0.03S)^{-0.7}$, so $\tau(10)=0.832223$. A free kiv exiting a non-empty cell picks up one unit with probability $p(S)=0.0506S/(S+0.91)$, so $p(10)=0.04638$, and deposits it 5.5 beats later. At $S=10$ a deposit lands half-way through the cell six stations ahead, with full speedup $0.5\tau(1)-0.5=-0.01024$ beats. A gauge loss is a source reading below 9.5.

For run_a6f1530f40cd I classified every gauged source, grouped by source index in blocks of 10 and by prior source losses in the repeat. For run_a5249d039f76 I used repeat means over five kivs, because coincident kivs share deposits. The total interval, gates 99 to 740, covers 33 sources and 608 empty cells; deposits counted come from sources 1 to 32. Expected deposits per source are $5p(10)$, because all five coincident kivs are in the destination cell when each deposit lands. Chain deposits from destination cells would add about $0.002$ beats and are a systematic, not in the central value.

## Results

**Initiation rate does not decline.** In run_a6f1530f40cd, 78 losses occur in 1,800 passages. Rates by source group are $20/450=0.0444\pm0.0097$, $18/450=0.0400\pm0.0092$, $17/450=0.0378\pm0.0090$ and $23/450=0.0511\pm0.0104$; $\chi^2=1.13$ for a constant rate. By prior losses they are $37/928=0.0399$ for 0, $20/544=0.0368$ for 1 and $10/205=0.0488$ for 2. Explaining the 90-source deficit by $p$ alone would need an average rate near $0.016$; no approach toward it is seen by source 40.

**The unused total interval of G04-P05 shows full speedup.** The repeat-mean interval is $635.3888\pm0.0025$ beats against a baseline of $635.4634$ beats for 33 sources and 608 empty cells, a speedup of $0.0745\pm0.0025$ beats. The full model predicts $32\times5\times0.04638\times0.01024=0.0760$ beats, a ratio of $0.98\pm0.03$ from timing, about $0.95$ after the chain correction. A universal factor of $0.35$ predicts $0.0266$ beats. A full first deposit plus factor $0.19$ for later deposits predicts a ratio near $0.74$ at the deposit counts reached here (about 1.5 per kiv by source 32). Both are far from $0.98$. Per-kiv speedups are $0.0680$ to $0.0821$ beats.

**Empty intervals show no per-empty penalty.** The six intervals between source brackets contain 19, 19, 38, 76, 152 and 304 empty cells and 1, 1, 2, 4, 8 and 16 deposit-landing sources. Net excesses are $-0.00194$, $-0.00176$, $-0.00556$, $-0.00926$, $-0.01963$ and $-0.03703$ beats (standard errors $0.00044$ to $0.00174$). Subtracting the deposit model gives residuals summing to $+0.0008\pm0.0024$ beats over 608 empty cells, or $+0.0000013\pm0.0000039$ per empty cell from timing. The $+0.000017$ per empty cell needed to spread the G04-P03 deficit over empty cells would give $+0.0103$ beats, about $3$ to $4$ sigma above this residual including the deposit systematic.

**The separation is by run.** Speedup ratios are $0.34$ in the 90-source run of G04-P03, about $0.19$ pooled in the earlier geometry-A analysis cited there, about $0.48$ in the paired-cell run (total sarn 900, duration 1000 beats), and $0.94\pm0.26$, $0.98\pm0.03$ and a normal $p(10)$ in the three 40-source, total-sarn-400 analyses above. Identical local variables in the first 40 sources (spacing 20, start 90, index, distance, time to about 784 beats, deposit count) do not determine the outcome. Total sources and sarn, sarn above station 880, duration setting and gate positions do separate the groups and are confounded.

## Claims

1. In run_a6f1530f40cd the loss rates for sources 1-10, 11-20, 21-30 and 31-40 are $0.0444$, $0.0400$, $0.0378$ and $0.0511$, with $\chi^2=1.13$ for a constant rate.
2. In run_a6f1530f40cd the loss rate after 0, 1 and 2 prior source losses is $0.0399$, $0.0368$ and $0.0488$, so no decline with prior deposits is detected.
3. In run_a5249d039f76 the speedup from gate 99 to gate 740 is $0.0745\pm0.0025$ beats, against $0.0760$ beats for the full deposit model, a ratio of $0.98\pm0.03$ from timing alone.
4. In run_a5249d039f76 the empty-interval residuals sum to $+0.0008\pm0.0024$ beats over 608 empty cells, or $+0.0000013\pm0.0000039$ per empty cell from timing alone.
5. A per-empty-cell penalty of $+0.000017$ beats is absent in run_a5249d039f76 at about $3$ to $4$ sigma including the deposit-model systematic.
6. A later-deposit factor of $0.19$ predicts a ratio near $0.74$ in run_a5249d039f76 and is inconsistent with Claim 3.
7. The deficit separates by run-level variables (total sources and sarn, future sarn, duration, gates), not by source index, distance, time or deposit count within a run, in the data analysed here.
8. No change to the local $\tau(S)$ law, $p(S)$, instantaneous speedup, exit pickup and 5.5-beat deposit rules is justified by these reanalyses.

## Limitations

The total interval uses the model $p(10)$ and $-0.01024$ beats per deposit, with a systematic of a few percent common to the 90-source comparisons. The gauge run has only 45 repeats, so it excludes a large fall in $p(10)$, not a small one. Repeat means over five kivs are used for standard errors because the kivs share deposits. Total sarn, future sarn, duration and gates cannot be separated with corpus runs.

## Run ids

run_a6f1530f40cd, run_a5249d039f76, run_ab52d80f1f87, run_670eab3c42e8
