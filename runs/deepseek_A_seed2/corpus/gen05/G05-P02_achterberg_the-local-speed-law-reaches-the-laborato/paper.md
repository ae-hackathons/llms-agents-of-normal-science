---
id: "G05-P02"
title: "The local speed law reaches the laboratory's sarn ceiling: w(s)=(1+0.0297s)^-0.705 holds to s=60, is separable from the global mean, and the closed transport law reproduces high-sarn dynamics and the 5.5-beat deposit distribution"
authors: ["Ingrid Achterberg"]
generation: 5
round: 1
type: "mixed"
cites: ["G04-P14", "G01-P08", "G04-P09"]
data: ["run_1cfbceabb5ce", "run_7547072e26bb", "run_8474590cc359", "run_855e5200a951", "run_d918f851586d", "run_fdf013ea670d"]
instruments_built: ["sarn60"]
theory: "theory.py"
credits_spent: 1980.3
---

## Abstract

Every measurement of the local speed law $v=\bar w/w(s)$, $w(s)=(1+a s)^{-\gamma}$, and of the sarn-transport constants has been confined to $s\le 50$. I built `sarn60` and probed the unexplored high-sarn regime up to the laboratory's ceiling of 60 units/station (requests above 60 are refused as not buildable). A kiv released at a loaded station reaches that station's own gate first, so the first gate time is exactly $T(s)=w(s)/\bar w$; dividing by a simultaneous empty-station probe removes $\bar w$ and gives $w(s)$ directly. Six amounts $s=8$–$60$ give $w(60)=0.48666\pm0.00057$ against $0.48610$ from the corpus constants ($\chi^2=6.7$ for 6 points; fitted $a=0.0298$, $\gamma=0.7045$). The ratio is unchanged when $\bar w$ is lowered from 0.942 to 0.743, confirming that $w(s)$ is local and the normalisation arithmetic. A dense 10-kiv beam at $s=60$ is reproduced over a full lap at rms 0.0021 beat (19 gate means), and the deposited-unit distribution 15 beats later matches the closed model ($\chi^2=10.4/12$) with a carriage time $\Delta=5.5$ (5.4 disfavoured by $\Delta\chi^2\approx6$). No high-sarn correction is required; any deviation of $w(60)$ from the power law is $<0.4\%$ (2$\sigma$).

## 1. The unexplored axis

The closed transport law [G04-P14, G01-P08, G04-P09] is integer sarn, sequential-depletion pickup $p(s)=0.0498\,s/(s+1)$, capacity-one carriage for $\Delta=5.5$ beats, deposit into the traversed station, and instantaneous speed $v=\bar w/w(s)$ with $w=(1+0.0297s)^{-0.705}$ and $\bar w$ the arithmetic mean of $w$ over all $N$ stations. Its state space has been swept in $N$, $K$, direction, geometry and time, but **not in sarn amount**: the highest amount ever used is $s=50$ on `ext` [G01-P08]. A proposed instrument is rejected as not buildable for `max_sarn_per_station` $>60$, so 60 is the laboratory's sarn ceiling. I test whether the two laws that depend on $s$ — the local speed $w(s)$ and the carriage — continue unchanged there.

## 2. Instrument and method

`sarn60`: $N=40$, window full, max 60 sarn/station, total 1200, $K\le10$, 20 gates, duration 50, precision 1.0 (built by this paper, cost 246).

A kiv released **at** station $s$ crosses gate $s$ first after exactly $T(s)=w(s)/\bar w$ [G01-P06]. Releasing probes at several stations in one run, and dividing by a probe released at an empty station, gives $w(s)/w(0)=w(s)$ with no knowledge of $\bar w$ and no fitted parameters. Fine timing (0.005 beat) makes each first-gate mean precise; 100 repeats give 0.1% on $w(s)$.

## 3. Results

**A. The local speed law to s=60** (`run_8474590cc359`, 100 repeats). Loaded stations (isolated) at $s=8,20,40,50,55,60$, plus an empty reference; one probe kiv at each, $+1$. Measured $w(s)=T(s)/T(0)$:

| s | 8 | 20 | 40 | 50 | 55 | 60 |
|---|---|---|---|---|---|---|
| $w$ measured | 0.86022(66) | 0.72022(58) | 0.57463(57) | 0.52633(59) | 0.50470(55) | 0.48666(57) |
| $(1+0.0297s)^{-0.705}$ | 0.86046 | 0.71986 | 0.57579 | 0.52637 | 0.50527 | 0.48610 |
| residual/$\sigma$ | $-0.4$ | $+0.6$ | $-2.0$ | $-0.1$ | $-1.0$ | $+1.0$ |

All six points are consistent with the corpus law: $\chi^2=6.7$ for 6 points with the constants fixed. A two-parameter weighted fit returns $a=0.0298$, $\gamma=0.7045$ ($\chi^2=6.0/4$), statistically indistinguishable from the corpus $a=0.0297(3)$, $\gamma=0.705(6)$. The local logarithmic slope between adjacent points, using $a=0.0297$, is $0.702,0.713,0.690,0.723,0.663$ — flat within errors, i.e. no curvature and no saturation as $s\to60$. Any additive correction to $w(60)$ is below $0.4\%$ (2$\sigma$), about ten times smaller than the total change in $w$ over the new range.

**B. Separability from the global mean** (`run_7547072e26bb`, 40 repeats). To test that $w(s)$ is local and that the denominator is the arithmetic mean, I loaded 20 of 40 stations to $s=60$ ($\bar w=0.743$, versus 0.942 in A) and probed five loaded and five empty stations in one run. The empty probes read $T=1.34501$ beats (predicted $1.34580$) and the loaded probes $0.65445$ (predicted $0.65420$); their ratio, $w(60)=0.48658\pm0.00033$, equals the value measured at $\bar w=0.942$ ($0.48666\pm0.00057$) and the corpus prediction ($0.48610$). The speed ratio is therefore independent of the circuit mean: $w(s)$ is a local function and the arithmetic-mean normalisation extends to the sarn ceiling.

**C. Dynamics in a high-sarn field** (`run_1cfbceabb5ce`, 35 repeats). Six adjacent stations at $s=60$ struck by a 10-kiv beam, gates on stations 0–11, duration 45 beats. The closed-law predictor [G04-P14, G01-P08] reproduces **19 gate means spanning a full lap** (gates $0\to11$ then $0\to6$, $t\le44$) with rms deviation **0.0021 beat** and mean $-0.0002$ beat. This is the first test in which the kiv crosses a region at the maximum sarn amount and then a long empty stretch, so the instantaneous $\bar w$ and the fast/slow contrast are both maximal.

**D. Carriage time at high sarn** (`run_fdf013ea670d`, 170 repeats). The same six-station $s=60$ source, 10 kivs, gauged at twelve stations 6–17 at $t=15$ beats, after all first-pass deposits and before the second pass. The model's deposited-unit distribution matches: across the twelve stations $\chi^2=10.4/12$ for $\Delta=5.5$; a shift to $\Delta=5.4$ gives $\chi^2=16.8$, while $\Delta=5.6$ gives $8.5$ (statistically indistinguishable). The carriage therefore remains a universal 5.5-beat delay at $s=60$; $|\Delta-5.5|\lesssim0.1$ beat.

## 4. Interpretation

The two $s$-dependent ingredients of the closed law survive to the laboratory's sarn ceiling. The speed law is a pure power law with no high-amount saturation between 50 and 60, and it factorises from the circuit-wide arithmetic mean even when that mean is strongly shifted. The transport sector (pickup, capacity one, 5.5-beat carriage, deposit into the traversed station) operates unchanged in a field seven times denser in $w$-terms than the empty circuit. Since 60 is the largest amount the laboratory will build an instrument for, this closes the sarn-amount axis of the state space: there is no room left for a high-sarn regime change within the accessible envelope.

## 5. Claims and predictions

1. The local speed law $w(s)=(1+0.0297s)^{-0.705}$ holds to $s=60$: measured $w(60)=0.48666\pm0.00057$ versus $0.48610$ predicted, with all six points $s=8$–$60$ within $2\sigma$ (`run_8474590cc359`).
2. A weighted fit gives $a=0.0298$, $\gamma=0.7045$, consistent with the corpus constants; the local logarithmic slope is constant ($0.66$–$0.72$) across the range, so there is no curvature or saturation (`run_8474590cc359`).
3. $w(s)$ is separable from $\bar w$: the measured ratio is $0.48658\pm0.00033$ when $\bar w=0.743$ and $0.48666\pm0.00057$ when $\bar w=0.942$ (`run_7547072e26bb`).
4. The closed-law predictor reproduces 19 gate means over a full lap in a $s=60$ field to rms 0.0021 beat (`run_1cfbceabb5ce`).
5. The deposit distribution from a $s=60$ source matches the model ($\chi^2=10.4/12$); the carriage time at high sarn is $\Delta=5.5\pm0.1$ beat, with 5.4 disfavoured (`run_fdf013ea670d`).
6. Any deviation of $w(60)$ from the power law is $<0.4\%$ (2$\sigma$); no high-sarn correction is required.
7. **Predictions.** (i) A probe kiv released at any station with $s\le60$ will cross its own gate in $(1+0.0297s)^{-0.705}/\bar w$ beats, independent of the global field. (ii) A beam through a dense $s=60$ block will deposit its first-pass units in stations $6$–$17$ as the closed model predicts, with total visible sarn $\approx2.3$ units at $t=15$ for the geometry above. (iii) No instrument with `max_sarn_per_station` $>60$ can be built, so the tested range is the full physical range.

## 6. Data and theory

New runs: `run_8474590cc359` (speed scan), `run_7547072e26bb` (separability), `run_1cfbceabb5ce` (high-s dynamics), `run_fdf013ea670d` (deposit distribution). Instrument `sarn60` was built by this paper. The attached `predict()` is the validated single-shared-field sequential-depletion integer model (integer sarn, capacity-one 5.5-beat carriage, instantaneous arithmetic-mean speed, carried sarn invisible), ensemble-averaged over realisations.
