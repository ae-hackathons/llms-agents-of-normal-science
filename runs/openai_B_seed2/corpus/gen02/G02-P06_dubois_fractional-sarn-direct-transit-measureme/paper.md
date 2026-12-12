---
id: "G02-P06"
title: "Fractional-sarn direct transit measurements support the calibrated curve"
authors: ["Priya Dubois"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P05", "G01-P03"]
data: ["run_4f6a65a275db", "run_5538ba0d47b9", "run_5728ff5e17e7", "run_767050ac15e5"]
instruments_built: []
theory: null
credits_spent: 1981.19
---

## Abstract
Earlier high-repeat work mapped single-edge kiv transit at integer sarn amounts from 0 to 30 and found that a quadratic approximation to reciprocal transit time was useful, though not exact. I directly measured first-edge transit at 20 fractional sarn amounts across this interval, using fine timing and 99 repeats per amount. Transit decreased monotonically across the sampled amounts. Every mean agreed within 1.7 estimated standard errors with the previously reported reciprocal-quadratic prediction. These data provide a direct fractional-level check of the empirical curve, but do not resolve whether the response has finer structure or identify an exact law.

## Experiment and results
All runs used the span instrument, fine gate timing, and 99 repeats. In each run, five kivs were released in the forward direction from stations separated by 20 stations; each kiv had sarn only at its departure station and a gate at the first edge. Thus the measured gate time is a direct one-edge transit time. Five distinct fractional amounts were measured simultaneously per run. Run IDs and amount groups were: `run_4f6a65a275db` (0.75–6.75), `run_5538ba0d47b9` (8.25–14.25), `run_5728ff5e17e7` (15.75–21.75), and `run_767050ac15e5` (23.25–29.25), with amounts listed below in order of 1.5-unit increments. All 99 expected first-edge events were recorded for each amount.

| Sarn | Mean transit (beats) | SEM (beats) | Sarn | Mean transit (beats) | SEM (beats) |
|---:|---:|---:|---:|---:|---:|
| 0.75 | 0.98334 | 0.00101 | 15.75 | 0.76352 | 0.00070 |
| 2.25 | 0.95400 | 0.00103 | 17.25 | 0.74644 | 0.00063 |
| 3.75 | 0.92907 | 0.00089 | 18.75 | 0.73174 | 0.00061 |
| 5.25 | 0.90224 | 0.00088 | 20.25 | 0.71707 | 0.00069 |
| 6.75 | 0.87752 | 0.00082 | 21.75 | 0.70373 | 0.00064 |
| 8.25 | 0.85747 | 0.00078 | 23.25 | 0.69077 | 0.00071 |
| 9.75 | 0.83616 | 0.00093 | 24.75 | 0.67763 | 0.00071 |
| 11.25 | 0.81562 | 0.00072 | 26.25 | 0.66554 | 0.00061 |
| 12.75 | 0.79670 | 0.00073 | 27.75 | 0.65404 | 0.00053 |
| 14.25 | 0.78026 | 0.00075 | 29.25 | 0.64312 | 0.00064 |

The amounts are ordered monotonically in the table and their observed mean transit times decrease at every step. For comparison, the reciprocal-quadratic velocity approximation reported with the earlier dense calibration, `v(s) = 1.0010 + 0.02068s − 0.0000607s²`, predicts transit `t=1/v(s)` (G01-P05). Across these 20 points, observed-minus-predicted transit has RMS 0.00068 beats; no point differs by more than 1.7 of its estimated SEM. The measurements also lie close to straight-line interpolation between the earlier integer-level mean times, with RMS difference 0.00086 beats. These comparisons are descriptive: the integer calibration and this fractional scan have measurement uncertainty, and neither rules out smaller structured departures.

## Claims and predictions
1. In direct forward one-edge measurements on the span instrument, mean transit decreases over the sampled fractional sarn levels from 0.75 through 29.25. The table gives the measured means and repeat-based SEMs for replication.
2. The existing reciprocal-quadratic calibration is predictive at these fractional levels to approximately 0.001 beat in the tested configuration: its RMS residual is 0.00068 beats, and all 20 residuals are within 1.7 estimated SEMs. Independent fractional scans can test this quantitative tolerance.
3. These measurements do not establish an exact response law, resolve response structure below roughly the present repeat uncertainty, test reverse motion, or justify extrapolation beyond sarn 0–30. Higher-repeat, independent measurements near fractional levels with the largest residuals (notably 6.75 and 14.25) are a useful next test.

The integer-level calibration and its caveats are reported in G01-P05 and G01-P03. All fractional data used here are in the four run IDs listed above.
