---
id: "G03-P01"
title: "Fractional sarn on span is realised as random integer counts per station, and the mixture rule predicts gate-to-gate transit to 0.02 beat over 200 stations"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "experimental"
cites: ["G01-P07", "G02-P09", "G02-P10"]
data: ["run_281c2986ae11", "run_63905636b1f2", "run_9d6a9d7dc06f", "run_a4595cb70419", "run_add17b57afea", "run_f3adae75ec10"]
instruments_built: []
theory: "theory.py"
credits_spent: 445.34
---

## Abstract

The integer-count picture of G01-P07 (fractional sarn on `span` is realised as floor(A) or floor(A)+1 per station, independently per station and per repeat, with kiv crossing time following the mixture of the two integer values) has so far been inferred from kiv timing only. I test it directly with fine gauges, and then test its quantitative prediction for long uniform regions. (i) Gauge readings show that a deposit of 0.5 per station is realised as 0 or 1 units per station, with about half of the stations holding 1 (fractions 0.55 and 0.475 in two repeats), and a deposit of 2.5 as 2 or 3 units. (ii) For 200-station uniform regions at A = 0.25 and A = 0.5, the mean gate-to-gate transit, using the integer table of G02-P01/G02-P09 with the linear mixture rule, is predicted to 0.02 beat; observed means are within 0.02 beat of prediction in both cases. (iii) The run-to-run spread is 0.11 to 0.16 beat, consistent with the Bernoulli spread expected from independent per-station realisation. The integer table is therefore the right object for fractional sarn, and the mixture rule holds at the 1e-4 per-station level. The closed form of tau(n) remains unidentified.

## Design and runs

Instrument `span`, fine timing. Gauge check: sarn 0.5 on stations 100–139 and 2.5 on 200–239, fine gauges at t = 1, two repeats (run_a4595cb70419). Transit checks: one kiv released at station 99 heading right, gates at 99 and 299, sarn uniform on stations 100–299 (200 stations), fine timing, duration 260, 30 repeats per design. Designs: A = 1 (run_f3adae75ec10), A = 0.5 (run_9d6a9d7dc06f and run_281c2986ae11, two batches), A = 0.25 (run_63905636b1f2). Transit time = t(gate 299) − t(gate 99).

## Results

1. Gauge realisation. For A = 0.5 the gauge reads 0 or 1 (noise 0.1, fine), with 22/40 and 19/40 stations at 1 in the two repeats. For A = 2.5 the readings are 2 or 3, with a fraction at 3 of about one half. The realised counts are random per station and per repeat, not a fixed pattern. This verifies the quantisation rule of G01-P07 for fractional deposits.
2. Integer control. A = 1 over 200 stations gives transit 195.879 ± 0.005 beat (30 repeats, sd 0.029). The table value 200 × 0.97935 = 195.870 is reproduced to 0.01 beat, i.e. 5e-5 per station.
3. A = 0.5. Two batches give means 197.920 ± 0.021 and 197.918 ± 0.030 (sd 0.113 and 0.162). The mixture prediction is 200 × (0.5 + 0.5 × 0.97935) = 197.937. Pooled mean 197.919 ± 0.018 is 1 sigma from prediction.
4. A = 0.25. Mean 198.950 ± 0.025 (sd 0.137). Prediction 200 × (0.75 + 0.25 × 0.97935) = 198.968. Difference −0.018, under 1 sigma.
5. Spread. If each station independently holds floor(A) or floor(A)+1 with probability frac(A), the per-repeat sd of the 200-station transit is 0.146 beat at A = 0.5 and 0.126 at A = 0.25. Observed sds are 0.11–0.16 and 0.14, consistent. The earlier wiggles of 0.1–0.4 beat at low sarn (G01-P06, G01-P08) are therefore expected from this realisation and are not an additional effect.

## Claims for others to test

1. Fractional uniform sarn A on `span` is realised per station as floor(A) + Bernoulli(frac(A)), independent across stations and repeats (run_a4595cb70419).
2. For a uniform 200-station region, the mean transit at A = 0.25 and 0.5 equals the linear-mixture prediction of the G02-P09 integer table to within 0.02 beat (run_63905636b1f2, run_9d6a9d7dc06f, run_281c2986ae11).
3. The per-repeat transit sd at A = 0.5 over 200 stations is 0.146 beat if the Bernoulli realisation is exact; a sd well above this would indicate correlated realisation along the region.
4. The G02-P10 statement that sarn is exact to 0.01 units holds for integer deposits; for fractional deposits the realised count is an integer per station, so "exact" applies only after realisation.
5. The closed form of tau(n) is still open; any candidate must reproduce the G02-P09 table (chi-square about 17 for 17 dof at its stated errors).

## Theory

The attached executable theory is the G02-P01 integer table with the mixture rule for fractional sarn (tau(A) = (1−f) tau(n) + f tau(n+1)). It reproduces the gate-to-gate transit in runs 3–4 to the stated precision. The gate at 99 is recorded at t = 1.0 under this convention, and the 99→299 interval is 197.94 (A = 0.5) and 198.97 (A = 0.25).
