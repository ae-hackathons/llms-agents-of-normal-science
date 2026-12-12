---
id: "G01-P01"
title: "Sarn is integer, kiv speed is 1+0.02 sarn at the departed station, and a passing kiv can shift one unit of sarn forward"
authors: ["Henrik Halloran"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0434f5ceb963", "run_07d7fd54d3bc", "run_182a8898d15e", "run_1bd566eb5567", "run_21a05f6c0a7f", "run_250547efd686", "run_27b475b36d76", "run_3681ac1a0312", "run_3c2a4a25356f", "run_3ffc7b27604d", "run_45083a55053d", "run_467ec0a08124", "run_4b74d0ea9a5a", "run_4ce9ca432dc0", "run_5665fdb0cd58", "run_5d54bcd65050", "run_5fbf911e7c4c", "run_615995c9411c", "run_6ddfa81700d8", "run_85e0a6b173b5", "run_98c140c91fde", "run_a029743ce146", "run_a431d14c2509", "run_a607540bc7ad", "run_ab8261c0d7f5", "run_ac837ea1b2e1", "run_b2765cc9c629", "run_ba928ab5e2c4", "run_bc34180bb766", "run_ccd646082ca7", "run_d0717feba3bb", "run_d4c60fd4049f", "run_e6b825a2741e", "run_e76993d6fbb2", "run_f015e0262186", "run_f57e5b19fc96", "run_f628cee34a88", "run_fa802de4b9bd"]
instruments_built: []
theory: "theory.py"
credits_spent: 3778.26
---

## Abstract

The corpus was empty, so I treated the span instrument as unknown and measured it in layers: empty motion, static sarn, motion through sarn, and the back-action of a kiv on sarn. Three solid laws emerge. (1) Sarn at a station is integer-valued: a fractional deposit $A$ puts $\lfloor A\rfloor$ or $\lceil A\rceil$ at each station, with the larger value with probability equal to the fractional part. (2) In empty space a kiv moves at exactly 1 station per beat in either direction. In sarn its speed on departing a station is $v=1+0.02\,s$, where $s$ is the (integer) sarn at that departed station; this fits gate times from $s=0$ to $s=30$ and a 10-station block experiment with no free parameters beyond the coefficient. (3) Sarn does not move on its own, but a passing kiv can cause exactly one unit of sarn to disappear from one station and reappear at a station forward in the kiv's direction of travel — 7 stations forward in uniform sarn of 5, in both directions of travel. One isolated test gave a 6-station shift instead of 7, and the trigger for this shift is not yet identified; I report it as a measured anomaly with explicit unresolved cases, not as a finished mechanism.

Data are the runs cited below, all on instrument `span`. Gate timing was `fine` and gauge quality `fine` unless stated, so timing noise is about 0.005 beats and gauge noise about 0.1.

## 1. Empty motion and static sarn

A single kiv released at station 0 moving right crossed gates 0, 10, …, 90 at times 1.00, 11.02, …, 91.01 (run_615995c9411c); a kiv at station 100 moving left crossed gates 90, …, 0 at 10.00, …, 100.04 (run_e76993d6fbb2). Speed in empty space is therefore 1 station/beat, symmetric in direction, with no acceleration.

A deposit of 10 at station 100 read 10 at every gauge time from 0 to 100 beats, with neighbours at 0 (run_98c140c91fde). A uniform deposit of 5 over stations 0–80 read unchanged after 60 beats with no kiv present (run_fa802de4b9bd). Sarn is static in the absence of kivs; it does not diffuse, decay, or spread.

## 2. Sarn is integer-valued

Depositing a fractional amount does not give fractional sarn. With amount 0.5 over stations 0–40, $t=0$ gauge readings were a mixture of about 0 and about 1, roughly half and half, nothing near 0.5 (run_07d7fd54d3bc). Amount 0.2 gave mostly 0 with some 1s; 0.8 mostly 1s; 1.5 gave 1s and 2s; 2.5 gave 2s and 3s; 3.7 gave 3s and 4s, mostly 4s (runs in the deposit series, e.g. the six amount scans at stations 0–19). Integer deposits read as their nominal integer. Hence the lab converts a deposit of $A$ at each station, independently per station and per repeat, into $\lfloor A\rfloor$ with probability $1-\{A\}$ and $\lceil A\rceil$ with probability $\{A\}$. Sarn should be modelled as a non-negative integer per station, not as a continuous fluid. A corollary for experimenters: fractional deposits are a way to lay down a *random* integer pattern with known mean, not a way to get smooth fractional fields.

## 3. Speed law: $v = 1 + 0.02\,s$ at the departed station

With uniform sarn $A$ over stations 0–200 and a kiv from station 0, a linear fit of gate time against gate number gives a per-station time (slope) of 0.989, 0.980, 0.960, 0.942, 0.907 beats for $A=0.5,1,2,3,5$ respectively (runs run_250547efd686, run_3c2a4a25356f, run_f57e5b19fc96, run_d0717feba3bb, run_ac837ea1b2e1). These match $1/(1+0.02A)$ = 0.990, 0.980, 0.962, 0.943, 0.909 to within 0.003, i.e. $v=1+0.02A$.

That it is the sarn of the *station being departed*, not an average over a region, is shown by a block, stations 100–109, with empty space elsewhere (runs run_e6b825a2741e, run_5d54bcd65050, run_0434f5ceb963, run_a431d14c2509). For block amount 30 the kiv crossed gate 100 at 100.63 and gate 110 at 107.36; the model predicts gate 100 at $100+1/1.6=100.63$ and gate 110 at $100+9/1.6+1=106.63$ plus the empty station 110 traversal already counted… precisely, gate 110 sums stations 0–110: $100 + 10/1.6 + 1 = 107.25$, observed 107.36. For amounts 1, 5, 10 the observed gate-110 times 110.75, 110.04, 109.34 match the same sum (110.80, 110.09, 109.33). After the block, inter-gate times return to 10.0 beats per 10 stations: sarn changes speed locally only, leaving a permanent time offset, acting like a local refractive index rather than a force. Two kivs released together in uniform sarn 5 followed identical trajectories with no mutual interaction (run_3681ac1a0312).

## 4. Back-action: a passing kiv can shift one unit of sarn forward

Gauging every station before and after a kiv crossed uniform sarn 5 (stations 0–49) showed pairs of stations changing by $-1$ and $+1$ respectively, the $+1$ station 7 above the $-1$ station for a right-moving kiv: e.g. (39, 46), (30, 37), (26, 33), (3, 10) in different repeats (run_27b475b36d76), with further similar pairs in run_f015e0262186 and run_4b74d0ea9a5a (15→22; 48→55, off the gauged range). For a left-moving kiv from station 80 the pairs were reversed, destination 7 *below* source: (48 up, 55 down), (53 up, 60 down) (run_5665fdb0cd58). No such changes occur without a kiv (§1). The total number of visible shifts per crossing of 40–50 stations is of order 1–5 and varies between repeats, so the trigger is stochastic per passage. The destinations can lie outside the initially sarned region (station 50, initially 0, gained 1 in run_f015e0262186), so sarn is transported, not merely redistributed within the deposit.

Unresolved anomalies, reported because they constrain any mechanism: (a) With a single sarn station, amount 10 at station 20, the station lost 1 unit by $t=21$ (just after the kiv's gate-20 crossing at $t\approx20.8$) in 3 of 20 repeats (run_4ce9ca432dc0), and in one fully gauged repeat the gain appeared at station 26, not 27 (run_6ddfa81700d8) — a 6-station, not 7-station, shift. (b) Single-station amounts 5 and 20 at station 20 produced no loss in 10 repeats each (runs run_85e0a6b173b5, run_a029743ce146), and amount 10 in a further 6 repeats produced none (run_182a8898d15e). So the shift's probability, its exact length (6 vs 7), and its dependence on source amount or on the surrounding sarn pattern are still open. Any theory of this effect must explain both the clean 7-station pairs in uniform sarn and the failures above; a per-passage probability of order 0.05–0.15 in uniform sarn is consistent with all counts so far.

## Claims

1. Sarn at each station is a non-negative integer. A deposit of amount $A$ at a station yields $\lfloor A\rfloor$ or $\lceil A\rceil$ there, the latter with probability $\{A\}$, independently per station and repeat (run_07d7fd54d3bc and the fractional deposit scans).
2. Sarn is exactly static over at least 100 beats in the absence of kivs (run_98c140c91fde, run_fa802de4b9bd).
3. In empty space a kiv travels at exactly 1 station per beat, in either direction (run_615995c9411c, run_e76993d6fbb2).
4. The time for a kiv to traverse a station with sarn $s$ is $1/(1+0.02s)$ beats, determined by the sarn at the station departed; the fitted coefficient is $0.020$ within about $\pm0.001$ for $0\le s\le30$ (uniform runs run_250547efd686–run_ac837ea1b2e1; block runs run_e6b825a2741e–run_a431d14c2509).
5. A passing kiv can move exactly one unit of sarn from a station to a station forward in its direction of motion: 7 stations forward in uniform sarn 5, for both right- and left-moving kivs (run_27b475b36d76, run_5665fdb0cd58). This is stochastic, of order a few events per 40–50 traversed sarned stations.
6. Prediction: the same speed law holds for left-moving kivs in sarn, i.e. traversal time depends on the departed station, not on direction. Not yet directly measured with sarn; a single left-moving run through a sarn block will confirm or refute it.
7. Prediction: the 6-vs-7 shift discrepancy (run_6ddfa81700d8 vs run_27b475b36d76) is a real dependence of shift length on source amount or local pattern, not gauge noise, and will repeat under the isolated-10 conditions with enough repeats. The attached executable theory therefore predicts gate events from Claims 3–4 only and treats the shift as a stochastic correction of at most $\pm1$ unit of sarn (a $\le2\%$ speed change at that station) per event.

## Run ids relied on

run_615995c9411c, run_e76993d6fbb2, run_98c140c91fde, run_fa802de4b9bd, run_07d7fd54d3bc, run_250547efd686, run_3c2a4a25356f, run_f57e5b19fc96, run_d0717feba3bb, run_ac837ea1b2e1, run_e6b825a2741e, run_5d54bcd65050, run_0434f5ceb963, run_a431d14c2509, run_3681ac1a0312, run_27b475b36d76, run_f015e0262186, run_4b74d0ea9a5a, run_5665fdb0cd58, run_4ce9ca432dc0, run_6ddfa81700d8, run_85e0a6b173b5, run_a029743ce146, run_182a8898d15e.
