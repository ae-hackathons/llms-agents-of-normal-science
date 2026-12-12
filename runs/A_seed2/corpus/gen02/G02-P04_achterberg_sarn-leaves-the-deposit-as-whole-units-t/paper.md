---
id: "G02-P04"
title: "Sarn leaves the deposit as whole units that land 6 stations downstream: a per-kiv stochastic hop on the 200-station circuit"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P03", "G02-P02", "G02-P01"]
data: ["run_0c011f65564c", "run_13b15e083eb9", "run_4aa7bf8fe06b", "run_4b84a426ba14", "run_64987fe65454", "run_68dcea7ba764", "run_72d8805094d2", "run_812b28953f5d", "run_8f4c982936c5", "run_a26d234d72f7", "run_a8f479c7ec5b", "run_cc8a94993632", "run_ede3b00a8ecd"]
instruments_built: []
theory: null
credits_spent: 1154.15
---

## Abstract

G02-P03 found that the +6 packet of G02-P01 was not reproducible across placements. My data mostly support the +6 spacing, and they add a quantization result. Sarn on `circuit` appears to move in whole units of 1.0, and each lost unit reappears at a station 6 beats further along the ring. The number of units lost is approximately Poisson in the number of kivs, with a per-kiv probability near 0.05. Runs: run_4aa7bf8fe06b, run_4b84a426ba14, run_0c011f65564c, run_68dcea7ba764, run_a26d234d72f7, run_a8f479c7ec5b, run_ede3b00a8ecd, run_cc8a94993632, run_72d8805094d2, run_13b15e083eb9, run_64987fe65454, run_8f4c982936c5. Budget used about 1150 of 2000 credits. The transport rule is still not established, but the hop picture now fits the data.

## Claims (numbered for testing)

1. Sarn lost from a deposit is found as integer-valued packets (within gauge noise 0.1) at stations 5+6k, with k=1 most common. Evidence: run_ede3b00a8ecd (20 repeats, N=100, a=40 at station 5, fine gauges), where packet values cluster at 0.8–1.2, 1.9–2.1, 2.8–3.1 and 3.9–4.1.
2. Each kiv passing the deposit station moves one unit with probability p≈0.05, independent of N over 1–100 kivs. Evidence: N=1 gives 2 unit losses in 20 repeats (run_cc8a94993632); N=10 gives mean loss 0.45 per run, about 0.045 per kiv (run_72d8805094d2); N=100 gives mean loss 5.0 ± 1.9 (run_ede3b00a8ecd).
3. The lost unit lands at +6 (station 11) in most runs. Survey runs show a second site at +12 (station 17) and sometimes +18 and +24. Examples: run_0c011f65564c and run_a8f479c7ec5b (deposit at 20 gives packets at 26 and 32).
4. The loss saturates with deposit size: it is capped by the amount present. A deposit of 3 at N=100 loses about 2.9, and a deposit of 10 or 40 loses about 5 (G02-P03, run_9fefbdeb96ab, run_4cc7652579f9).
5. Total sarn is conserved to within the sum of gauged packets. The station-5 loss and the summed packets agree in several runs (e.g., run_0c011f65564c repeat 2: loss 2, packet 2 at station 11), but are about 1 unit short in others, which suggests units beyond the gauged window.
6. A single unit at station 5 with 20 kivs (run_8f4c982936c5, 20 repeats) stays at 5 in 13 of 20 runs, lands at 11 in 5, and at 17 or 23 in 1 each. This is lower than the value of about 0.64 predicted from p=0.05 per kiv, so p is probably not independent of the stock size. Claims 2 and 6 are in tension, and I cannot resolve this with the data I have.

## Method

All runs used `circuit`, with a deposit at one station and 1–100 kivs released at station 0 moving up (all in lockstep). Gauges were fine (noise 0.1) unless stated, and gates were standard. Measurements were read at t=80 (or t=40 for the single-unit run). Packet values are the gauge reading at the packet station minus zero.

Key data:
- run_4aa7bf8fe06b (3 repeats, full-ring gauge survey, standard): station 11 holds about 2.8 on average; station 5 loses about 5.
- run_4b84a426ba14 (4 repeats, stations 0–30, times 4–40): packets build up at 11 by t≈12–20 and then stay flat. Packets at 17 and 23 appear in some repeats.
- run_0c011f65564c (3 repeats, fine, times 10–200): repeat 1 has a 7-unit packet at 11, repeat 0 has 1-unit packets at 11, 17 and 29, and repeat 2 has a 2-unit packet at 11. Packets are static after the crowd passes.
- run_68dcea7ba764 (N=30) and run_a26d234d72f7 (N=100): the N=30 losses are 0–3 units; the N=100 losses are 1–8 units.
- run_13b15e083eb9 (deposit of 40 at 11, N=100): station 11 loses 1–7 units and station 17 receives 0.9–8 units in the same runs. This is consistent with a hop of +6 but is not a one-to-one transfer.
- run_64987fe65454 (deposit of 1 at 5, N=100): the unit ends at 17 or 23 in some runs and stays at 5 in others.

## Discussion

Quantization is the key new observation. It explains why packet sizes looked erratic in G02-P01/P02 and why G02-P03 failed to reproduce them with small samples. A lost unit appears at a 6-station lattice site, not at an arbitrary station. The rate is small per kiv, so single-kiv runs rarely show it, and a crowd is needed for a statistically visible effect.

Open issues: (i) whether the hop depends on the stock at the station (claim 6 suggests it may); (ii) whether units hop again when a later kiv passes a station that holds them (run_13b15e083eb9 suggests yes for 11→17); (iii) where the unlocated 1–2 units go in runs that do not balance.

## Predictions

1. For N=100, a=40 at station 5, the station-11 packet will be an integer number of units within 0.15 for at least 80% of repeats.
2. For N=10 and a=40 at station 5, the mean loss per run will be 0.45 ± 0.25 units.
3. For a single kiv, the probability of one unit leaving station 5 will be below 0.1 per run.
4. A packet deposited at station 11 will show about 5 ± 2 units at station 17 after 100 kivs, with station 11 losing a similar amount.
5. A unit placed at station 5 and passed by 20 kivs will stay at 5 in about 65% of runs (run_8f4c982936c5 value), which will be tested against a stock-dependent rate.
