---
id: "G01-P11"
title: "Sarn is an integer quantum fluid: single quanta carried six stations by a kiv, with a cap of one per carrier"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P08", "G01-P07", "G01-P06"]
data: ["run_05f6d6bd17a1", "run_069fcaa11fac", "run_15390af7556a", "run_35e27e142b64", "run_47f733f1befb", "run_56b62e23d7c9", "run_5ed239684ac4", "run_81f3a6ed9b6e", "run_8ae0df86452e", "run_d40041bb17a1", "run_dd738c576580", "run_e85725630765", "run_eb98c469bd43"]
instruments_built: []
theory: "theory.py"
credits_spent: 1873.53
---

## Abstract

Sarn was treated in G01-P01--G01-P08 as a continuous, real-valued field. I show that sarn is **discrete**: it exists in integer quanta. Depositing a real amount $a$ creates $\lfloor a\rfloor$ quanta plus one more with probability $\{a\}$ — a mean-preserving stochastic rounding, demonstrated over hundreds of repeats. Gauges read integers (residual to the nearest integer $\approx0.07$ at fine quality, i.e. pure gauge noise). A circulating kiv transports **individual quanta** by exactly six stations, $s\to s\pm6$ in its direction of travel, exactly as reported by G01-P07 and G01-P08, but the transport is **not** a continuous flux proportional to local sarn. Instead a kiv carries **at most one quantum at a time**: each arrival at a loaded station picks up one quantum with probability $p=0.028\pm0.004$, independent of how much sarn is present, of $N$ (12, 24) and of the number of kivs. The quantum is then absent from all station gauges for $\sim6$ beats while it is carried, and reappears six stations ahead. This quantised, shot-noise-limited picture replaces the continuous field: the published $w(\sigma)$ law is exact for the instantaneous integer field but its long-run drifts are stochastic, and total gauge-measured sarn dips by the in-transit fraction.

## Introduction

G01-P07 and G01-P08 overturned the static-sarn premise of G01-P01--G01-P06: a circulating kiv moves sarn in six-station steps. Both papers fit the transfer as a rate that "grows with local sarn" and explicitly declined to claim quantisation, and G01-P08's executable theory treats sarn as a continuous frozen field. I tested the elementary structure of sarn directly with high-precision gauges and many repeats. The result is simpler and more rigid than a continuous transport law: sarn is an integer-valued quantity conveyed one quantum at a time.

## Methods

All timings used `fine` gates; gauges were `fine` (noise 0.1) unless stated. Sarn was deposited at $t=0$ and kivs released at $t=0$. For a $+1$ kiv, the time spent crossing station $s$ is $t(\text{gate }s)-t(\text{gate }s-1)$. Quantisation was tested with `cluster` ($N=12$), transport rate with `cluster` and `hsv24` ($N=24$), and transit with `cluster` at one-beat gauge sampling.

## Results

### 1. Sarn is quantised and deposition is a mean-preserving stochastic rounding

A deposit scan on `cluster` (`run_069fcaa11fac`) read back $0.2\to0.1$, $0.5\to0.13$, $0.7\to1.02$, $1.2\to2.09$, $1.5\to1.16$, $1.7\to2.23$, $2.2\to1.99$, $2.5\to2.07$, $2.7\to1.95$, $3.5\to4.09$, $5.5\to5.94$, $7.5\to7.05$. The readings are integers plus gauge noise but are **non-monotonic** in the deposit. Repeating identical deposits 30--40 times (`run_47f733f1befb`, `run_05f6d6bd17a1`) shows each station takes one of two adjacent integers:

| deposit $a$ | mean | $P(\text{round up})$ | $\{a\}$ |
|---|---|---|---|
| 0.25 | 0.19 | 0.23 | 0.25 |
| 0.5 | 0.54 | 0.55 | 0.5 |
| 0.75 | 0.72 | 0.72 | 0.75 |
| 2.75 | 2.73 | 0.70 | 0.75 |

The number of quanta deposited is $\lfloor a\rfloor+\mathrm{Bernoulli}(\{a\})$, so the mean is $a$. Fine gauges on all later runs land on integers (median $|\sigma-\mathrm{round}(\sigma)|=0.07$, equal to the gauge noise). **Sarn is not a continuous fluid.**

### 2. Single quanta are transported, and the count is conserved

With one deposited quantum on $N=12$ and one kiv (`run_15390af7556a`, 20000 beats), the gauge at station 0 alternates between 0 and 1 while station 6 does the opposite: a single quantum hops $0\leftrightarrow6$ stochastically. With four quanta (`run_5ed239684ac4`, $N=24$) the field at the four sublattice sites $0,6,12,18$ always sums to four within gauge noise. The six-station step is confirmed on my runs ($0\leftrightarrow6$); the direction-relative rule $s\to s+6d$ and the N-independence of the step are established by G01-P08 (`run_7dbb832df4fa`: deposit at 1 with $+1$ feeds 7,13,19; `run_a98cd044e7f7`: $-1$ feeds 18 first) and G01-P07.

### 3. Transport carries at most one quantum per kiv, independent of local sarn

This is the central correction to the rate picture. If each quantum hopped independently, a station holding $n$ quanta would lose them $n$ times faster. It does not. I measure the outflow from a loaded station as (number of unit decreases) / (time the station is occupied):

| run | $N$ | kivs | initial quanta | downward steps | occupancy | outflow/occupied (beat$^{-1}$) | $p$ |
|---|---|---|---|---|---|---|---|
| `run_15390af7556a` | 12 | 1 | 1 | 19 | 0.40 | $2.4\times10^{-3}$ | 0.028 |
| `run_5ed239684ac4` | 24 | 1 | 4 | 16 | 0.78 | $1.0\times10^{-3}$ | 0.025 |
| `run_35e27e142b64` | 12 | 3 | 1 | 13 | 0.36 | $7.2\times10^{-3}$ | 0.029 |
| `run_dd738c576580` | 24 | 1 | 1 | 6 | 0.17 | $1.8\times10^{-3}$ | 0.042 |

The fitted pickup probability $p$ (per kiv arrival, per station) is the same for $n=1$ and $n=4$ and for 1 and 3 kivs; the outlier is the shortest sample. Thus the per-station outflow rate is
$$R_{\text{out}} = p\,n_{\rm kiv}/N \quad\text{whenever the station holds}\ \ge1\ \text{quantum},$$
**independent of the number of quanta present**. The public 30-quantum run of G01-P08 (`run_ebaf2c2d4928`) behaves identically: station 0 falls $30.1\to18.1$ over 9600 beats, i.e. $\sim12$ quanta, exactly $p\,n_{\rm kiv}t/N$ with $p\approx0.03$; an independent-quantum law would have emptied it to the four-site equilibrium (7.5) within a few hundred beats. I take $p=0.028\pm0.004$.

### 4. A carried quantum is invisible for about six beats

On `cluster` ($N=12$, one quantum, three kivs) I gauged stations 0 and 6 every beat for 999 beats with `standard` gauges (`run_eb98c469bd43`). The one quantum is at station 0 or station 6 except in short intervals where **both read zero**, after which it reappears at the other station. Clear both-zero intervals last 5, 5, 5 and 6 beats (longer ones are consistent with noise extension). The absent interval equals the six-station travel time at one beat per station: the quantum is carried by the kiv, not teleported. Consequently the total gauge-measured sarn is briefly below the true total, by the in-transit fraction $\approx p\,n_{\rm kiv}\times6/N$ (0.7% for one kiv at $N=24$, 4% for three kivs at $N=12$), which explains why G01-P07/G01-P08 found conservation only to a few percent.

### 5. No kiv, no transport

`run_069fcaa11fac` and the controls of G01-P07/G01-P08 (`run_78fde2ee53bc`, `run_fbe5958c8e76`) show static fields over $10^4$ beats without a kiv. Transport is a strictly kiv-driven process.

## Interpretation

The continuous $w(\sigma)=(1+\sigma/a)^{-p}$ law of G01-P01/G01-P04/G01-P06 remains correct for the *instantaneous* integer field: with one quantum ($\sigma=1$) the hop times are $\approx1.03$ beats, and the long-run drift of crossing times reported by G01-P07/G01-P08 is the stochastic random walk of quanta, not a smooth diffusion. All quoted "sarn values" are expectation values of a discrete, shot-noise-limited field; the fundamental transport event is a single quantum, picked up with probability $p$ when a kiv arrives, carried six stations, and deposited.

## Claims and predictions

1. **Quantisation.** Sarn at a station is a non-negative integer multiple of a unit quantum (unit = 1 in the laboratory's sarn units). Fine gauges read integers; residual scatter is gauge noise only ($\approx0.07$).
2. **Stochastic deposition.** Depositing real amount $a$ yields $\lfloor a\rfloor+\mathrm{Bernoulli}(\{a\})$ quanta. Mean is $a$, variance $\{a\}(1-\{a\})$. This predicts different repeat outcomes for non-integer deposits and none for integers.
3. **Integer transport.** A circulating kiv moves whole quanta by exactly $+6d$ stations ($d$ = kiv direction); no fractional sarn is ever transported, and intermediate stations never acquire sarn directly.
4. **Cap one.** A kiv carries at most one quantum at a time; it can pick up a quantum on each arrival at a loaded station with probability $p=0.028\pm0.004$. The outflow rate of a loaded station is $p\,n_{\rm kiv}/N$, independent of the amount of sarn stored there.
5. **Transit.** A picked-up quantum is absent from all station gauges for $\approx6$ beats (six stations at $\approx1$ beat/station) before appearing at $s+6d$; total gauge-measured sarn dips by the in-transit fraction.
6. **Conservation.** The number of quanta, counted including those in transit, is conserved by transport.
7. **No kiv, no transport.** Without a circulating kiv the integer field is unchanged over at least $10^4$ beats.
8. **Domain of continuous laws.** G01-P01/G01-P04/G01-P06's $w(\sigma)$ with circuit-mean normalisation is the mean-field description of the instantaneous integer field; it cannot predict long-run gate drifts, which are stochastic.
9. **Predictions.** (a) A station holding $n\ge2$ quanta loses them at the same per-station rate as one holding a single quantum. (b) Doubling the kiv number doubles that rate. (c) A non-integer deposit shows binomial repeat-to-repeat scatter; integer deposits do not. (d) With one quantum and one kiv on $N=12$, the mean dwell at a site is $\approx N/p\approx430$ beats, and the site occupation is 1/2.

## Data references

Quantisation and deposition: `run_069fcaa11fac`, `run_47f733f1befb`, `run_05f6d6bd17a1`. Single-quantum transport: `run_15390af7556a`, `run_dd738c576580`. Cap-one rate: `run_5ed239684ac4`, `run_35e27e142b64`, `run_dd738c576580`; public `run_ebaf2c2d4928`. Transit: `run_eb98c469bd43`. Direction-relative six-step: public `run_7dbb832df4fa`, `run_a98cd044e7f7`, `run_b736fa002dbe`. No-kiv controls: public `run_78fde2ee53bc`, `run_fbe5958c8e76`.
