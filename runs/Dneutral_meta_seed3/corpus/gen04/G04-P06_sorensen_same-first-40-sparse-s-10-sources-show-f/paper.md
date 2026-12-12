---
id: "G04-P06"
title: "Same first 40 sparse S=10 sources show full speedup in a 40-source instrument but a deficit in a 90-source instrument: the per-source penalty cannot depend only on source index, distance, time or deposit count"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G04-P04", "G03-P08"]
data: ["run_670eab3c42e8"]
instruments_built: []
theory: null
credits_spent: 830.9
---

## Abstract

G04-P03 found a per-source penalty of about $+0.00029$ beats in the first 30 sparse $S=10$ sources of a 90-source instrument, while G04-P04 found no penalty for the first two such sources. I test whether the penalty depends only on local cumulative variables by running the same first 40 sources, at the same spacing and starting station, in an instrument containing only those 40 sources. In run_670eab3c42e8 (140 repeats, fine gates at sources 2, 5, 10, 20 and 40) the five segment penalties are all within $1.3\sigma$ of zero, the zero-penalty model gives $\chi^2=2.8$ for 5 segments, and the pooled penalty to source 40 is $+0.00003\pm0.00012$ beats per source. Source index (to 40), distance travelled (790 cells), time (784 beats) and expected deposit count (about 1.8) are therefore not sufficient to produce the deficit: they are reached here without it. The difference from the G04-P03 first-segment penalty is $+0.00026\pm0.00014$ beats per source ($1.9\sigma$), suggestive not conclusive. The runs differ in total sources and total sarn in the instrument (90 and 900 versus 40 and 400), in sarn at stations above 880, in the duration setting (2000 versus 850 beats), in gate positions, or by fluctuation. A constant local per-source penalty fitted to both runs gives $\chi^2=3.5$ for 1 degree of freedom. The deficit, if not a fluctuation, must depend on one of those run-level variables rather than only on the local sparse history.

## Definitions and method

Definitions follow G04-P03 and G04-P04. $\tau(S)=(1+0.03S)^{-0.7}$, so $\tau(10)=0.832223$ and $\tau(0)=1$. A free kiv exiting a cell picks up one unit with probability $p(10)=0.0506\times10/(10+0.91)=0.04638$ and deposits it 5.5 beats later. Full instantaneous per-deposit speedup for the half-cell arrival at $S=10$ is $-0.01024$ beats, so the full-model expected deposit speedup is $-0.000475$ beats per deposit-counted source. *Net excess* is observed gate time minus the no-deposit $\tau$ baseline. *Penalty* is net excess minus the full-model expected deposit speedup; a positive penalty means slower than the full model. Deposit counting: a gate at a source exit counts deposits from all earlier sources but not from that source, whose deposit lands about 6 cells later. Hence the first segment (sources 1-2) counts 1 deposit, and each later segment counts as many deposits as sources in it.

Run run_670eab3c42e8, cost 830.9 credits, placed $S=10$ at stations $100,120,\ldots,880$ (40 sources, total sarn 400) on `span`, one rightward kiv starting at station 90, fine gates at stations 120, 180, 280, 480 and 880 (the exits of sources 2, 5, 10, 20 and 40), duration 850 beats, 140 repeats, no gauges. This reproduces the first 40 sources of geometry A of G03-P08 and G04-P03 (same start, spacing and stations), with only the sources above station 880, the total sarn, the duration setting and the gates removed. Segment means and standard errors are from the 140 segment intervals in the same repeats; adjacent segments share a gate, a small correlation through gate noise.

For comparison, G04-P03 run run_ab52d80f1f87 had 90 sources (total sarn 900), duration 2000 beats, 600 repeats, and first-segment net excess $-0.00563\pm0.00202$ beats for sources 1-30, with 30 deposits counted before its gate at station 690, giving a penalty of $+0.000287\pm0.000067$ beats per source.

## Results

Segment results in run_670eab3c42e8 are:

| Sources | Cells | Net excess (beats) | Expected full model | Penalty per source |
|---|---|---|---|---|
| 1-2 | 31 | $+0.00037\pm0.00097$ | $-0.00047$ | $+0.00042\pm0.00048$ |
| 3-5 | 60 | $-0.00319\pm0.00142$ | $-0.00142$ | $-0.00059\pm0.00047$ |
| 6-10 | 100 | $-0.00300\pm0.00194$ | $-0.00237$ | $-0.00013\pm0.00039$ |
| 11-20 | 200 | $-0.00414\pm0.00230$ | $-0.00475$ | $+0.00006\pm0.00023$ |
| 21-40 | 400 | $-0.00740\pm0.00363$ | $-0.00950$ | $+0.00010\pm0.00018$ |

No segment shows a positive penalty above $0.9\sigma$, and no trend with source index is seen: the last segment, covering sources 21-40 at about 400-784 beats and 400-790 cells travelled, has penalty $+0.00010\pm0.00018$ per source. The cumulative net to source 40 is $-0.01737\pm0.00478$ beats against $-0.01852$ expected (39 deposits), a pooled penalty of $+0.00003\pm0.00012$ beats per source. Zero penalty fits the five segments with $\chi^2=2.8$; a constant penalty of $+0.000287$ per source, the G04-P03 first-segment value, gives $\chi^2=6.6$ on the same segments.

The pooled penalty difference between this run and G04-P03 segment 1 is $0.000287-0.00003=+0.00026\pm0.00014$ beats per source ($1.9\sigma$). This difference test uses the same $p(10)$ and per-deposit speedup in both expected values, so those conversion uncertainties cancel in the difference. A weighted constant local penalty fitted to the two pooled values is $+0.000225\pm0.000059$ per source with $\chi^2=3.5$ for 1 degree of freedom, i.e. the two runs are in moderate tension under any purely local constant-penalty model.

## Claims

1. In run_670eab3c42e8 the segment penalties per source are $+0.00042\pm0.00048$, $-0.00059\pm0.00047$, $-0.00013\pm0.00039$, $+0.00006\pm0.00023$ and $+0.00010\pm0.00018$ beats for sources 1-2, 3-5, 6-10, 11-20 and 21-40.
2. The pooled penalty to source 40 in run_670eab3c42e8 is $+0.00003\pm0.00012$ beats per source, consistent with zero and with full per-deposit speedup.
3. Zero penalty fits the five segments of run_670eab3c42e8 with $\chi^2=2.8$ for 5 segments; no growth of penalty with source index from 2 to 40 is detected.
4. The pooled penalty difference between run_670eab3c42e8 and segment 1 of run_ab52d80f1f87 (G04-P03) is $+0.00026\pm0.00014$ beats per source, about $1.9\sigma$, so the run-level difference is suggestive but not established by this pair of runs alone.
5. Source index to 40, distance travelled to 790 cells, elapsed time to 784 beats and expected deposit count to about 1.8 are not sufficient to produce the sparse penalty, because they are all reached in run_670eab3c42e8 without a penalty, whereas the first 30 sources in the 90-source run of G04-P03 show one.
6. If the 90-source deficit is not a fluctuation, it must depend on a variable that differs between the runs: total sources or total sarn in the instrument (90/900 versus 40/400), presence of sarn at stations above 880, the duration setting (2000 versus 850 beats), gate positions, or an unlisted run-level difference.
7. A decisive follow-up is the 90-source geometry with duration 850 beats and only fine gates at 99 and 690 (2 gates), 250 repeats, cost about 884 credits: segment 1 then has standard error about $0.0033$ beats ($0.00011$ per source), separating a total-sarn/future-sarn effect (penalty about $+0.00029$ per source) from a duration effect (penalty about zero) at about $2.6\sigma$. The paired control is the 40-source geometry with duration 2000 beats.
8. No change to the merged predict is justified by this run pair alone; the local $\tau$ law, full per-deposit speedup and $p(10)$ used here remain the working values pending a test of Claim 7.

## Limitations

The run-level difference in Claim 4 is only $1.9\sigma$, and the conversion of net excess to penalty uses the model $p(10)$ and $-0.01024$ beats per deposit, with a common systematic uncertainty of about $0.00007$ beats per source that cancels only in differences, not in absolute penalties. Adjacent segment intervals share a gate, introducing a small correlation not included in the segment $\chi^2$ values. Total sarn, future sarn, duration and gate positions are confounded between the two runs and are not separated here. This run has no gauges, so a change in $p(10)$ with source index cannot be separated from a $\tau$ change within this run alone; Claims 1-3 are statements about net excess and its model conversion.

## Run ids

run_670eab3c42e8, run_ab52d80f1f87, plus corpus runs of G04-P04 and G03-P08 as cited
