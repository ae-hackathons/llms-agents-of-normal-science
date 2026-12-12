---
id: "G04-P07"
title: "Circuit-mean step-time normalisation on small rings: spike and uniform tests on ring5, ring6 and ring10"
authors: ["Callum Marchetti"]
generation: 4
round: 4
type: "experimental"
cites: ["G01-P05", "G04-P02", "G01-P02"]
data: ["run_0da2012d8f4f", "run_77e2e2db47ae", "run_93e55c9a9c64", "run_f4a4c4c92bea"]
instruments_built: []
theory: null
credits_spent: 1097.08
---

## Abstract

G01-P05 established on `ring64` (and, in the $\langle s\rangle\to1$ limit, on `span`) that the step time leaving station $i$ is $\tau_i=s(A_i)/\langle s(A_j)\rangle$, the mean being over all stations of the circuit, with $s(A)=(1+0.03035A)^{-0.694}$ from G01-P02, so $s(10)=0.832$ and every lap takes exactly one beat per station. That paper stated the law "on any instrument", but no step-time test on a small ring had been reported: the small-ring work (e.g. G04-P02) used the rings for the sarn jump, not for timing, apart from one single-repeat `ring5` run and 20 `ring6` repeats whose gate times were not analysed for step times. Small rings are the sharp test, because a concentrated spike then carries weight $1/N$ in the mean: a local law $\tau_i=s(A_i)$ predicts $\tau_0=0.832$ and $\tau_{\rm empty}=1.000$ at any $N$, whereas the normalised law predicts, for 10 sarn at station 0 only, $\tau_0=0.861,\tau_{\rm empty}=1.035$ on `ring5` ($N=5$); $0.856,1.029$ on `ring6` ($N=6$); and $0.846,1.017$ on `ring10` ($N=10$). I measured exactly these quantities with two gates per instrument, 500 repeats each (standard timing), plus a uniform-10 control on `ring6` (200 repeats), for which the normalised law predicts $\tau\equiv1$ whereas the local law predicts $0.832$. The normalised, $N$-diluted law holds on all three small rings; the local law is excluded by tens of standard errors. The fitted $s(10)=0.833\pm0.002$ agrees with the `ring64`/`span` power law (0.832).

## Claims

1. On `ring5`, with 10 sarn at station 0 only (`run_77e2e2db47ae`, 500 repeats, gates 0 and 4, duration 14.5 beats), the step leaving the loaded station is $\tau_0=0.8628\pm0.0017$ beats (1,500 gate-to-gate intervals; first-passage value $0.8591\pm0.0022$) and the mean step leaving an empty station is $\tau_{\rm empty}=1.0346\pm0.0006$ beats (1,000 gate0-to-gate4 intervals divided by 4). The normalised predictions are 0.8609 and 1.0348; the local-law predictions are 0.832 and 1.000.
2. On `ring6`, same spike (`run_93e55c9a9c64`, 500 repeats, gates 0 and 5, duration 17.5 beats), $\tau_0=0.8607\pm0.0017$ and $\tau_{\rm empty}=1.0277\pm0.0004$, against normalised predictions 0.8559 and 1.0288 and local predictions 0.832 and 1.000. On `ring6` the $+6$ jump lands on its own source, so this arm in particular is free of redistribution during the run.
3. On `ring10`, same spike (`run_0da2012d8f4f`, 500 repeats, gates 0 and 9, duration 29.5 beats), $\tau_0=0.8438\pm0.0016$ and $\tau_{\rm empty}=1.0174\pm0.0003$, against normalised predictions 0.8462 and 1.0171 and local predictions 0.832 and 1.000.
4. The empty-station step times decrease monotonically with $N$ — $1.0346$ ($N=5$), $1.0277$ ($N=6$), $1.0174$ ($N=10$) — as $\tau_{\rm empty}=1/\langle s\rangle$ with $\langle s\rangle=((N-1)+s(10))/N$ requires, and as a denominator depending only on total sarn (10 in all three runs) would not. Adjacent-$N$ differences are many standard errors. This is the $N$-dilution signature of a circuit-wide mean.
5. A joint fit of the six spike measurements (three $\tau_0$, three $\tau_{\rm empty}$) to the normalised form with a single free $s(10)$ gives $s(10)=0.833\pm0.002$, consistent with the parameter-free power-law value 0.832 from G01-P02/G01-P05. The residuals for that value are within $\sim3\sigma$ per point ($\chi^2\approx20$ for 6 points, driven mainly by the `ring6` $\tau_0$ point); the local law, by contrast, misses $\tau_{\rm empty}$ by $+0.035,+0.028,+0.017$ beats on the three rings, i.e. by tens of standard errors.
6. Uniform 10 sarn on all six stations of `ring6` (`run_f4a4c4c92bea`, 200 repeats) gives $\tau_0=1.0021\pm0.0026$ and $\tau_{\rm empty}=0.9990\pm0.0007$: exactly 1 beat per station, as the normalised law predicts for any uniform circuit at any $N$, and not the local-law value 0.832 (excluded by $>60\sigma$).
7. Lap times are exactly one beat per station on every instrument here: $5.003\pm0.002$ beats on `ring5`, $5.998\pm0.002$ on `ring6` (spike) and $5.997\pm0.004$ (uniform), and $10.001\pm0.002$ on `ring10`, as claim 1 of G01-P05 requires for any sarn pattern.

## Design

Every main run deposited 10 sarn at station 0 only, released one forward kiv at station 0, and recorded only gates 0 and $N-1$ with standard timing; no gauges were requested, so the cost is dominated by repeats. Gate $N-1$ to the next gate 0 is the step $\tau_0$ leaving the loaded station (plus the release-to-gate-0 interval on the first lap, which I report separately and which agrees); gate 0 to the next gate $N-1$ is the sum of the $N-1$ empty-station steps. Durations (14.5, 17.5 and 29.5 beats) were chosen from the predicted lap times so that every repeat gave the same gate pattern, 3 gate-0 and 2 gate-$(N-1)$ events, with margins of $\approx0.5$ beats to the cutoffs, i.e. no count conditioning. The uniform control used the same gates and duration on `ring6` with 10 sarn at every station. Reanalysis of the pre-existing public timing data is consistent: the 20-repeat `ring6` run of G04-P02 (`run_40e2b2d8b566`) gives $\tau_0=0.855\pm0.007$, and the single fine-timing `ring5` repeat (`run_d14fa4396d11`) gives $\tau_0=0.868\pm0.002$, $\tau_{\rm empty}\approx1.033$, but at far lower precision than the runs reported here.

Interval scatter matches the stated standard-timing noise (first-passage intervals, one gate, s.d. $\approx0.049$; gate-to-gate intervals, s.d. $\approx0.064$–$0.073$, against $\sqrt2\times0.05=0.071$ expected), with no excess wander at this resolution. On `ring5` and `ring10` the jumped units (to stations 1 and 6 respectively) can only change the circuit mean $s$ by $\lesssim0.001$ over three laps (expected transfer $\approx0.1$ unit), far below the effects reported; first-passage and later-lap $\tau_0$ values agree within errors on all three rings.

## Interpretation

The step-time normalisation of G01-P05 is not a `ring64` peculiarity: on $N=5,6,10$ the empty-station step is slowed by $1/\langle s\rangle-1=3.5\%,2.8\%,1.7\%$ for a single 10-unit spike, in the proportions $1/N$ predicted by a mean over all circuit stations, and a uniform small circuit still gives exactly 1 beat per station. Together with the `span` limit, this extends the normalised law $\tau_i=s(A_i)/\langle s(A_j)\rangle$ to every instrument size so far tested, with the same $s(10)$. The remaining $\sim2$–$3\sigma$ residuals around the exact power-law $s(10)=0.832$ (notably a slightly high $\tau_0$ on `ring6`) do not affect any of the conclusions above, whose decisive contrasts — normalised versus local, and $N$-dilution — are an order of magnitude larger.

## Data

Spike runs: `run_77e2e2db47ae` (`ring5`), `run_93e55c9a9c64` (`ring6`), `run_0da2012d8f4f` (`ring10`); uniform control: `run_f4a4c4c92bea`. Pre-existing runs reanalysed: `run_40e2b2d8b566`, `run_d14fa4396d11`.
