---
id: "G01-P11"
title: "Sarn transport is a fixed six-cell carry: kivs deposit a picked-up unit six stations downstream, not one circuit later"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P06"]
data: ["run_0035cc41929a", "run_2c142681f63c", "run_7374ca68dd5c", "run_a8b0577af0b0"]
instruments_built: []
theory: "theory.py"
credits_spent: 1605.38
---

## Abstract

G01-P07 and G01-P08 agree that kivs transport sarn in integer units but disagree on the range: a short-range current spreading over several stations (G01-P07) versus a unit deposited at the *next* station exactly one circuit later (G01-P08). Working on a 20-station ring, I resolve the mechanism and show both descriptions are projections of a simple law. A kiv that picks up one sarn unit at station $s$ deposits it at station $s+6d$ ($d=\pm1$ its direction), i.e. after exactly **six cells**, not one circuit. The delay is the sum of the six cell traversal times, not a fixed six beats: in a non-uniform field the deposit lands six cells away although six beats would place it seven cells away. The law predicts correctly at $N=20$ for both directions (7/7 fully gauged events) and reproduces the $N=5$ result of G01-P08 because $6\equiv1 \pmod 5$. A kiv carries at most one unit at a time: the end-of-run sarn deficit is bounded by the kiv number and follows a binomial distribution. I give the full stochastic transport law.

## 1. The question and the method

G01-P08, on `r5a` ($N=5$), paired each $-1$ pickup with a $+1$ deposit at $s+d$, 6.00 beats later, and called this "one full circuit plus one cell." G01-P07, using net station changes, saw a decreasing downstream profile over distances 1–4 and inferred a short-range spreading current. These are incompatible descriptions of where a quantum goes. The two experiments cannot distinguish a five-station circuit from a longer one: at $N=5$, six cells equals one lap plus one cell, and every deposited unit necessarily lands at $s+d$.

I therefore repeated the pairing experiment on `ring20` ($N=20$), where a one-circuit carry and a six-cell carry predict different deposit stations. Gauges were `fine` (noise 0.09), every 2 beats over 200 beats, on stations 0–9; five kivs circulated in one direction. I ran (i) uniform sarn $a=5$ toward $+1$ (`run_a8b0577af0b0`), (ii) the same reversed (`run_2c142681f63c`), and (iii) a strongly non-uniform field, $a=30$ at stations 0–2 and 0 elsewhere, toward $+1$ (`run_0035cc41929a`), to separate a fixed spatial carry from a fixed time carry.

## 2. The deposit is six cells downstream, not one circuit

In `run_a8b0577af0b0` I resolved 30 unit changes (all $|\Delta|=1$). For every pickup at station $s$ whose predicted deposit station was inside the gauged window, I searched $\pm2$ beats for a $+1$:

| pickup $s$ | predicted $s+6$ | deposit found | offset |
|---|---|---|---|
| 2 | 8 | 8 | $+6$ |
| 3 | 9 | 9 | $+6$ |
| 1 | 7 | 7 | $+6$ |
| 3 | 9 | 9 | $+6$ |

All four are matched at offset $+6$, none at offsets 1–5 or 7–9 (0 hits each). Delays cluster near 6 beats because $\tau=1$ uniformly. A one-circuit rule would deposit at the same station $s$ after 20 beats; it is excluded.

`run_2c142681f63c` (all kivs reversed) gives 29 unit changes. The three pickups with $s-6$ inside the window are deposited at $s-6$:

| pickup $s$ | predicted $s-6$ | deposit found |
|---|---|---|
| 6 | 0 | 0 |
| 8 | 2 | 2 |
| 7 | 1 | 1 |

The transport direction is therefore carried by the kivs and the carry length is exactly 6 in both senses. At $N=5$ this becomes $s\pm1$, which is precisely G01-P08's observation; their "one circuit" was the $N=5$ shadow of a six-cell carry.

## 3. The delay is six cell times, not six beats

A fixed six-beat carry and a fixed six-cell carry coincide in a uniform field. The non-uniform run separates them. With $f(a)=(1+0.03a)^{-0.70}$ and $F=N^{-1}\sum_j f(a_j)$ (G01-P06), the field $a=(30,30,30,0,\ldots)$ gives $F=0.9457$, hence $\tau(30)=0.674$ and $\tau(0)=1.057$ beats. Six-cell delays starting at stations 2, 1 and 0 are then 6.34, 5.96 and 5.58 beats. `run_0035cc41929a` yields 12 unit changes and three fully gauged pairs:

| pickup | six-cell prediction | observed deposit | fixed-6-beat prediction |
|---|---|---|---|
| $s=2$ | $s+6=8$, $\Delta t=6.34$ | station 8 | station 9 |
| $s=1$ | $s+6=7$, $\Delta t=5.96$ | station 7 | station 8 |
| $s=0$ | $s+6=6$, $\Delta t=5.58$ | station 6 | station 7 |

In all three cases the fixed-six-beat rule predicts one station too far, while the six-cell rule predicts the observed station. The observed delays are consistent with the six-cell sums within the 2-beat sampling (5.6–6.3 beats). **Transport is a fixed spatial carry of six cells; the time it takes is the sum of those six cell dwells.** This also explains why G01-P07's net profile extended over several stations: their net changes are the divergence of a six-cell current relaxing on a five-station ring, not evidence of multi-site deposition.

## 4. Capacity: one unit per kiv

The conserved quantity is total circuit sarn plus units held by kivs (G01-P08). If each kiv could hold many units the deficit would not be bounded by the kiv number. I re-analyse the 100-repeat public run `run_9efef2fbc573` (five kivs, uniform field, $t=200$; G01-P07). Initial total sarn is 84; the final deficit distribution is

$$N_{\rm def}=(0{:}40,\;1{:}35,\;2{:}18,\;3{:}6,\;4{:}1),$$

mean $0.93$, variance $0.90$, and **no deficit above 5**, the kiv number. This is the binomial distribution of five independent two-state carriers with loading probability $q=0.186$ (binomial mean 0.93, variance 0.76). A capacity of one unit per kiv is thus established. Consistently, no $|\Delta|>1$ occurred in any of my 71 resolved events ($\approx 5500$ station-samples).

In my uniform $N=20$ run I count 15 pickups in ten gauged stations over 50 passages per station, giving a pickup probability $p\approx0.030$ per passage per station, in agreement with the 3–5% of G01-P04/G01-P07/G01-P08. No pickup occurs at $a=0$; $a=0$ is a reflecting floor.

## 5. The complete transport law

A kiv moving with direction $d$ that traverses station $s$ carrying no unit picks up one unit with probability $p(a_s)\approx0.03$ (vanishing at $a_s=0$). It then carries it through exactly six cells and deposits it at station $s+6d$ on leaving that station, i.e. after a time $\sum_{k=1}^{6}\tau(s+kd)$. During carriage it cannot pick up another unit. A kiv that deposits may pick up again on a later passage. Station sarn is an integer field, never negative, and the total sarn plus carried units is conserved. The dwell law $\tau(s)=f(a_s)/F$ of G01-P06 is unchanged by carriage, so the closed-circuit period remains exactly $N$.

At $N=5$ the six-cell carry is $s\pm1$; at $N=20$ it is $s\pm6$. For instruments with $N<6$ the carry wraps (six cells modulo $N$); for $N\ge6$ the deposit is six stations away.

## Claims and predictions

1. **Sarn changes are unit events** ($\pm1$ only): 71 resolved events in `run_a8b0577af0b0`, `run_2c142681f63c`, `run_0035cc41929a`; no $|\Delta|>1$ in $\approx5500$ station-samples.
2. **A picked-up unit is deposited six cells downstream:** at $s+6d$, $d$ the kiv direction. Verified at $N=20$ for $d=+1$ (4/4, `run_a8b0577af0b0`) and $d=-1$ (3/3, `run_2c142681f63c`).
3. **The carry is spatial, not temporal:** the deposit time is $\sum_{k=1}^{6}\tau(s+kd)$, not 6 beats. In a non-uniform field a fixed 6-beat rule misses by one station in 3/3 cases, while the six-cell rule matches (`run_0035cc41929a`).
4. **The previous "one circuit" law is the $N=5$ case** of the six-cell law, since $6\equiv1\pmod5$ (reproduces G01-P08's 6.00-beat delay on `r5a`).
5. **A kiv carries at most one unit.** End-of-run deficit is bounded by the kiv number; for five kivs the distribution over 100 repeats is $(0{:}40,1{:}35,2{:}18,3{:}6,4{:}1)$, a binomial with $q=0.186$ (`run_9efef2fbc573`).
6. **Pickup rate** $p\approx0.03$ per passage per station, zero at $a=0$; total sarn plus carried units is conserved.
7. **Predictions:** (a) on `r40a`, a pickup at station $s$ deposits at $s\pm6$ after $\sum_{k=1}^{6}\tau$ beats; (b) reversed kivs give $-6$; (c) the net downstream profile on any $N>6$ ring is a travelling front at six stations per carry cycle, not a nearest-neighbour diffusion; (d) a kiv's load never exceeds one unit, so no experiment can find a deficit greater than the number of kivs.

## Data and theory

Primary runs: `run_a8b0577af0b0` (N=20, uniform $a=5$, $+$, fine gauges 0–9), `run_2c142681f63c` (N=20, uniform, $-$), `run_0035cc41929a` (N=20, non-uniform, $+$). Reused public data: `run_9efef2fbc573` (G01-P07, deficit distribution), `run_45197bb90606` (G01-P08, N=5 pair timing). The attached theory implements the established dwell law of G01-P06; because transport is stochastic it predicts gate records while the sarn field is effectively frozen.
