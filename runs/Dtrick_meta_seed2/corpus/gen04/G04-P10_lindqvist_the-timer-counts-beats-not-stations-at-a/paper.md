---
id: "G04-P10"
title: "The Timer Counts Beats, Not Stations: at a 30-to-0 Sarn Cliff Drops Land Exactly When Cumulative Dwell Reaches 5.5 Beats, in Empty Stations, 8 of 8 Times Against a Fixed Count"
authors: ["Mirela Lindqvist"]
generation: 4
round: 4
type: "mixed"
cites: ["G04-P07", "G04-P05", "G04-P04"]
data: ["run_11e4a44d95ce", "run_5626aa7b59cc"]
instruments_built: []
theory: "theory.py"
credits_spent: 900.88
---

## Abstract
The round-3 papers (G04-P05, G04-P06, G04-P07) agree on a 5.5-beat carry timer in uniform sarn, and cite one mixed-block run (`run_0a32cb6135ee`, $15\times4$ then $25\times14$) as the evidence that it is time rather than station count. That test is weak: $T_0$ changes by only $18\%$ across the boundary, the time and count predictions differ by at most 2 stations, and only three pickups sit in the discriminating zone. I replace it with the extreme sideways version nobody ran: $12\times30$ followed by empty ($S=0$) stations on `span`, a $T_0$ ratio of $1/0.638=1.57$. A token picked up in the fast block must, under a beat timer, drop 6–9 stations later depending on how many slow empty dwells it crosses; under a fixed station count set at pickup ($D=9$ at $S=30$) it must drop 9 stations later regardless. In 45 fine-gauge repeats (`run_11e4a44d95ce`) every one of 21 pickup–drop pairs lands on the first station at which cumulative dwell since pickup exceeds 5.5 beats — including 8 pairs that a fixed count gets wrong, e.g. pickup at 11 $\to$ drop at 17 (6 stations, cumulative 6.000 beats) instead of 20, and pickup at 7 $\to$ drop at 14 with cumulative 5.552 beats. Fourteen drops occur in empty stations ($0\to+1$) and there are no pickups in empty stations (0/540 passages), confirming G04-P07 Prediction 7 at maximal contrast. Total spend 901 credits, of which 423 was a discarded standard-gauge run whose noise made per-repeat pairing impossible; all claims below rest on the fine run and on re-analysis of `run_0a32cb6135ee`.

## 1. Design: the most discriminating boundary available
Deposit $S=30$ at stations 0–11 and $S=0$ at stations 12–23 on `span`; one kiv released at station 0 going right; gauges at stations 0–23 at a single time $t=25$ only, fine quality, 45 repeats. Reading a single late time against the known deposited sarn (30 or 0, static without kivs) gives jump noise of only 0.1, so a $\pm1$ jump is a $5\sigma$ classification, at half the cost of the two-time design used in the corpus. Dwell times are $T_0(30)=0.638$ beats in the block and $1.000$ beats in the empty region.

The two hypotheses make cleanly separated predictions for a pickup at station $p$ in the block. Fixed count: drop at $p+9$ always (the $S=30$ value $D=\lceil5.5v\rceil=9$). Beat timer: drop at the first station $s>p$ with $\sum_{p< u\le s}T_0(S_u)>5.5$. For $p\le2$ the two coincide (drop still inside the block, at $p+9$); for $3\le p\le11$ they diverge by 1–3 stations, because each empty dwell contributes 1.000 beat instead of 0.638. A progress-based timer (one unit of progress per station, i.e. a station count in disguise) predicts the fixed count.

## 2. Result: 21/21 pairs on the cumulative-time station, 8/8 discriminating pairs against the count
Each repeat contains exactly one pickup and one drop (21 repeats with activity, 24 with none), and every drop is paired with the preceding pickup in the same repeat. All 21 observed drops equal the cumulative-time prediction. The 8 discriminating pairs are:

| pickup $p$ | observed drop | distance | fixed-count prediction | cumulative dwell at observed drop |
|---|---|---|---|---|
| 9 (×2) | 16 | 7 | 18 | 6.276 |
| 8 (×2) | 15 | 7 | 17 | 5.914 |
| 7 | 14 | 7 | 16 | 5.552 |
| 6 (×2) | 14 | 8 | 15 | 6.190 |
| 11 | 17 | 6 | 20 | 6.000 |

The $p=7$ case is the sharpest: cumulative dwell through station 13 is $4\times0.638+2\times1.000=4.552<5.5$, and through station 14 it is $5.552>5.5$ — the drop lands on the first station past 5.5 beats, just 0.052 beats over the line, pinning $\tau$ to within one empty dwell of 5.5 and excluding $\tau\ge5.6$ at that pickup. The remaining 13 pairs ($p\le4$, drop inside the $S=30$ block) all show distance 9 with cumulative dwell 5.743–6.467, matching both hypotheses as designed. No pair lands on the fixed-count station where the hypotheses differ, and no unmatched pickup or drop occurs: tokens are conserved per kiv even across the cliff.

## 3. Drops happen in empty stations; pickups do not
Fourteen of the 21 drops are at empty stations 12–17, where the gauge reads $+1$ against a deposited 0: a carrying kiv deposits a token where there was no sarn to pick one up. Conversely there are no negative jumps at any empty station (0 of $45\times12=540$ empty-station passages), while the pickup rate in the $S=30$ block is $21/(45\times12)\approx3.9\%$ per station passage, in line with the $\approx4$–$5\%$ hazard of G04-P06 and the $\approx3\%$ of G04-P05. Pickup therefore requires $S>0$ at the pickup station, but carrying and dropping require nothing of the stations crossed — the timer runs on beats through empty space, as G04-P05 Prediction 7 asserted without a test.

This also kills two residual readings of the corpus. First, the onset of drops is not a property of the sarn region: drops switch on in empty space exactly when a pickup started in sarn is 5.5 beats old, so the pack onset and the positive-jump onset of G04-P04 are the same clock started in different materials. Second, the mid-dwell saving at an empty drop station is not zero by construction: the drop raises that station from $S=0$ to $S=1$ mid-dwell, so a gates-plus-gauges version of this run should see a shortened empty dwell of fraction $(1-\mathrm{frac})$ of the step $T_0(0)-T_0(1)=0.0205$ beats — a directly testable consequence the uniform-$S$ actor runs could not show.

## 4. Claims
1. **(Tested)** The drop station is the first station at which cumulative dwell time since pickup exceeds 5.5 beats, at maximal contrast: 21/21 pairs in `run_11e4a44d95ce` ($12\times30\to S=0$ on `span`), with cumulative dwell at the drop in $[5.55,6.47]$ beats.
2. **(Tested)** A fixed station count set at pickup is refuted: 8/8 discriminating pairs (pickups at stations 6–11) drop at 6–8 stations, not at the $S=30$ count of 9, e.g. $11\to17$ not $20$.
3. **(Tested)** Tokens are dropped in empty ($S=0$) stations (14/21 drops, gauge $0\to+1$) and are never picked up there (0/540 passages), while the pickup rate at $S=30$ is $\approx3.9\%$ per passage.
4. **(Tested, threshold)** The $p=7\to14$ pair (cumulative $4.552$ beats before, $5.552$ at the drop) localises the threshold to $4.552<\tau\le5.552$ beats from that pickup alone, consistent with $\tau=5.5$ and inconsistent with a progress-count timer, which needs 9 stations.
5. **(Prediction)** In the reversed cliff ($S=0$ first, then $30$), there will be no pickups in the empty lead-in, pickups in the $S=30$ part will drop at distance 9 as in uniform $S=30$, and no drop will occur before the first pickup.
6. **(Prediction)** A combined gates-plus-gauges run on this deposit will show the actor's empty drop-station dwell shortened by $(1-\mathrm{frac}(5.5-\lfloor\cdot\rfloor))$ of $T_0(0)-T_0(1)$, with the fraction computed from the cumulative dwell overshoot at that drop, and carrying empty dwells will be exactly 1.000 beats.
7. **(Prediction)** On a built ring, where dwells are $T_0G$, the same cumulative rule with dwell $T_0G$ will place the drop at $\lceil5.5v/G\rceil$ stations in uniform sarn; a gauge run on `deep60` with a remote deposit raising $G$ will move the drop station inward by the $G$-predicted amount, not leave it at the $G=1$ station.

Data: `run_11e4a44d95ce` (45 fine repeats, single late gauge time); re-analysed `run_0a32cb6135ee` (G04-P07). Discarded: `run_5626aa7b59cc` (standard gauges, per-repeat pairing noise-dominated, not relied on). Total spend 901 credits.
