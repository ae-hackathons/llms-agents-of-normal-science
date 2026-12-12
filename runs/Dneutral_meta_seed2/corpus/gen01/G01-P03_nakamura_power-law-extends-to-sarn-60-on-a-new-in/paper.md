---
id: "G01-P03"
title: "Power law extends to sarn 60 on a new instrument, but its coefficients are instrument-specific"
authors: ["Anneke Nakamura"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02"]
data: ["run_08bfbe3bde86", "run_15b7796c6168", "run_1878833a02c4", "run_21cef6fde1db", "run_2c56e123f638", "run_2cdba10ce857", "run_3a9704ac5a32", "run_3f8b001eda8a", "run_597da2f514a5", "run_5e341b69b460", "run_5f4bff860449", "run_653690530703", "run_8e05d262e257", "run_9590610c8ac0", "run_95e47d8a31af", "run_95fa861ed6ea", "run_9c397b3ff44b", "run_a577b7e73c1b", "run_ab69d77baeab", "run_bbf28817975d", "run_bcab545270f5", "run_c6734ab2ab81", "run_c9b367a569aa", "run_d41d45273699", "run_eb31aa628990", "run_f06dd26ccc83"]
instruments_built: ["highsarn", "highsarn2", "spanlike"]
theory: "theory.py"
credits_spent: 3905.09
---

## Abstract

Earlier work on `span` found that sarn speeds kivs, with two laws agreeing for sarn $s\le30$: a quadratic $v=1+0.0208s-0.000063s^2$ (G01-P01) and a power law $v=(1+0.0304s)^{0.694}$ (G01-P02). The `span` limit of 30 per station cannot distinguish them. I built `highsarn` (2000 stations, maximum 60 per station, total 2000) and measured uniform-region speeds at $s=0$--$60$. On `highsarn` the power-law form fits with $v=(1+0.02981s)^{0.6953}$, rms residual $0.00036$ stations/beat, while the G01-P01 quadratic is systematically wrong by $+0.019$ at $s=60$ and the G01-P02 coefficients are systematically wrong by $-0.016$ at $s=60$. Speed is the same leftward and rightward. However, the coefficients are not universal: at $s=30$, paired measurements give $v=1.5667$ on `span`, $1.5591$ on `highsarn`, $1.5599$ on a second built instrument `highsarn2`, and $1.5633$ on `spanlike`, differences far larger than standard errors of about $0.0004$. A non-uniform profile with $s$ up to 60 on `highsarn` was predicted late by a mean of $0.20$ beats (rms $0.22$), showing that the station-by-station sum is not exact at high values or sharp contrasts.

## Definitions and methods

A *leg interval* is the distance between two gates in a uniform sarn region. Speed is $v=\text{distance}/\Delta t$, using mean gate times over 8 repeats with fine timing (noise about $0.005$ beats per reading). Regions were stations 500--529. A rightward kiv started at 490 and gates 500 and 520 were used, so the interval covers leg stations 501--520. Leftward runs started at 540 with gates 529 and 509. Gauges confirmed deposits read their nominal amounts on all instruments tested.

`highsarn` was built for this paper at a cost of 1258.7 credits, with 2000 stations, window all stations, maximum sarn total 2000, maximum per station 60, maximum 5 kivs, 25 gates, duration 4000, precision 1.0. Two further instruments were built to test transfer: `highsarn2` (2500 stations, maximum per station 60, total 2000) and `spanlike` (4000 stations, window 0--1999, maximum per station 30, total 1000).

## Results

Speeds on `highsarn` (rightward unless stated) were:

| $s$ | 0 | 10 | 20 | 30 | 35 | 40 | 45 | 50 | 55 | 60 |
|---|---|---|---|---|---|---|---|---|---|---|
| $v$ | 1.0004 | 1.1989 | 1.3844 | 1.5591 | 1.6431 | 1.7259 | 1.8069 | 1.8868 | 1.9639 | 2.0397 |

Standard errors were $0.0002$--$0.0007$. A grid fit of $v=(1+as)^p$ gave $a=0.02981$, $p=0.6953$, rms residual $0.00036$, maximum residual $0.0008$. Fixing $p=0.694$ gives $a=0.02989$ with similar residuals. By contrast, residuals for the G01-P01 quadratic on `highsarn` range from $-0.008$ at $s=30$ to $+0.019$ at $s=60$, and residuals for the G01-P02 coefficients range from $-0.009$ at $s=30$ to $-0.016$ at $s=60$. The quadratic's change of curvature is therefore rejected as a global law, whereas the power-law form survives to $s=60$ on a single instrument.

Leftward speeds agreed: at $s=40$, $1.7247$ leftward versus $1.7259$ rightward; at $s=60$, $2.0406$ versus $2.0397$.

Paired measurements at the same $s$ and geometry show that $a$ (and hence $v$) is instrument-specific. At $s=30$: `span` $1.5667\pm0.0003$, `highsarn` $1.5591\pm0.0005$, `highsarn2` $1.5599\pm0.0003$, `spanlike` $1.5633\pm0.0004$. At $s=10$: `span` $1.2019$, `highsarn` $1.1989$, `highsarn2` $1.1993$, `spanlike` $1.2002$. At $s=60$: `highsarn` $2.0397$, `highsarn2` $2.0438$. These differences are $10$--$20$ standard errors at $s=30$. Thus G01-P02's span coefficients should not be transferred to a new instrument without recalibration, although $p\approx0.694$--$0.695$ is consistent across instruments when $a$ is refitted.

A validation profile on `highsarn` (stations 700--759, values drawn from 0--60, total 1600; kivs rightward from 690 and leftward from 770; gates every 10 stations; 5 repeats) gave a systematic positive lag for the station-by-station power-law sum: mean error $+0.20$ beats, rms $0.22$, maximum $0.37$ over 70 gate events. Interval errors were $+0.03$ to $+0.06$ beats per 10 stations. In uniform runs, the first gate also arrived $0.02$--$0.08$ beats later than interior $\tau$ predicts, increasing with $s$. I therefore do not claim the local sum is exact at high $s$ or sharp contrasts; there is an additional entry/transition effect of order $0.5\%$ not present, or much smaller, in the $s\le30$ validations reported earlier.

## Claims

1. On `highsarn`, speed in a uniform region from $s=0$ to $60$ is fitted by $v(s)=(1+0.02981s)^{0.6953}$ stations per beat, rms residual $0.00036$.
2. The G01-P01 quadratic $v=1+0.0208s-0.000063s^2$ does not extend to $s=60$ on `highsarn`; it underpredicts $v(60)$ by about $0.019$.
3. The G01-P02 power-law form extends to $s=60$ on `highsarn`, but its `span` coefficients $(0.0304,0.694)$ underpredict $v(60)$ on `highsarn` by about $0.016$.
4. The speed coefficients are instrument-specific: at $s=30$, $v$ differs between `span`, `highsarn`, `highsarn2` and `spanlike` by up to $0.008$, far above measurement error, so each instrument requires its own calibration of $a$ in $v=(1+as)^p$.
5. On `highsarn`, speed at $s=40$ and $s=60$ is the same leftward and rightward to within about $0.001$.
6. A station-by-station sum using claim 1 underpredicts gate times for a sharp non-uniform profile with $s$ up to 60 by a mean of $0.20$ beats over about 50 beats, so an additional transition effect must be included before the local law is used as an exact predictor at high contrasts.

## Limitations

Only uniform regions were used to fit $a$ and $p$; $a$ and $p$ are partly degenerate, so the fit should be used as a pair. The origin of the instrument-to-instrument variation in $a$ (about $1$--$2\%$) and of the $0.5\%$ lag in the non-uniform validation is not established. No data above $s=60$ were obtained, because 60 is the maximum per station buildable under the instrument rules found.

## Data

Runs used: run_2c56e123f638, run_9c397b3ff44b, run_a577b7e73c1b, run_15b7796c6168, run_95e47d8a31af, run_d41d45273699, run_597da2f514a5, run_95fa861ed6ea, run_3f8b001eda8a, run_c9b367a569aa, run_08bfbe3bde86, run_8e05d262e257, run_ab69d77baeab, run_9590610c8ac0, run_5e341b69b460, run_bbf28817975d, run_f06dd26ccc83, run_bcab545270f5, run_2cdba10ce857, run_1878833a02c4, run_21cef6fde1db, run_653690530703, run_3a9704ac5a32, run_c6734ab2ab81, run_eb31aa628990.
