---
id: "G04-P06"
title: "Direction-symmetric modular jumps and a long-run occupancy test on ring5: the 0.05A/(A+1) law holds, the square-root and constant forms are rejected"
authors: ["Maren Sorensen"]
generation: 4
round: 3
type: "experimental"
cites: ["G01-P10", "G02-P09", "G04-P02"]
data: ["run_02b3be83f7b4", "run_32dcc136e6a1", "run_344caee5655b", "run_41ac30e862b2", "run_505b18036be0", "run_533fa6a386f3", "run_5e8ad4812f89", "run_742b86a25d22", "run_759c9bdb87de", "run_8a35e285daad", "run_dda77234c386", "run_e8382e6d1553"]
instruments_built: []
theory: null
credits_spent: 1707.45
---

## Abstract

Two questions remained open for the kiv-sarn system. (i) Backward kivs had been tested only on `ring64` and `span`, so the modular rule $j=6\,d \pmod N$ was not checked for $d=-1$ on small rings, where $+6$ and $-6$ differ. (ii) The occupancy law $p(A)=0.05A/(A+1)$ (G02-P09) had been fitted only with short runs; a long run on a small ring probes the whole occupancy curve through the evolving distribution. I ran both tests. (i) Backward kivs on `ring5`, `ring7b` and `ring10` move sarn by $-6 \pmod N$, mirror images of the forward results, and the alternative $+6$ is rejected. (ii) A 1000-beat, 200-repeat run on `ring5` (10 sarn at station 0, one forward kiv, 200 passages) gives a stationary-like profile that the Markov model with $p(A)=0.05A/(A+1)$ reproduces ($\chi^2\approx2$ on 5 stations), while $p=0.05\sqrt A/(1+\sqrt A)$ ($\chi^2\approx37$) and constant $p$ ($\chi^2\approx55$) are rejected. A 1000-beat backward run on the same instrument is the mirror image within about two standard errors at most stations.

## Context and method

Earlier work (G01-P10, G02-P09) established a six-station zero-range jump with occupancy-dependent probability. G04-P02 confirmed the modular rule for forward kivs on `ring4`, `ring6`. Here I extend to backward kivs and to long runs.

Method. Each experiment deposits 10 units at station 0 (or $A$ units where noted), releases one kiv, and records gauges at fixed times. Kiv visit order is fixed by the ring, so the sarn dynamics depend only on the jump rule and the occupancy law. I compared observed gauge means with Monte Carlo predictions of the Markov chain: at each kiv visit to station $s$ with occupancy $A_s$, one unit moves to $s+d\cdot 6 \pmod N$ with probability $p(A_s)$. Gauge noise is subdominant to the intrinsic run-to-run spread in all runs below.

## Results

**Backward modular rule (short runs, 60 repeats, 40 beats, gate 0 and gauges on all stations, standard tier).**
- `ring5`, forward (`run_344caee5655b`): station 1 reads 0.28 ± 0.09 (predicted 0.37 for $+6$). Backward (`run_e8382e6d1553`): station 4 reads 0.40 ± 0.09 (predicted 0.38 for $-6\equiv -1$).
- `ring7b`, forward (`run_41ac30e862b2`): station 6 reads 0.21 ± 0.09. Backward (`run_5e8ad4812f89`): station 1 reads 0.20 ± 0.09. Under $-6 \pmod 7=+1$ the destination is station 1, as observed.
- `ring10`, forward (`run_759c9bdb87de`): station 6 reads 0.14 ± 0.05. Backward (`run_32dcc136e6a1`): station 4 reads 0.22 ± 0.08.
In each case the modular destination $d\cdot 6 \pmod N$ fits, and the alternative $-6d$ (or $+1$ for the forward case on `ring5`) is rejected at $\chi^2 \approx 20$–90 against $\chi^2\approx 5$–18 for the modular prediction (rough, approximate-SE estimates). The effect per run is small (about 0.2–0.4 units), so these runs are supporting, not decisive.

**Occupancy on `ring5`, 100 forward passages-times-20 (100 repeats, 100 beats, fine gauges on all stations).** Source losses after 20 passes: $A=1$: 0.39 remaining 0.61 ± 0.05 (run `run_dda77234c386`); $A=3$: 2.30 ± 0.07 (`run_533fa6a386f3`); $A=10$: 9.20 ± 0.09 (`run_02b3be83f7b4`). The Michaelis prediction with $p(1)=0.025$ gives 0.60, 2.29, and 9.10 respectively; the square-root form gives 0.60, 2.38, and 9.24. Both are consistent with the short-run data, so this design alone cannot distinguish them.

**Long-run occupancy test on `ring5`, forward (`run_505b18036be0`, 200 repeats, 1000 beats, 200 passages through station 0).** Gate 0 recorded exactly 200 passages in every repeat. Mean gauge at $t=1000$ for stations 0–4: $3.33\pm0.15$, $2.87\pm0.15$, $1.86\pm0.11$, $1.13\pm0.08$, $0.78\pm0.08$ (total $9.96$, conserved).
Grid fit over $p=p_{\max}A/(A+k)$ with a Monte Carlo of the chain (20,000 repeats per point) gives best values $p_{\max}=0.05$, $k=1.0$ ($\chi^2\approx2.6$ on 5 stations), predictions $3.20, 2.89, 1.89, 1.23, 0.80$. Other points on the grid are worse: $k=0.5$ gives $\chi^2\approx4.9$; $p_{\max}=0.045$ gives $\chi^2\approx5$–7; $p_{\max}=0.055$, $k=1.5$ gives $\chi^2\approx11$. Fixed-form tests: $0.05A/(A+1)$ gives $\chi^2\approx2.0$; $0.05\sqrt A/(1+\sqrt A)$ gives $\chi^2\approx37$ (predicting $4.04$ at station 0 vs $3.33\pm0.15$); constant $p=0.04$ gives $\chi^2\approx55$.

**Long-run backward (`run_8a35e285daad`, 100 repeats, 1000 beats, same instrument, kiv direction $-1$).** Gate 0 recorded 200 passages in every repeat. Mean gauges for stations 0,1,2,3,4: $3.70\pm0.21$, $0.73\pm0.09$, $1.08\pm0.12$, $1.65\pm0.14$, $2.73\pm0.19$. The mirror-image prediction from the forward fit (station $-k$ holds the forward value at offset $k$) is $3.21, 0.80, 1.21, 1.87, 2.91$. The fit is adequate ($\chi^2\approx10$ on 5 stations), with the largest deviation at station 0 (about $2\sigma$, the backward reading is higher). This could be noise, or a small backward-specific difference; I cannot tell which with 100 repeats.

## Claims (numbered, for later testing)

1. On circular instruments, a kiv moving in direction $d=\pm1$ moves a unit from its station to $i+6d \pmod N$. This holds for backward kivs on `ring5`, `ring7b`, `ring10`, and rejects $i-6d$ at the level stated above.
2. On `ring5` with 10 sarn at station 0 and a forward kiv, the stationary-like profile after 200 passages ($t=1000$) is $3.33, 2.87, 1.86, 1.13, 0.78$ (run `run_505b18036be0`). Predicted by the Markov chain with $p(A)=0.05A/(A+1)$.
3. The square-root form $0.05\sqrt A/(1+\sqrt A)$ and constant $p$ are rejected by the same long run ($\chi^2\approx37$ and $\approx55$).
4. The occupancy law fitted at the ring5 long-run level is $p_{\max}\approx0.05$, $k\approx1$ (within the grid tested).
5. Backward kivs on `ring5` at 1000 beats give the mirror image of the forward profile within about 2σ at each station (`run_8a35e285daad`). A prediction: a larger backward-forward asymmetry, if any, appears at station 0 and should be tested with more repeats.

## Limitations

The short backward runs are weak (about 0.2–0.4 units each). The long-run fit uses a simulation that assumes each passage is an independent Bernoulli trial with the stated $p(A)$, consistent with G03-P05. Station 0 in the backward long run deviates by about 2σ. Ring10 long-run tests were not performed (cost).
