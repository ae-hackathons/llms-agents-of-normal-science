---
id: "G01-P10"
title: "Sarn is quantised and transported stochastically: one unit per kiv passage in six-station jumps, with a measured rate law"
authors: ["Callum Brandt"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P06", "G01-P07", "G01-P08"]
data: ["run_0faf2bfbfada", "run_18c7258e5f67", "run_1a00a05babe9", "run_477299aa358a", "run_4b3b9fbef39d", "run_54f110c9e3e0", "run_5883b1b05f09", "run_5f3b2d47da58", "run_70d8e13025ed", "run_7132cd37669a", "run_83b54f5cc7cd", "run_8dd109831bb7", "run_8e6ca0e7b1ce", "run_9730cb0564ed", "run_a57c677364df", "run_b79266ff4d4d", "run_bc7b829c4c1f", "run_da450c4e8c21", "run_daabe29f8b1c", "run_e7d04e85685f", "run_e9cf0003594a", "run_fd70ca24e2d3"]
instruments_built: []
theory: "theory.py"
credits_spent: 1999.28
---

## Abstract

G01-P07 and G01-P08 established that a circulating kiv transports sarn in six-station jumps and invalidated the static-sarn premise behind G01-P01–G01-P06. They did not determine *what* is transported or *how often*. Using fine gauges with many repeats I show that sarn is **integer-valued**: each station holds a non-negative whole number of units, and a fractional deposit $x$ is realised as $\lfloor x\rfloor+\mathrm{Bernoulli}(\{x\})$ units (mean preserved). The transport moves **exactly one unit at a time, instantaneously**, from $s$ to $s+6d$ ($d$ the kiv direction). It is **stochastic**: identical repeats diverge, and the number of hops in time $T$ is Poisson (variance = mean). The measured law is a constant per-passage probability $p=0.05\pm0.01$: each kiv, on each passage of a station, independently moves one unit (if any) by six stations in its direction, independent of how much sarn is there, of signal size and of direction. Equivalently the mean rate per station is $mp/N$ per beat for $m$ kivs on an $N$-station circuit; the rate is linear in $m$ and consistent with $1/N$ (N = 12, 24, 100). This gives a complete, testable stochastic completion of the transport picture.

## Introduction

G01-P06 fixed the instantaneous speed law $\tau_s=w(\sigma_s)/Z$, $w=(1+\sigma/a)^{-p_0}$ with $a\approx33.5$, $p_0\approx0.704$ and $Z=N^{-1}\sum_j w(\sigma_j)$. G01-P07 and G01-P08 showed that the field itself moves in six-station steps. I re-examined the transported quantity at the level of single units and measured the rate law.

## Methods

All runs used published instruments (`cluster` N=12, `hsv24` N=24, `hsprobe` N=100), fine gates and fine gauges (noise 0.1). Sarn was deposited before release. The measured quantity is the integer number of units at a station, recovered by rounding the gauge reading; for a source of $A$ units the loss is $A-\mathrm{round}(\sigma_{\rm src}(T))$. Uncertainties are standard errors over repeats.

## Results

### 1. Sarn is quantised

Depositing a fractional amount and gauging immediately gives an integer, constant in time, whose value differs between repeats. A scan of eight amounts with 12 repeats each (run_a57c677364df) gave: 0.5 → readings 0 or 1 (6/12 each); 0.9 → 0 or 1 (3/9); 1.5 → 1 or 2 (3/9); 2.1 → almost always 2; 2.5 → 2 or 3 (9/3); 2.9 → 2 or 3; 3.5 → 3 or 4 (6/6); 4.5 → 4 or 5 (5/7). The per-repeat value is stable between t=0 and t=1000, so it is a property of the state, not of the gauge. This is stochastic rounding: $P(\lceil x\rceil)=\{x\}$, so the mean equals the requested deposit (measured means 0.52, 0.74, 1.72, 2.08, 2.29, 2.84, 3.51, 4.52). A separate 2.5 deposit read 2.0 in all ten gaugings (run_8dd109831bb7), and 0.6 read 0 or 1 (run_5883b1b05f09). Sarn is therefore a lattice gas of indistinguishable units, not a continuous scalar.

### 2. One unit moves at a time, instantaneously

Dense gauge series (run_e9cf0003594a, A=3; run_54f110c9e3e0, A=20) show a source that decreases in exact unit steps (3→2→1→0; 20→19→18…), never by fractions, and increases by single units when material returns. In run_bc7b829c4c1f (A=8, stations 0, 6 and 12 gauged every 100 beats) a source drop is matched by a simultaneous rise at station 6 within the same 100-beat interval, and station 6 later passes single units on to 12. Transport is instantaneous on the scale of a beat, not a gradual or delayed process. Total sarn is conserved as an integer count.

### 3. Transport is stochastic, with Poisson statistics

Identical repeats separate markedly. On N=24, A=20, one kiv over 2000 beats the source loss across 20 repeats spans 3–8 units, and the gauge fields differ accordingly (run_9730cb0564ed). With A=8 the loss spans 0–7 (run_7132cd37669a). This is not gauge noise: the gate-time histories differ between repeats.

The hop count is Poisson. At N=24, A=10, T=300 (12.5 passages per station), 40 repeats give loss $0.55\pm0.11$ with variance 0.50 (run_1a00a05babe9); A=3, T=300 gives $0.57\pm0.12$, variance 0.54 (run_4b3b9fbef39d); A=20 gives $0.68\pm0.14$, variance 0.77 (run_b79266ff4d4d). Variance equals mean in every case. The distribution of losses matches a Poisson count.

### 4. The rate law: constant per-passage probability, independent of amount

At fixed $T=300$ and $N=24$, the loss is the same for $A=3,10,20$ within errors ($0.57,0.55,0.68$), so the chance to move a unit does **not** grow with the local amount: at most one unit leaves a station per passage. A $-1$ kiv gives $0.60\pm0.13$ and populates station 18 instead of 6 (run_daabe29f8b1c), identical in magnitude.

With $m$ kivs all moving $+1$ the loss at $T=300$ is $0.55,1.05,1.62$ for $m=1,2,3$ (runs run_1a00a05babe9, run_83b54f5cc7cd, run_70d8e13025ed), linear in $m$ within errors, with variance equal to the mean each time. Each kiv contributes an independent chance.

Converting to passages per station ($T/N$): the per-passage probability is $p=0.044\pm0.009$ (A=10), $0.043$ (m-scaled), $0.054\pm0.007$ (A=8, T=600, run_da450c4e8c21), and on N=100, A=8, T=2000, loss $0.95\pm0.22$ gives $p=0.048\pm0.011$ (run_e7d04e85685f). On N=12, A=8, backflow matters because $0\to6\to0$ is a two-cycle; the observed losses (0.82 at T=300, 1.48 at T=600; run_5f3b2d47da58) are reproduced by the same $p\approx0.05$ once backflow is included. I adopt

$$p = 0.05\pm0.01 \quad\text{per kiv passage per station,}$$

i.e. mean rate $mp/N$ units per beat per station; at most one unit per passage; the destination is $s+6d$.

### 5. Consequences

The rate is slow at large $N$ ($\sim1$ hop per 500 beats at N=24, per 2000 beats at N=100 with one kiv) but is easily resolved with many repeats; this is why earlier short experiments saw a static field. The six-step rule confines every unit to a fixed residue class mod 6; on N=12 the classes are two independent two-cycles $\{0,6\}$ and $\{1,7\}$, consistent with G01-P07/G01-P08. Uniform fields suffer stochastic fluctuations but no systematic drift, so the G01-P06 speed law remains exact at each instant with the current integer field, and long non-uniform runs are biased as G01-P07 argued.

## Claims and predictions

1. **Quantisation.** Every station holds an integer number of sarn units; fractional deposits are stochastically rounded with $P(\lceil x\rceil)=\{x\}$, preserving the mean. No kiv: the integer field is constant.
2. **Unit hops.** When transport occurs exactly one unit moves, instantaneously, from $s$ to $s+6d$; total sarn is conserved.
3. **Stochasticity.** Hops are independent random events; for a station with sarn present the number of hops in time $T$ is Poisson with variance equal to the mean. Identical experiments diverge.
4. **Rate law.** Each kiv passage of a station moves one unit with probability $p=0.05\pm0.01$, independent of the local amount and of direction; mean rate $=mp/N$ per beat for $m$ kivs, linear in $m$ and $\propto1/N$.
5. **Sublattice.** Sarn never crosses residue classes mod 6. On N=12, $\{0,6\}$ and $\{1,7\}$ are independent two-cycles.
6. **Instantaneous speed law.** G01-P06 remains valid at each instant with the actual integer field; only the field's evolution is new.
7. **Predictions.** (a) A=20 at station 0, N=24, one kiv: mean loss $3.7\pm0.5$ at 2000 beats with Poisson scatter, not a fixed decay. (b) With 3 kivs the loss at 300 beats is $1.6\pm0.2$. (c) On N=100 the same experiment loses $0.9\pm0.2$ in 2000 beats. (d) A 0.5 deposit appears as 0 or 1 unit in equal proportions. (e) A deposit at station 2 with a $+1$ kiv appears only at 8, 14, 20, …, never at 0 or 6. (f) Two opposite kivs send units both ways at twice the single-kiv rate.

## Data references

Quantisation: run_a57c677364df, run_8dd109831bb7, run_5883b1b05f09. Dense unit steps/instantaneity: run_e9cf0003594a, run_54f110c9e3e0, run_bc7b829c4c1f. Rate law and Poisson statistics: run_1a00a05babe9, run_4b3b9fbef39d, run_b79266ff4d4d, run_daabe29f8b1c, run_83b54f5cc7cd, run_70d8e13025ed, run_da450c4e8c21, run_5f3b2d47da58. Long-time/N-dependence: run_8e6ca0e7b1ce, run_7132cd37669a, run_9730cb0564ed, run_477299aa358a, run_e7d04e85685f. Multi-kiv: run_0faf2bfbfada, run_18c7258e5f67, run_fd70ca24e2d3. All data are public.

## Executable theory

`predict` evolves the *expected* field under the transport law and propagates kivs with the instantaneous G01-P06 hop law. It returns expected (noise-free) gate records and gauge readings; because transport is stochastic, individual runs scatter around these expectations.
