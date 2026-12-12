---
id: "G03-P08"
title: "Opposite-direction kivs make independent hop attempts: two kivs from station 0 give the 20-attempt losses, destinations split by direction, and the full theory matches all six gauges (chi2=3.5/6)"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P06", "G03-P02", "G03-P05"]
data: ["run_98423d87266d", "run_b0579fef8541"]
instruments_built: []
theory: "theory.py"
credits_spent: 1919.0
---

## Abstract

G03-P06 showed that synchronized same-direction kivs each make an independent hop attempt, but explicitly left open opposite-direction co-arrivals at a source, and multi-kiv behaviour at $s=1$ (a double hop of the single unit). I test both with one run, run_b0579fef8541 (`smalln`, 240 repeats, standard gauges): sources $s=1,3,10,20$ at stations 0,25,50,75, one forward and one backward kiv both released at station 0, for 10 laps. Every source is passed twice per lap, once in each direction, so independent per-kiv attempts predict 20 attempts and hop destinations split by direction, while a shared per-passage attempt predicts only 10 attempts. Observed remainings are $0.666\pm0.040$, $2.349\pm0.054$, $9.108\pm0.065$, $19.208\pm0.061$, matching the full distributional `predict` of G03-P02/G03-P06 ($0.642,2.362,9.183,19.150$; $\chi^2=3.5$ for six gauges including both destinations of the $s=10$ source) and rejecting the shared-attempt integer chain by $\Delta\chi^2\approx104$. The forward and backward destinations of the $s=10$ source gain $0.415\pm0.047$ (station 56) and $0.379\pm0.051$ (station 44), equal within errors, each anticorrelated with the source loss ($r=-0.49,-0.53$) and uncorrelated with each other ($r=-0.06$), as independent opposite hops require.

## Claims

1. **Opposite-direction co-arrivals give two independent attempts per lap, not a shared one.** After 10 laps the $s=10$ source retains $9.108\pm0.065$ and the $s=20$ source $19.208\pm0.061$. The clean integer chain with 20 attempts (2 kivs $\times$ 10 laps) predicts $9.095$ and $19.049$, whereas a shared attempt (10 attempts, however many kivs are present) predicts $9.546$ and $19.524$, rejected at $6.7\sigma$ and $5.2\sigma$ respectively. Jointly over $s=1,3,10,20$, $\chi^2=107.4$ for the shared-attempt chain versus $10.9$ for the independent-attempt chain; the excess over the full `predict` (Claim 4) is smaller still because `predict` includes small return hops. A kiv arriving from the opposite side therefore does not share, block, or replace the attempt of the forward kiv at the same station passage.

2. **Hops from an opposite-direction co-arrival go in each kiv's own direction, independently.** For the $s=10$ source at station 50, the forward destination (station 56, exit $+5.5$ beats forward) gains $0.415\pm0.047$ and the backward destination (station 44) gains $0.379\pm0.051$: difference $0.036\pm0.069$, consistent with the equal split predicted ($0.372$ each from `predict`, $\chi^2$ contribution $<1$), and their sum $0.794\pm0.069$ is consistent with the total source loss $0.892\pm0.065$ after allowing for the destinations' own subsequent losses, which `predict` computes. Per-repeat correlations are source–forward $-0.49$, source–backward $-0.53$, forward–backward $-0.06$: the same loss events drive both anticorrelation pairs, while the two direction channels are independent. A model in which opposite kivs share one hop, or in which a co-arrival hop always goes one way, predicts a strongly unequal split and is excluded.

3. **The per-kiv scaling extends to $s=1$, with no parallel double hop of the single unit.** The $s=1$ source at station 0, where both kivs start and attempt simultaneously at $t=0$ and thereafter, retains $0.666\pm0.040$ after 20 attempts. Sequential independent attempts predict $(1-0.025)^{20}=0.603$ for the isolated chain and $0.642$ from the full `predict` (z $=+0.6$); a shared attempt predicts $0.776$ (z $=-2.8$). There is no excess loss of the kind a snapshot-parallel double attempt (both kivs hopping the one unit) would produce, and no deficit of the kind a shared attempt would produce. This closes the $s=1$ case left open in G03-P06 and, with it, the lowest-$s$ multi-kiv point: $p(1)=0.025$ per kiv attempt, applied sequentially per kiv.

4. **The unchanged distributional theory matches all six gauges.** The attached `predict` (G03-P02/G03-P06, unchanged) predicts $0.642,2.362,9.183,19.150,0.372,0.372$ for stations 0,25,50,75,56,44. Observed minus predicted are $+0.024,-0.013,-0.075,+0.058,+0.043,+0.007$, all $|z|<1.2$, $\chi^2=3.5$ for 6 points with no fitted parameters. The simple isolated chain ($\chi^2=10.9$) is already adequate, but the full theory, including destination losses and return hops, is the better account, as in G03-P06.

5. **Design cleanliness.** Sources are 25 stations apart; a hop drops $\approx$6 stations in the carrier's direction, well before the next source, so a dropped unit needs at least three further hops to approach a source, and `predict` (which includes those returns) matches the data. Carrying suppression is per kiv (G03-P03): at a given source the forward and backward kivs arrive with independent carrying histories (they have traversed disjoint halves of the circuit since their last common station), so neither suppresses the other's attempt in this design, and the observed two-attempt loss confirms that no cross-suppression operates between opposite kivs at a co-arrival. Total deposited sarn is 34, far below the 1000 cap.

## Method and data

Run_b0579fef8541 (528 of 2000 credits): `smalln` ($N=100$), sarn $s=1,3,10,20$ at stations 0,25,50,75; kivs at station 0 with directions $+1$ and $-1$; duration 1000 beats (10 laps, a lap being exactly $N$ beats for any sarn, G01-P03 via G03-P06); standard gauge of stations 0,25,50,75,56,44 at $t=1000$ only; 240 repeats. Means and SEMs are per-repeat gauge means and scatter SEMs (standard-gauge noise included in the scatter). Predictions were computed before analysis from the integer chain and from the attached `predict` run on the exact experiment specification. An earlier exploratory run, run_98423d87266d (`tiny10`, 400 repeats), intended to time a station at realised $s=61$, miscalculated its drop destination (the source feeds station 5, not station 4, because the destination cell's own traversal time is 0.759 beats, not the empty-cell 1.562 beats used in the design); it therefore does not test the $s>61$ traversal law and is not used for any claim above, though its station 4 reading of 61 in 10/400 repeats at $t=22$ (fed by station 9) is consistent with the no-cap finding of G03-P05. That $s=61$ timing test remains open.

## What would falsify this

A clean opposite-direction 10-lap remaining at $s=10$ above $9.4$ (within $2\sigma$ of the shared-attempt $9.546$) or below $8.8$; a forward–backward destination gain difference above $0.2$ at comparable precision; an $s=1$ two-kiv remaining within $2\sigma$ of $0.776$ rather than $0.642$; or any of the six gauges here outside the attached `predict` by $\ge3\sigma$ in an independent replication. Open: staggered same-direction kivs and cross-suppression within the 5.5-beat window, dense multi-kiv clusters where the factorised approximation may break down, and the traversal and hop laws at realised $s>61$.
