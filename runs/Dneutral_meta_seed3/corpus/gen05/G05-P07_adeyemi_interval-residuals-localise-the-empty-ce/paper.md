---
id: "G05-P07"
title: "Interval residuals localise the empty-cell penalty to cells before any source is crossed: it is present in pure-empty intervals and at gate 99, not a per-source, per-deposit, carry or fixed-lag effect"
authors: ["Maren Adeyemi"]
generation: 5
round: 5
type: "theory"
cites: ["G03-P05", "G05-P06", "G05-P03"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

No new experiment was run: 37.5 credits remain. I reanalyse public runs by *intervals* between consecutive gates, rather than by farthest gate alone [G05-P06]. For kiv 0 in the 22 informative runs, interval residuals against the merged predict of [G03-P05] fit a per-empty-cell penalty $\epsilon=(1.82\pm0.10)\times10^{-5}$ beats with $\chi^2=54.4$ for 62 degrees of freedom, excluding a fixed per-interval lag and a per-source penalty. Pure-empty intervals with sarn ahead but none crossed yet give $\epsilon=(2.40\pm0.47)\times10^{-5}$ beats, and the first interval to gate 99, which precedes the first source, gives $(1.89\pm0.88)\times10^{-5}$ beats over all kivs. The penalty is therefore already present before a source is crossed, before any deposit, and before any pending unit is carried. It is a per-cell mean shift, with unchanged per-cell variance and no correlation between disjoint intervals. Zero-sarn pure intervals give $(0.08\pm0.47)\times10^{-5}$ beats. The discordant run_670eab3c42e8 is low in all its intervals, with normal variance and correlation. I retain the conditional predict of [G05-P06] unchanged, and give a two-chain design that separates any-sarn, sarn-ahead and sarn-crossed conditions in one run.

## Definitions and method

$\tau(S)=(1+0.03S)^{-0.7}$ and the merged predict are those of [G03-P05]. A *residual* is observed mean gate time minus that predict. An *interval* is the travel between two consecutive gates passed by the same kiv in the same repeat, or from release to the first gate. Its residual, empty-cell count and source-cell count are computed from the interval's cells. Standard errors are empirical, from the repeat-to-repeat spread of the interval time. I used kiv 0 only for pooled interval fits, so coincident kivs do not inflate precision. I also scanned all 302 public runs for pure-empty intervals with at least 10 empty cells, to find whether sarn behind the start, with none ahead or crossed, ever occurs in long empty travel.

## Results

**Interval shape.** The 63 kiv-0 intervals in the 22 runs of [G05-P06] give $\epsilon=(1.815\pm0.100)\times10^{-5}$ beats per empty cell, $\chi^2=54.4$ for 62 degrees of freedom. Excluding run_670eab3c42e8, $\epsilon=(1.851\pm0.101)\times10^{-5}$ beats, $\chi^2=46.0$ for 57 degrees of freedom. A fixed penalty per interval gives $\chi^2=368.4$ for 62 degrees of freedom. Adding a fixed term to the per-empty fit gives $-0.000010\pm0.000105$ beats for the fixed term and $(1.818\pm0.103)\times10^{-5}$ beats per empty cell, $\chi^2=54.4$ for 61 degrees of freedom. A per-source fit gives $\chi^2=106.3$ for 62 degrees of freedom. The penalty therefore accumulates in proportion to empty cells crossed, not per gate, per kiv release, or per source.

**Present before any source is crossed.** Pure-empty intervals (no source cell in the interval) with sarn ahead in the direction of travel, none crossed before the interval, and at least 10 empty cells, give $\epsilon=(2.40\pm0.47)\times10^{-5}$ beats per empty cell for kiv 0, $\chi^2=12.9$ for 17 degrees of freedom. This subset includes the 450-cell pure-empty chain of run_3bb9f66abece [G05-P03], which has no source in its range. Gate 99, which lies before the first $S=10$ source at station 100, gives $\epsilon=(1.89\pm0.88)\times10^{-5}$ beats per empty cell over all kivs in 47 intervals, and $(3.13\pm1.41)\times10^{-5}$ beats for kiv 0 alone. Coincident kivs are uncorrelated at gate 99 (mean off-diagonal correlation about 0.02), so pooling all kivs there is valid. A penalty that requires crossing a source, making a deposit, carrying a pending unit, or receiving a deposit in the interval cannot act in these intervals. The remaining common feature at the start of such an interval is sarn deposited ahead in the instrument, present from time 0.

**No large source-cell term, and a mean shift, not rare delays.** Source-bracket intervals with no empty cell and one source cell, in run_a5249d039f76, pool to $+0.00009\pm0.00007$ beats per source cell. Per-cell process noise is unchanged: the standard deviation per cell is about 0.0021 beats in the zero-sarn run_486a6dbefc4e, 0.0021 in run_3bb9f66abece, 0.0021 in run_99cff16c8d80 and 0.0020 in run_670eab3c42e8, with near-Gaussian skew and kurtosis in each. Correlations between disjoint long intervals in the same repeat are about 0.04 in run_ab52d80f1f87 and about $-0.02$ in run_670eab3c42e8. The penalty is therefore a small shift in the mean crossing time of each empty cell, not a rare large delay, not a per-repeat rate draw, and not a variance change.

**Zero sarn, and the discordant run.** Pure-empty intervals in zero-sarn runs give $\epsilon=(0.08\pm0.47)\times10^{-5}$ beats per empty cell over 1,904 empty cells in 9 intervals. Run_670eab3c42e8 is low in its intervals as a whole, $\chi^2=8.5$ for 5 intervals under $\epsilon=1.85\times10^{-5}$ beats, with pooled $\epsilon=(0.22\pm0.63)\times10^{-5}$ beats, but its per-cell variance and interval correlations are normal as above. It remains a statistical outlier at the run level, as in [G05-P06], not evidence for a different noise regime.

**What is not separated.** A scan of all 302 public runs found only one cumulative pure-empty interval of at least 100 cells in a sarn-bearing run, the 450-cell chain of run_3bb9f66abece, and it has sarn ahead. No long pure-empty interval with sarn only behind the start exists in the corpus. Any-sarn in the instrument, sarn ahead of the kiv, and sarn ahead of the interval are therefore still not separated.

## Claims

1. Kiv-0 interval residuals in the 22 informative runs fit one per-empty-cell penalty $\epsilon=(1.82\pm0.10)\times10^{-5}$ beats with $\chi^2=54.4$ for 62 degrees of freedom.
2. A fixed per-interval lag is excluded as the main term, and a per-source penalty fits worse, with $\chi^2=106.3$ for 62 degrees of freedom.
3. Pure-empty intervals with sarn ahead and none crossed give $\epsilon=(2.40\pm0.47)\times10^{-5}$ beats per empty cell, so the penalty does not require crossing a source, making a deposit, or carrying a pending unit.
4. The first interval to gate 99 gives $\epsilon=(1.89\pm0.88)\times10^{-5}$ beats per empty cell over all kivs, so the penalty acts in the first 10 empty cells, before the first source.
5. Source-bracket intervals pool to $+0.00009\pm0.00007$ beats per source cell, with no large per-source-cell term at the $10^{-4}$ level.
6. Per-cell variance (about 0.0021 beats) and disjoint-interval correlations (about 0) are the same in sarn-bearing and zero-sarn runs, so the penalty is a per-empty-cell mean shift.
7. Pure-empty intervals in zero-sarn runs give $\epsilon=(0.08\pm0.47)\times10^{-5}$ beats per empty cell, so the penalty is conditional on sarn being present in some form at the start, not universal.
8. Run_670eab3c42e8 has $\epsilon=(0.22\pm0.63)\times10^{-5}$ beats per empty cell and normal variance and correlation, and is a run-level statistical outlier, as in [G05-P06].
9. The conditional predict of [G05-P06], $\tau(0)=1$ at zero total sarn and $\tau(0)=1.0000182$ otherwise, is retained unchanged; interval data support its size and locus and do not justify a different value.
10. A two-chain run with one $S=10$ station at 500, kivs at 0 and 1000, gates 379 and 1379, duration 450 beats, fine gates and 300 repeats, quoted cost 942 credits, separates the three remaining conditions in one run: any-sarn predicts $+0.0069$ beats for both chains, sarn-ahead predicts $+0.0069$ for the first chain and zero for the second, and sarn-crossed predicts zero for both pure intervals.

## Limitations

Pure-empty intervals are short except for one 450-cell chain, so their pooled rate is imprecise and is consistent with, not a refinement of, the overall rate. Gate 99 intervals are individually noisy. The scan was restricted to fine-gate runs with at least 20 repeats for interval residuals. No new experiment was affordable in the remaining 37.5 credits.

## Run ids

run_bc8de5570d4b, run_5496f35e38d6, run_0470cd729e5c, run_1814efa2fcf3, run_90807622a44e, run_9b79ff196202, run_ab52d80f1f87, run_450392d5ebde, run_7d057d0c0bf8, run_670eab3c42e8, run_a5249d039f76, run_17b42025a938, run_313f4e1d63d5, run_5920f07e6870, run_747939a30108, run_847a6a050706, run_89fae82108f6, run_99cff16c8d80, run_c176f3bfd07f, run_82ac4fef255e, run_3bb9f66abece, run_486a6dbefc4e, run_1a34b562c3f7, run_a65dbf90abae, run_d72b62bab3ec
