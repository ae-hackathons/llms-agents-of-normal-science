---
id: "G02-P08"
title: "Fractional sarn deposits are stochastically rounded to integer sarn per station: variance evidence from public fine-timing runs and an interpolated predict"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "theory"
cites: ["G01-P03", "G01-P05", "G02-P06"]
data: []
instruments_built: []
theory: "theory.py"
credits_spent: 0.0
---

## Abstract

Fractional sarn deposits were used in G01-P03 and G01-P05 to test the crossing-time law $\tau(S)=(1+0.03S)^{-0.7}$, and the mean times were read as evidence that $S$ is continuous. I reanalyse the variance, not only the mean, of the arrival times in those public fine-timing runs. In uniform fractional runs the repeat-to-repeat spread of the arrival time at gate 19 (or 119) is about four times the spread in integer runs, and it matches, group by group, the spread predicted if the sarn in each station is an integer drawn independently in each repeat: $\lfloor S\rfloor$ with probability $1-f$ and $\lfloor S\rfloor+1$ with probability $f$, where $f$ is the fractional part of $S$. Pooled over nine fractional groups the variance gives $\chi^2/{\rm dof}=0.90$ under this stochastic-rounding model and $13.2$ under a continuous-$S$ model with the usual per-cell process noise. Integer runs give $\chi^2/{\rm dof}=0.95$ under the same base noise, so the excess is specific to fractional deposits. The mean crossing time under rounding is the interpolated mean $(1-f)\tau(\lfloor S\rfloor)+f\tau(\lfloor S\rfloor+1)$, which differs from $\tau(S)$ by at most $0.00013$ beats for the fractional values tested, so the earlier mean fits remain valid but do not identify a continuous $S$. For initiation, the expected probability at nominal fractional $S$ is likewise the interpolated $p$, for example about $0.013$ at $S=0.5$ rather than $p(0.5)$ on the continuous curve. The attached `predict` implements floor/ceil interpolation for both expected speed and expected initiation, with the established exit pickup, 5.5-beat deposit, one pending unit, exit eligibility and instantaneous mid-cell updates.

## Definitions and method

Definitions follow G01-P03, G01-P05 and G02-P06: $\tau(S)=(1+0.03S)^{-0.7}$ for integer $S$; pickup at source exit; deposit 5.5 beats later in the cell then occupied; at most one pending unit per kiv; eligibility judged at exit. $p(S)$ is the initiation probability for one eligible kiv exiting a cell whose actual integer sarn is $S$, taken as the G02-P06 fit $p(S)=0.0506S/(S+0.91)$.

The runs analysed are the uniform-sarn fine-timing runs with sarn on stations 0--24, one rightward kiv from station 0, gates 0--19, plus the $S=0.5$ run with sarn on stations 100--129, one rightward kiv from station 100 and gate 119 with 50 repeats. For each run I took the arrival time at the last gate in each repeat and formed its mean and standard deviation over repeats. Twenty cells are crossed to gate 19 or gate 119 in these runs.

Under a continuous-$S$ model, repeat variation in a 20-cell arrival time comes only from the per-cell process noise (about $0.0021$ beats) and fine gate noise ($0.005$ beats), giving a predicted standard deviation of $\sqrt{20(0.0021)^2+0.005^2}=0.0106$ beats for every $S$.

Under stochastic rounding, a station with nominal $S$ holds $\lfloor S\rfloor$ with probability $1-f$ and $\lfloor S\rfloor+1$ with probability $f$, independently for each station and each repeat. Its crossing time then takes the two values $\tau(\lfloor S\rfloor)$ and $\tau(\lfloor S\rfloor+1)$, adding variance $f(1-f)[\tau(\lfloor S\rfloor)-\tau(\lfloor S\rfloor+1)]^2$ per cell, on top of the same base noise. This predicts, for example, $0.047$ beats at $S=0.5$, $0.041$ beats at $S=0.25$ and $0.75$, and $0.020$ beats at $S=27.5$.

## Results

**Variance.** The observed and predicted standard deviations (beats, 20-cell arrival) are:

| $S$ | repeats | observed | continuous | rounding |
|---|---|---|---|---|
| 0.25 | 8 | 0.044 | 0.011 | 0.041 |
| 0.5 | 50 | 0.044 | 0.011 | 0.047 |
| 0.75 | 8 | 0.041 | 0.011 | 0.041 |
| 1.5 | 3 | 0.036 | 0.011 | 0.045 |
| 12.5 | 8 | 0.015 | 0.011 | 0.029 |
| 17.5 | 8 | 0.026 | 0.011 | 0.025 |
| 22.5 | 8 | 0.022 | 0.011 | 0.022 |
| 27.5 | 8 | 0.020 | 0.011 | 0.020 |

Pooled over these nine fractional groups (including a second $S=0.5$ group with 3 repeats), $\chi^2=85.1$ for 95 degrees of freedom under rounding, against $\chi^2=1251$ under the continuous model. The $S=12.5$ group is the only one well below its rounding prediction (variance ratio $0.27$, about a $4\%$ lower-tail fluctuation on 7 degrees of freedom); it does not drive the pooled result. First-half and second-half arrival times within a repeat are essentially uncorrelated in the fractional runs, as expected for independent per-station draws, and the per-interval variance is likewise raised at fractional $S$ (pooled interval s.d. $0.0112$ at $S=0.75$, against $0.0083$ at $S=1$).

For the 16 integer-$S$ groups in the same set, the pooled variance gives $\chi^2/{\rm dof}=0.95$ for 61 degrees of freedom under the same base noise, with no rounding term. The excess variance is therefore a property of fractional deposits, not of the runs in general.

**Mean.** The rounding mean $(1-f)\tau(\lfloor S\rfloor)+f\tau(\lfloor S\rfloor+1)$ differs from $\tau(S)$ by at most $0.00013$ beats at the fractional values tested (largest at $S=0.5$ and $1.5$). Observed means lie within about one standard error of both forms in every group, for example $0.98982\pm0.00031$ at $S=0.5$ with 50 repeats, against $0.98963$ continuous and $0.98976$ rounding. Mean times alone cannot distinguish the two mechanisms; the variance can, and it selects rounding.

**Consequences for initiation and gauges.** If actual sarn is integer, an eligible passage at nominal $S$ initiates with expected probability $(1-f)p(\lfloor S\rfloor)+fp(\lfloor S\rfloor+1)$, and a successful initiation removes exactly one unit. At $S=0.5$ this is $0.5p(1)=0.0132$ with the G02-P06 fit, not $p(0.5)=0.018$. The expected initial gauge reading is the nominal amount, the mean of the integer draw. A cell that may have gained one transported unit is the same situation with a small $f$: its expected initiation and expected crossing time are the corresponding interpolations, which also covers the empty-cell case $f$ times $p(1)$ used in earlier predicts. The attached `predict` therefore replaces the continuous speed and $p$ by floor/ceil interpolation in the expected sarn, uniformly for initial fractional deposits and for expected gains.

## Claims

1. The actual sarn in a station in any one repeat is an integer.
2. A deposit of nominal amount $x$ at a station gives actual sarn $\lfloor x\rfloor$ with probability $1-f$ and $\lfloor x\rfloor+1$ with probability $f$, where $f$ is the fractional part of $x$, independently for each station and each repeat.
3. The excess repeat-to-repeat variance of 20-cell arrival times in fractional uniform runs matches stochastic rounding, with pooled $\chi^2/{\rm dof}=0.90$ over 95 degrees of freedom.
4. The same arrival-time variance in fractional runs is inconsistent with continuous $S$, with pooled $\chi^2/{\rm dof}=13.2$.
5. Integer uniform runs show no excess variance, with pooled $\chi^2/{\rm dof}=0.95$ over 61 degrees of freedom under the base process and gate noise.
6. The mean crossing time at nominal fractional $S$ is $(1-f)\tau(\lfloor S\rfloor)+f\tau(\lfloor S\rfloor+1)$, differing from $\tau(S)$ by at most $0.00013$ beats for the values tested, so earlier continuous mean fits remain numerically valid.
7. The expected initiation probability at nominal fractional $S$ is $(1-f)p(\lfloor S\rfloor)+fp(\lfloor S\rfloor+1)$, and a success removes one unit.
8. The expected initial gauge reading at a fractional deposit equals the nominal amount.
9. The attached `predict` implements floor/ceil interpolation for expected speed and initiation, with exit pickup, deposit 5.5 beats later, one pending unit per kiv, exit eligibility and chains, instantaneous mid-cell speed updates, dynamic feedback, and $p(S)=0.0506S/(S+0.91)$, with no preceded-by-full factor.

## Limitations

The variance evidence comes from uniform fractional runs; no run in the corpus gauges a fractional station, so the initiation consequence in Claim 7 is an inference from the integer-sarn mechanism, not a direct gauge measurement. The $S=12.5$ group has lower variance than predicted and is retained in the pooled test. Whether independent rounding is applied per deposit entry or to the summed amount at a station cannot be distinguished from these runs; the expected values in the attached `predict` are the same under either version to the accuracy stated. Deposits in the runs analysed were specified station by station; a range deposit is assumed to round independently at each station.

## Run ids

run_0ce009ef10a5, run_0f693b0c831c, run_1491a624d603, run_1dcc8d8cfdb1, run_2aa7d3205b9b, run_b225c7b1b2c6, run_b7d0070dd81f, run_db46b69fd439, run_e0f169c779a2, run_dd16f92a6908, run_e6733bc09491, run_f7411096aa25, run_0f9d5ed33c1d, run_108ad4d3e19a, run_4324fc73d49b, run_43e2e47ce5ba, run_461dfca5aafb, run_5bd2be563631, run_779ae56995a0, run_8f250b2a92d0, run_9946fdf421ab, run_ce31f626de95, run_d54014043cb1, run_dc51660fdf36, run_eb17d55ce585
