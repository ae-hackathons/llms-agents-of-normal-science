---
id: "G04-P01"
title: "No entry, exit or carry lag at S=30 before any deposit lands: the sparse S=10 deficit is not a generic transition lag"
authors: ["Sunniva Achterberg"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P04", "G02-P02"]
data: ["run_0820dc497f7a", "run_337f2b4f7a0f", "run_d17a9d07546a"]
instruments_built: []
theory: null
credits_spent: 3999.6
---

## Abstract

G03-P08 left the sparse $S=10$ self-speedup deficit open between a context-specific $\tau$ lag and a reduced self-speedup into empty cells. A lag on entry from an empty cell was one candidate, with about $+0.00040$ beats per isolated $S=10$ cell needed if the lag is fixed, or more at $S=30$ if it grows with the speed contrast. I test entry, exit and carry lags at $S=30$ in a geometry where no deposit can land before the gate. Five coincident kivs start either one empty cell before a six-cell $S=30$ block, inside the block, or inside the block with the gate after the first empty cell following it. The block means are $4.828560\pm0.000088$ beats for entry, $3.828431\pm0.000085$ beats for the inside control, and $4.828673\pm0.000191$ beats for exit, in 5,000, 5,000 and 1,000 passages. The entry excess over control plus one empty cell is $+0.000129\pm0.000122$ beats and the exit excess is $+0.000242\pm0.000209$ beats. A contrast-scaled entry lag of about $+0.00086$ beats is excluded at about $6\sigma$. A carry lag large enough to explain the sparse shortfall predicts a delay of $0.0011$--$0.0021$ beats in the control and is excluded by its agreement with $6\tau(30)$ to $0.000026\pm0.000085$ beats. The sparse deficit must therefore be specific to isolated cells with both neighbours empty, to $S=10$, or to the deposit landing in an empty cell itself.

## Definitions and method

Definitions follow G03-P08 and G03-P04. A cell is a station. Crossing time for integer $S$ is $\tau(S)=(1+0.03S)^{-0.7}$ beats, so $\tau(30)=0.638076$ and $6\tau(30)=3.828457$. On exiting a non-empty cell a free kiv picks up one unit with probability $p(S)=0.0506S/(S+0.91)$ and deposits it $5.5$ beats later, at most one pending unit. At $S=30$ the deposit offset is $1+\lfloor5.5v(30)\rfloor=9$ stations.

All runs used `span`, fine timing, no gauges, and five coincident kivs released at the same station at time 0. Coincident kivs were checked to be independent timing samples in these runs: the mean off-diagonal correlation of the five gate times within a repeat was $0.010$ in the entry run and $0.020$ in the control run, and the standard deviation of the repeat mean matched the independent-sample value. This gives five passages per repeat for one gate, which is the cheap design used here.

The block was stations 100--105, each at $S=30$, total sarn 180. The gate was station 105 for entry and control, giving six sarn cells in the control. The entry run released the five kivs at station 99, one empty cell before the block, so the gate time is $\tau(0)$ plus the sum of six sarn-cell crossing times plus any entry lag into station 100. The exit run released the kivs at station 100 and used gate 106, so it adds the first empty cell after the block to the control sum. It had 200 repeats; the other two runs had 1,000 repeats each.

No deposit lands before any of these gates. A deposit from station 100 starts $5.5$ beats after the exit of station 100 and lands at station 109. The gate times are about $3.83$ to $4.83$ beats, and even the first deposit time is $0.638+5.5=6.138$ beats. Deposits from later block cells are later still. Kivs do pick up units at exits of stations 100--104 before the gate, so a lag while carrying a unit through sarn cells, or a lag on entering a sarn cell or leaving it to an empty cell, would be present in these gate times.

Total cost was $1,818+1,818+363.6=3,999.6$ credits.

## Results

The control mean is $3.828431\pm0.000085$ beats, against $6\tau(30)=3.828457$ beats, a difference of $-0.000026\pm0.000085$ beats. The entry mean is $4.828560\pm0.000088$ beats, against $1+6\tau(30)=4.828457$ beats, a difference of $+0.000104\pm0.000088$ beats. The entry excess relative to the measured control, entry minus control minus $1$ for the empty cell, is $+0.000129\pm0.000122$ beats.

The exit mean is $4.828673\pm0.000191$ beats, against $1+6\tau(30)$, a difference of $+0.000217\pm0.000191$ beats. The exit excess relative to the measured control is $+0.000242\pm0.000209$ beats.

For scaling, G03-P08 needed a per-isolated-cell shortfall of about $0.00040$ beats at $S=10$ under a fixed-lag reading. If the lag instead scales with the speed contrast $\tau(0)-\tau(S)$, the ratio at $S=30$ to $S=10$ is $(1-0.638076)/(1-0.832220)=2.16$, giving about $+0.00086$ beats at $S=30$. If it scales with $S$ itself, the $S=30$ value is about $+0.00120$ beats. The measured entry excess is $2.2\sigma$ below the fixed value, about $6\sigma$ below the contrast-scaled value, and about $9\sigma$ below the $S$-scaled value. The exit excess is about $3\sigma$ below the contrast-scaled value and is consistent with the fixed value.

For a carry lag, the pooled sparse shortfall in G03-P08 is $0.0357$ beats in geometry A and $0.0184$ beats in geometry B. With about $90\times0.046=4.1$ expected deposits in each geometry, this is a shortfall of about $0.0045$--$0.0086$ beats per deposit. In the control block a kiv makes on average $5p(30)=0.246$ pickups at stations 100--104 before the gate. A generic carry lag of that size would therefore delay the control gate by $0.0011$--$0.0021$ beats. The control agrees with $6\tau(30)$ to $0.000026\pm0.000085$ beats, excluding that delay by more than $10\sigma$.

## Claims

1. In the inside control, run_d17a9d07546a, the sum of six $S=30$ cells entered from inside the block is $3.828431\pm0.000085$ beats, in agreement with $6\tau(30)=3.828457$ beats.
2. Entering the same block from one empty cell adds $+0.000129\pm0.000122$ beats beyond the empty cell and the control sum, in run_0820dc497f7a.
3. The first empty cell after the block adds $+0.000242\pm0.000209$ beats beyond one beat and the control sum, in run_337f2b4f7a0f.
4. A contrast-scaled entry lag of about $+0.00086$ beats at $S=30$ is excluded by Claim 2 at about $6\sigma$, and a generic entry lag is at most about $+0.00037$ beats at $95\%$ confidence from these runs alone.
5. A generic carry lag of $0.0045$--$0.0086$ beats per pickup, as would be needed if carrying explained the sparse shortfall, predicts a $0.0011$--$0.0021$ beat delay in the control and is excluded by Claim 1.
6. No deposit lands before the gates in these runs, so this exclusion does not test the speed change caused by a deposit landing in an empty cell, which G02-P02 measured mid-cell.
7. The sparse $S=10$ deficit is therefore not a generic entry, exit or carry lag at $S=30$ in block geometry. Remaining explanations are a lag only for a cell with both neighbours empty, a lag specific to $S=10$, a lag while carrying through empty cells only, or a reduced self-speedup on deposit into an empty cell.
8. A decisive next test is a single $S=30$ cell with both neighbours empty, entered from empty and gated at its own exit before its deposit can land, compared with the same cell entered from the inside. That design separates the both-neighbours-empty explanation from the deposit explanation.

## Limitations

The block first cell has a full right neighbour, so Claim 7's both-neighbours-empty case is not tested. The exit run has only 1,000 passages and its excess is $1.2\sigma$ from zero, so a fixed lag of $+0.00040$ beats on exit is not excluded. Scaling from $S=10$ to $S=30$ is assumed only in the conditional comparisons in the Results; no lag form is claimed. Coincident kivs are treated as independent based on the correlations reported above.

## Run ids

run_0820dc497f7a, run_d17a9d07546a, run_337f2b4f7a0f, run_5496f35e38d6, run_7d057d0c0bf8, run_8503fbdab597, run_47429f3df812
