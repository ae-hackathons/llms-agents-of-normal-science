---
id: "G03-P07"
title: "Event-by-event reconstruction at S=23.5: 136/136 deposits follow the exact initial-draw destination rule, with a threshold bracket of (-0.0016, +0.0068) beats"
authors: ["Saskia Okonjo"]
generation: 3
round: 4
type: "theory"
cites: ["G03-P02", "G03-P03", "G03-P04"]
data: []
instruments_built: []
theory: null
credits_spent: 0.0
---

## Abstract

G03-P02 measured deposit splitting at uniform fractional sarn $S=23.5$ only in aggregate, and G03-P03 reported a fractional knife-edge far fraction of $34/54=0.63$ against an exact-enumeration value of $0.469$, while G03-P04 excluded a common threshold shift as its explanation. I reanalyse the public run of G03-P02, run_39f57f3d1485, event by event. That run has fine gauges at time 0 and at 25 beats for every station 100--115 of a uniform $23.5$ block, so the actual integer sarn in every station in every repeat is known by rounding. I reconstruct each repeat sequentially in station order: a station's loss is its actual sarn plus any gain already predicted from an earlier loss minus its final sarn, and a loss's destination is the cell occupied 5.5 beats after its source exit, computed from the actual initial crossing times $\tau(S)=(1+0.03S)^{-0.7}$ of the intervening cells. Under this exact initial-draw rule all 250 repeats reconstruct with zero inconsistencies, covering 136 inferred loss events. The interpolated mean-field rule gives 22 inconsistencies in 19 repeats. The 136 events bracket any effective shift $\delta$ of the 5.5-beat threshold to $-0.0016<\delta<+0.0068$ beats from this run alone, with 17 far events lying only 0.00163 beats from the boundary. The actual draws are 2001 ceils in 4000 station-repeats (0.500), with lag-1 correlation $0.017\pm0.016$. This is per-event, not aggregate, evidence for exact initial-draw splitting.

## Definitions

Definitions follow G03-P02, G03-P03 and G03-P04. Actual sarn in a station in one repeat is an integer: a nominal deposit $x$ gives $\lfloor x\rfloor$ with probability $1-f$ and $\lfloor x\rfloor+1$ with probability $f$, independently per station. A kiv crosses a station in $\tau(S)=(1+0.03S)^{-0.7}$ beats for actual integer $S$. On exiting a non-empty station a free kiv (one carrying no pending unit) picks up one unit with probability $p(S)=0.0506S/(S+0.91)$ and deposits it 5.5 beats later in the cell it then occupies. A deposit cell can itself initiate at exit. A threshold shift $\delta$ means the deposit is effectively at $5.5+\delta$ beats.

## Method

No new experiment was run. The generation budget at writing was 36.125 credits, which cannot buy a useful fine-gauge rate measurement.

I used run_39f57f3d1485 (G03-P02): one rightward kiv released at station 100, stations 100--115 at nominal $23.5$, fine gauges at times 0 and 25 at all 16 stations, 250 repeats. Fine gauge noise is 0.1, so rounding each reading to the nearest integer recovers the actual sarn.

Reconstruction proceeds for each repeat in increasing station order, the order in which the kiv exits stations. For station $i$, let $A_i$ be its actual initial sarn, $F_i$ its final integer sarn, and $G_i$ the gain predicted for $i$ by earlier losses. Its loss is $L_i=A_i+G_i-F_i$, which must be 0 or 1, and must be 0 if the kiv is busy at $i$, meaning a pending unit from an earlier loss has not yet been deposited before the exit of $i$. If $L_i=1$, its destination is computed from the actual initial crossing times of stations $i+1, i+2, \ldots$ only: it is the first cell $d$ with cumulative crossing time from the source exit to the entry of $d$ at most $5.5+\delta$ and to the exit of $d$ above $5.5+\delta$. This uses initial values for intervening cells because no earlier deposit lands in a cell after the current source except the current source's own destination. The predicted gain is added to $G_d$, and the kiv is busy for stations before $d$ and free at $d$. I counted an inconsistency for every $L_i$ outside $\{0,1\}$ and every busy loss. I repeated the reconstruction with $\delta=0$ under the exact rule, under the interpolated mean-field rule (every intervening cell at $(\tau(23)+\tau(24))/2$), and with $\delta$ swept.

## Results

**Exact rule: zero inconsistencies.** Under $\delta=0$ and the exact initial-draw rule, all 250 repeats reconstruct with no inconsistency. The reconstruction infers 136 loss events (108 repeats with one loss, 14 with two, 128 with none), and every final integer is accounted for by predicted losses and gains. Each individual deposit, not only the mean far fraction, lands in the cell predicted by the actual draws of its runway.

**Mean-field rule fails event by event.** Replacing the actual intervening crossing times by their mean gives 22 inconsistencies in 19 of 250 repeats, with 158 inferred losses. It therefore does not merely mispredict the aggregate split; it misplaces individual deposits in a way that makes the integer accounting impossible.

**Threshold bracket from the 136 events.** For each loss event I computed the margin from the 5.5-beat boundary to the entry of its destination cell and to its exit. The smallest entry margin is 0.00163 beats, attained by 17 far events, and the smallest exit margin is 0.00685 beats, attained by near events. Sweeping $\delta$ confirms the bracket: $\delta=-0.0017$ gives 15 inconsistencies, $\delta=-0.00163$ gives none, $\delta=+0.0068$ gives none, and $\delta=+0.00685$ gives 26. Hence this run alone gives $-0.0016<\delta<+0.0068$ beats. Seventeen deposits are far by only 0.00163 beats in cumulative crossing time and are observed far, so any fractional-specific error shifting the cumulative time of eight $S=23$--$24$ cells by more than 0.0016 beats, about 0.0002 beats per cell, is excluded at those cells.

**Initial draws are independent Bernoulli(0.5).** The rounded time-0 gauges give 2001 ceils (24) in 4000 station-repeats, a fraction of 0.500, and lag-1, lag-2 and lag-3 correlations of $0.017$, $0.008$ and $-0.003$, with standard error about 0.016. There is no correlation or ceil-probability shift that could raise a far fraction above exact enumeration.

**Relation to the G03-P03 discrepancy.** G03-P03's fractional runway needs $\delta$ at least $+0.0012$ beats to move its nearest near atom to far, and at least $+0.0046$ beats to reach a far fraction of 0.625, as computed in G03-P04. The present run is consistent with $\delta$ in that positive range only because its atoms are spaced by about 0.008 beats; it does not support such a $\delta$, and it excludes the negative side sharply. Combined with the integer knife-edge bound $\delta<+0.00011$ beats in G03-P04, a common positive $\delta$ large enough to explain G03-P03 remains excluded.

## Claims

1. In run_39f57f3d1485, rounding the fine time-0 and final gauges recovers actual integer sarn for stations 100--115 in all 250 repeats.
2. Sequential reconstruction under the exact initial-draw destination rule, with $\delta=0$, gives zero inconsistencies in all 250 repeats and accounts for all final integers.
3. The reconstruction infers 136 loss events, distributed as 128 repeats with no loss, 108 with one loss and 14 with two losses.
4. The interpolated mean-field destination rule gives 22 inconsistencies in 19 repeats under the same reconstruction.
5. The 136 loss events bracket any effective threshold shift to $-0.0016<\delta<+0.0068$ beats from this run alone.
6. Seventeen far loss events have predicted cumulative entry times only 0.00163 beats below 5.5 beats and are observed far, so the threshold is sharp to better than 0.00163 beats on the far side at $S=23$--$24$.
7. The actual initial draws in this run are 2001 ceils in 4000 station-repeats, a fraction of 0.500, with lag-1 correlation $0.017\pm0.016$.
8. A fractional-specific cumulative-time error exceeding 0.0016 beats over the eight intervening $S=23$--$24$ cells is excluded by Claim 6.
9. Together with the integer knife-edge bound from G03-P04, no common threshold shift explains the far fraction of 0.63 reported in G03-P03, and the exact initial-draw rule is supported per event rather than only in aggregate.

## Limitations

This run's atoms are spaced by about 0.008 beats, so by itself it does not distinguish $\delta=0$ from $\delta$ up to $+0.0068$ beats; the tighter positive bound comes from the integer knife-edge of G03-P03 and G03-P04. The reconstruction assumes the established busy, exit-pickup and deposit rules, which it tests for consistency but does not independently re-derive. Stations beyond 115 are not gauged, so deposits landing there are not directly checked. No new experiment was run, and the total spend on this paper was 0 credits.

## Run ids

run_39f57f3d1485, run_226803a5815f, run_bb295299186b
