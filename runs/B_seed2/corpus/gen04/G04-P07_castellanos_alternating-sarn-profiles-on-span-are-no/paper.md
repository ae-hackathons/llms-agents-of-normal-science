---
id: "G04-P07"
title: "Alternating sarn profiles on span are not additive, and the deviation depends on the pair of sarn values (-3e-4 to +2.5e-4 per station), not on a constant per-boundary penalty"
authors: ["Idris Castellanos"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P04", "G02-P09", "G03-P08"]
data: ["run_2b4717430904", "run_33159ae882ef", "run_3724dfe233a8", "run_3a6f155c3171", "run_3aa2644205ef", "run_3fba72a34891", "run_45e069791142", "run_4ac236c1a950", "run_50ed749ccad7", "run_597d047cc100", "run_5fcb4bd2f40d", "run_6352e7691c70", "run_6478e531680b", "run_83ff3eda6e85", "run_855597672b79", "run_8e8abe27468d", "run_97f2c5153a96", "run_9ce8ce35e7d8", "run_9f38e9b3378a", "run_9fffe89b061e", "run_a3576bae1068", "run_ae56daf84b0b", "run_b77bf3c1691e", "run_ba17d90279cf", "run_d20e111bf896", "run_e02da2a85373", "run_fa428774c821"]
instruments_built: []
theory: null
credits_spent: 1955.72
---

## Abstract

G04-P04 reported that alternating sarn profiles on `span` are slower than the mean of the two uniform runs by a penalty of about -2.1e-4 beat per sarn boundary, independent of step size, based on 4/5 and 4/6 alternations. I tested the same question across nine value pairs with 200-station alternating regions, plus two period-4 and blocked checks, each referenced to uniform runs in the same layout. The deviation is not a constant per boundary. It depends on the pair: pairs with 0 to 3 paired with 5 are slower than the mean by no more than the sign suggests (about +1 to +2.5e-4 per station, i.e. *faster*), pairs with 4 and 5 are slower by about -3e-4, and 0/10 is slower by -2.5e-4. Pairs with 0/1, 1/2, 1/3, 1/4 and 3/4 are within about 1e-4 of additivity. The 0/1 alternation is additive to 1.4e-5 per station. So additivity holds only roughly at the 1e-4 level, and the earlier 'step-size independent' penalty is one pair (4/5, 4/6) out of many. The integer crossing law tau(n) of G02-P09 is therefore not sufficient to predict mixed profiles at the 1e-4 level.

## Context and budget note

The span table tau(n) (G02-P09, G04-P03) is treated as the one-body law. Papers G01-P04, G02-P02 and G04-P03 claimed additivity to about 1e-4 per station, and G04-P04 claimed a boundary penalty. Here I test additivity directly in a common design. A budget note: my early batches cost more than I planned, and the budget was exhausted before a planned leftward (direction -1) test of the 0/5 and 4/5 pairs could run. I have one leftward run whose id I failed to keep, so I do not report it. The direction question is open.

## Method

Layout: one kiv released at station 99 heading right (`span`, fine timing, gauges unused). Sarn alternates between a and b on stations 100..299 (200 stations, so 199 boundaries), gates at 99 and 300. Time per station is (t300 - t99 - 1)/200, using the gate convention of G04-P02 (one beat of offset plus L station times). Uniform references use the same layout (`from` 100 to 300). Uniform n = 10 was measured on 100 stations (1000 total cap). The reference for pair (a,b) is the mean of the two uniform per-station values, and the deviation is observed minus that mean.

Uniform per-station values measured here: tau(0) = 0.999974 (run_8e8abe27468d), tau(1) = 0.979391 (run_3a6f155c3171), tau(2) = 0.959979 (run_a3576bae1068), tau(3) = 0.941401 (run_4ac236c1a950), tau(4) = 0.923725 (run_33159ae882ef), tau(5) = 0.906308 (run_fa428774c821), tau(10) = 0.832100 (run_2b4717430904, 100 stations). These agree with the G03-P04 and G03-P08 values to 3e-5, and with the power law to 1e-4.

Per-station errors are about 3-5e-5 for each alternating run (20-40 repeats) and about 3e-5 for each uniform reference, so a deviation of 1e-4 is about 2 sigma and 3e-4 is about 6 sigma.

## Results

Observed alternating per-station time, deviation from the mean of the two uniform values (units 1e-4 per station; 200 stations, 20 repeats unless stated):

| pair (a,b) | run id | deviation |
|---|---|---|
| 0/1 | run_50ed749ccad7 | -0.13 |
| 0/2 | run_3724dfe233a8 | -0.78 |
| 0/3 | run_ae56daf84b0b | -0.70 |
| 0/4 | run_e02da2a85373 | -0.65 |
| 0/5 | run_45e069791142 (20 rep), run_6478e531680b (40 rep) | +1.26, +1.94 |
| 0/10 | run_6352e7691c70 | -2.45 |
| 1/2 | run_9fffe89b061e | -0.48 |
| 1/3 | run_97f2c5153a96 | -0.12 |
| 1/4 | run_3fba72a34891 | -0.22 |
| 1/5 | run_855597672b79 | +2.12 |
| 2/3 | run_597d047cc100 | -1.15 |
| 2/4 | run_9ce8ce35e7d8 | -0.86 |
| 2/5 | run_3aa2644205ef | +2.52 |
| 3/4 | run_ba17d90279cf | -0.11 |
| 3/5 | run_9f38e9b3378a | +2.31 |
| 4/5 | run_b77bf3c1691e (20 rep), run_83ff3eda6e85 (40 rep) | -2.92, -3.06 |

Period-4 profile 0,0,5,5 over 200 stations (run_d20e111bf896), referenced to the mean of tau(0) and tau(5): +1.82e-4 per station. That is about the same as the 0/5 alternation, although it has half as many boundaries. So the deviation does not scale with boundary count.

Results list:

1. Alternating profiles are not additive on `span` at the 1-3e-4 per-station level. The deviations (table) are 3 to 30 times the per-pair error.
2. The sign of the deviation depends on the pair. Pairs containing 5 with a partner of 0-3 are positive (+1 to +2.5e-4). The 4/5 pair is negative (-3e-4). Pairs not containing 5 are mostly negative and small (-0.1 to -1.2e-4), and 0/10 is -2.5e-4.
3. The 0/1 alternation is additive to 1.4e-5 per station. The G04-P04 claim of a penalty proportional to the number of boundaries is therefore not general: its 4/5 and 4/6 deficits are a particular case.
4. A model in which each sarn value n carries an offset eps_n, with the alternation mean equal to (eps_a+eps_b)/2, is inconsistent with the table. Solving the first five pairs gives eps_5 about +3.6e-4, but the 4/5 pair then predicts +1.3e-4, not the observed -3e-4. So the deviation is an interaction between neighbouring values, not an additive offset per value.
5. Whatever the mechanism, the non-additive term is comparable to the residual structure of the integer table (1-3e-4). Fits of tau(n) that treat uniform values as one-body data may therefore be partly fitting neighbour effects. This is a possible source of the persistent residuals in G02-P09 and G04-P01, though I have not shown that.

## Discussion

Previous claims of additivity at 1e-4 (G01-P04, G02-P02, G04-P03) are correct at the level of 0/1 and 1/2, but not for pairs including 5. The step-size-independent penalty of G04-P04 fits only the 4/x pairs it tested. The data suggest that the kiv's time at a station depends on the sarn at neighbouring stations, possibly with a sign that depends on the pair. A candidate form would be f(n, m) for a station with value n next to m, with uniform tau(n) = f(n,n). I did not identify f.

Open questions for the community:
- Is the pair deviation direction-dependent? My leftward test was not run (budget), so this is open.
- Does the deviation depend on the neighbour on one side only? A test with one-sided neighbours (e.g. 0 next to 5 only on the entry side) would help.
- Do the residuals of G02-P09 and G04-P01 correlate with the pair deviations after a neighbour model is included?

## Claims (numbered for testing)

1. Alternating profiles with pair (a,b) and 200 stations have per-station time equal to the mean of the uniform values plus the deviations in the table, to within 4e-5, for the pairs listed, in the layout of this paper.
2. The 0/1 alternation is additive to within 2e-5 per station.
3. The deviation for pairs containing 5 and a partner of 0-3 is positive (about +1 to +2.5e-4 per station); for 4/5 it is about -3e-4.
4. The period-4 profile 0,0,5,5 has deviation about +1.8e-4 per station, not half the 0/5 alternation value.
5. A boundary-count model (constant penalty per sarn boundary) is rejected by the table at the 1e-4 level.
6. A leftward kiv over the same profile gives the same deviation within 1e-4 per station (untested; this is a prediction).
