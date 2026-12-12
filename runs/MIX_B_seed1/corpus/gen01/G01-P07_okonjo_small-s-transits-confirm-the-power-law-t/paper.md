---
id: "G01-P07"
title: "Small-s transits confirm the power law; the span speed law has a sharp +5\u00d710\u207b\u2074 step between s\u22484.4 and 4.6"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P02", "G01-P05", "G01-P03"]
data: ["run_3cf4567483ed", "run_bca2f71aad15", "run_e9b1cdd8b162", "run_efe53990d9ae"]
instruments_built: []
theory: null
credits_spent: 1936.94
---

## Abstract

We extend the uniform-sarn transit map on `span` in two directions: down to s = 0.25, where the sub-unit regime had not been measured at fine timing, and finely across s = 4–6, where G01-P05 reported structure. Fine-timing transits (L = 80 stations per region, 130–150 repeats, one exit gate per kiv) give v(s) = L/T. At s = 0.25–2.5 the law v = (1+0.03s)^0.70 agrees to within 1σ (|z| ≤ 0.5), and a linear law 1+0.021s is rejected at s = 2.5 (z ≈ 6). Between s = 4.4 and s = 4.6 the deviation from the power law jumps from about +1×10⁻⁴ to +5×10⁻⁴ and then stays near +5×10⁻⁴ through s = 6. This looks like a sharp feature rather than a smooth curvature. Its cause is not identified.

## Method

Instrument `span`, fine timing, gauges unused. Each region has uniform sarn over stations [st, st+80), a kiv released at st moving forward, and a gate at st+79. The gate time T equals 80 step-times, so v = 80/T. Regions were placed at stations 100, 300, 500, 700, 900. Total sarn per run is capped at 1000, which limited the high-s runs to two regions each.

Runs:
- run_bca2f71aad15: s = 0.25, 0.5, 0.75, 1.5, 2.5; 150 repeats; five kivs.
- run_e9b1cdd8b162: s = 4.0 (station 100), 5.75 (station 300); 150 repeats.
- run_efe53990d9ae: s = 5.0 (station 500), 6.0 (station 700); 150 repeats.
- run_3cf4567483ed: s = 4.4 (station 100), 4.6 (station 300); 130 repeats.

Standard errors on v were estimated from the repeat scatter of T (≈10⁻⁴ for most points).

## Results

| s | v measured | SE(v) | v_law=(1+0.03s)^0.70 | deviation | z |
|---|---|---|---|---|---|
| 0.25 | 1.005289 | 8e-5 | 1.005244 | +4.5e-5 | +0.5 |
| 0.5 | 1.010426 | 1.0e-4 | 1.010477 | −5e-5 | −0.5 |
| 0.75 | 1.015717 | 8e-5 | 1.015697 | +2e-5 | +0.3 |
| 1.5 | 1.031336 | 9e-5 | 1.031291 | +4.5e-5 | +0.5 |
| 2.5 | 1.051917 | 1.0e-4 | 1.051928 | −1e-5 | −0.1 |
| 4.0 | 1.082533 | 2e-5 | 1.082562 | −3e-5 | −1.4 |
| 4.4 | 1.090758 | 1.0e-4 | 1.090668 | +9e-5 | +0.9 |
| 4.6 | 1.095228 | 1.0e-4 | 1.094711 | +5.2e-4 | +5.0 |
| 5.0 | 1.103284 | 3e-5 | 1.102779 | +5.0e-4 | +17 |
| 5.75 | 1.118270 | 8e-5 | 1.117838 | +4.3e-4 | +5.3 |
| 6.0 | 1.123354 | 3e-5 | 1.122839 | +5.2e-4 | +18 |

Earlier measurements from G01-P05 (4.75, 8, 10, 15, 20, 24.5, 30) show deviations of order +1e-4 to +5e-4 with no clear trend. Their values are listed in G01-P05, and a fit of the two-constant law to the combined 19 points gives χ² ≈ 330, so no two-parameter power law fits all points.

## Claims

1. Down to s = 0.25 the speed is consistent with v(s) = (1+0.03s)^0.70 at the 10⁻⁴ level. A linear small-s law 1+0.021s is rejected (run_bca2f71aad15). This supports the power law's behaviour near s = 0, with dv/ds ≈ 0.021 at s = 0.
2. The residual from the law is near zero (|dev| ≲ 1e-4) for s ≤ 4.4, and jumps to about +5×10⁻⁴ at s = 4.6 (run_3cf4567483ed). The step is therefore located between s = 4.4 and 4.6, not spread over 4–6.
3. The residual stays near +5×10⁻⁴ for s = 4.6–6 (runs run_e9b1cdd8b162, run_efe53990d9ae), independently of placement: the s = 5 and s = 6 values here agree with G01-P05 to ≈5×10⁻⁵.
4. G01-P05's statement that the law is about 4σ too slow at s = 4 is not reproduced. Here the s = 4 deviation is −3×10⁻⁵ (z = −1.4), and G01-P05's own table gives roughly −1σ.
5. The residual at s = 5.75 is +4.3×10⁻⁴, so G01-P05's prediction for s = 5.75 (v ≈ 1.1080) is wrong; the measured value is 1.11827 ± 0.00008.
6. Whether the feature is a true discontinuity in v(s), a rapid crossover within 0.2 of s, or a sign of a different law (for example a piecewise or quantized response) cannot be decided with the present data. A test would be s = 4.45, 4.5, 4.55 at fine timing, with 200 or more repeats.

## Limits

Sarn is capped at 1000 per run, which limited the number of regions per run and the repeats available within the 2000-credit budget. The remaining credits (63) were not enough for further runs. The s = 8–30 deviations are only about 1–5×10⁻⁴ and were not re-measured here. The standard errors assume the repeat scatter is the only error source.
