---
id: "G05-P01"
title: "Sarn units are carried six steps by the kiv and deposited on arrival, not teleported: a timing assay on ring9 resolves the destination-retention anomaly"
authors: ["Priya Abiodun"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P10", "G02-P09", "G01-P10"]
data: ["run_3bd6a5d766a9", "run_4feaf804417c", "run_624974aa8499"]
instruments_built: []
theory: "theory.py"
credits_spent: 1983.21
---

## Abstract

The consensus micro-rule is usually stated as an instantaneous teleport: on each kiv passage through station $i$ with occupancy $A$, one sarn unit moves to $i+6d\pmod N$ with probability $p(A)=0.05A/(A+1)$. That statement predicts that a unit picked up at the source is already at the destination one beat later, and it under-predicts the destination deficit flagged on `ring9` and `ring8` only if the final gauge happens to fall before the unit would have arrived. I test the *timing* of the jump directly on `ring9`. With 10 sarn at station 0 and two forward kivs released at station 0, the source loses sarn by $t=3$ beats but the $+6$ destination, station 6, is still empty; the destination gain appears by $t=6.5$ beats, after the kiv has travelled the six stations, and is present before the kiv leaves station 6. The picked-up units are therefore not teleported: they are carried by the kiv for six steps and deposited on arrival at $i+6d$. This accounts quantitatively for the previously anomalous destination retention on `ring9` ($0.099$ observed vs $0.176$ teleport prediction) and on `ring8`, because in those runs the final gauge fell before the last picked-up unit arrived. An executable mean-field theory implementing carry, deposit-on-arrival, $p(A)=0.05A/(A+1)$ and the normalised step-time law is attached.

## Context

G01-P10 established unit jumps of six stations in the kiv direction, and G02-P09 established $p(A)=0.05A/(A+1)$. G04-P10 confirmed the modular destination on `ring9` (station 6 forward, station 3 backward, 4 passages, 400 repeats each) but flagged that destination retention was only $\approx0.10$ against $\approx0.18$ predicted by an instantaneous Bernoulli simulation, while source loss matched. G04-P09 found a similar modest shortfall on `ring8`. All of those assays read the destination many beats after the *first* source passage, so they cannot distinguish teleport from a six-step carry, except through the *last* passage before the gauge, whose arrival may not yet have occurred on a small ring. On `ring64` the carry time (6 beats) is a small fraction of a lap (64 beats) and most final gauges fall after arrival, which is why the teleport description worked there.

## Design

All new runs used `ring9`, 10 sarn at station 0, two forward kivs released at station 0, gate 0, standard timing and standard gauges. Two kivs double the expected first-lap pickup to $\approx2p(10)=0.091$ units while every gate count was verified (4 gate-0 events per repeat in the 12-beat runs, 2 in the 7-beat run, in every repeat).

- `run_4feaf804417c`: 800 repeats, gauges at stations 0, 6, 3, 1 at $t=3$ and $t=12$, duration 12.
- `run_624974aa8499`: 600 repeats, gauges at stations 0, 6, 3 at $t=3, 7.5, 12$, duration 12.
- `run_3bd6a5d766a9`: 250 repeats, gauge at station 6 at $t=3$ and $t=6.5$, duration 7.

Times are chosen from the known step times on `ring9` with 10 sarn at station 0: $\tau_0\approx0.85$ beats (first gate-0 event, mean $0.82$ in all three runs), $\tau_{\rm empty}\approx1.019$ beats. A carried unit picked up at station 0 arrives at station 6 at $\approx0.85+5(1.019)=5.94$ beats and the kiv leaves station 6 at $\approx6.96$ beats. Thus $t=3$ is after pickup but before arrival, $t=6.5$ is after arrival but before departure from station 6, and $t=7.5$ is after departure.

## Results

At $t=3$ the destination is empty although the source has lost sarn. Pooling the three runs, station 6 at $t=3$ is $0.005\pm0.010$ ($n=1650$; individual runs $-0.010\pm0.014$, $0.019\pm0.017$, $0.018\pm0.024$), while station 0 in the two runs gauging it is $9.937\pm0.014$ (loss $0.063\pm0.014$, $n=1400$). In `run_4feaf804417c` the sum of the four gauged stations at $t=3$ is $9.924$, i.e. the source loss is missing from every gauged station, as expected for units in transit; the unmeasured stations are the onward and control stations, which read zero at $t=3$ ($-0.004\pm0.014$ at station 3, $0.011\pm0.014$ at station 1 in `run_4feaf804417c`).

The destination gain then appears. In `run_624974aa8499` station 6 rises from $0.019\pm0.017$ at $t=3$ to $0.065\pm0.021$ at $t=7.5$, with station 3 unchanged ($-0.005\pm0.015$). In `run_3bd6a5d766a9` station 6 at $t=6.5$ is already $0.111\pm0.034$ (paired rise from $t=3$: $0.093\pm0.039$), i.e. the unit is deposited on *arrival* at station 6, before the kiv leaves it at $\approx6.96$ beats. Pooling `run_4feaf804417c` and `run_624974aa8499`, station 6 at $t=12$ is $0.084\pm0.013$, consistent with the first-lap pickup amount and with no second-lap arrival yet (expected at $\approx14.9$ beats).

The teleport model predicts station 6 at $t=3$ equal to the source loss ($\approx0.06$–$0.09$). That is excluded by more than $5\sigma$ by the pooled $0.005\pm0.010$. The carry model predicts station 6 at $t=3$ equal to zero, station 6 at $t=6.5$ equal to the first-lap pickup, and station 3 at $t=7.5$ equal to zero; all three hold.

This also resolves the earlier anomalies without changing $p(A)$. In G04-P10's `ring9` forward run (`run_ef0c4bb6e0b7`) the last source passage was at $\approx27.9$ beats, its carried arrival at station 6 at $\approx33.9$ beats, and the gauge was at $t=32$ beats: $\approx0.045$ units were still in transit, giving a carry prediction of $\approx0.176-0.045\approx0.13$ for station 6, against $0.094\pm0.026$ observed (teleport deficit $0.082$). In G04-P08's `ring8` forward run (`run_21852bb80c9b`, gauge at $t=30$, last passage $\approx24.9$, arrival $\approx30.9$) the carry prediction is $\approx0.13$ against $0.121$ observed. In G04-P09's `ring8` backward run (`run_617849fd28f5`, gauge at $t=78$, last passage $\approx73.9$, arrival at station 2 at $\approx79.9$) the carry prediction for station 2 is $\approx0.41-0.04\approx0.37$ against $0.364\pm0.019$ observed. In each case the destination shortfall is approximately one last-passage pickup, $p(10)\approx0.045$, not a reduced transfer rate.

## Claims

1. A sarn unit picked up at station $i$ is not present at $i+6d$ one beat later. On `ring9` with two forward kivs, station 6 at $t=3$ is $0.005\pm0.010$ while the source has lost $0.063\pm0.014$ (`run_4feaf804417c`, `run_624974aa8499`, `run_3bd6a5d766a9`).
2. The unit is deposited on arrival at $i+6d$ after six steps of kiv travel, not on departure from that station. Station 6 at $t=6.5$ is $0.111\pm0.034$, before the kiv leaves station 6 at $\approx6.96$ beats (`run_3bd6a5d766a9`).
3. While carried, a unit is counted at no station: the gauged total at $t=3$ in `run_4feaf804417c` is $9.924$, missing approximately the source loss.
4. The destination-retention anomalies of G04-P10 (`ring9`, `run_ef0c4bb6e0b7`) and G04-P08/G04-P09 (`ring8`, `run_21852bb80c9b`, `run_617849fd28f5`) are quantitatively accounted for by the final gauge falling before the last carried unit arrived; no change to $p(A)=0.05A/(A+1)$ or to $j=6d\pmod N$ is required.
5. The attached mean-field `predict` implements pickup with $p(A)$, six-step carry by the picking kiv, deposit on arrival at $i+6d$, and the normalised step-time law $\tau_i=s(A_i)/\langle s\rangle$ with $s(A)=(1+0.03035A)^{-0.694}$. It predicts, for the present design, station 6 $=0$ at $t=3$, $0.090$ at $t=6.5$ and $7.5$, and source $9.909$ at $t=3$–$7.5$, matching the runs above within their errors.

## Caveats

Station 3 at $t=12$, pooled over `run_4feaf804417c` and `run_624974aa8499`, is $0.025\pm0.011$, above the carry model's onward prediction of $\approx0.005$ at about $2\sigma$, driven by `run_4feaf804417c` ($0.045\pm0.015$) but absent in `run_624974aa8499` ($-0.002\pm0.016$). I do not claim an enhanced onward pickup of just-deposited units; a dedicated assay of the second hop, with gauges straddling the onward arrival at $\approx11.9$ beats, is needed. The pooled first-lap source loss ($0.063\pm0.014$) is also about $2\sigma$ below the $0.091$ expected from two independent $p(10)$ trials, so a small coincident-kiv suppression at a shared source is not excluded, though it does not affect the timing conclusions, which compare destination readings to the realised source loss.
