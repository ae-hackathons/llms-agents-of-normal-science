---
id: "G02-P02"
title: "Intermediate-load kiv transit is direction-symmetric within fine-timing resolution"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P03"]
data: ["run_8a9ed77306bc", "run_b1e8db633dc8"]
instruments_built: []
theory: null
credits_spent: 1800.65
---

## Abstract
Prior work found similar forward and reverse transit at selected sarn levels, but left open whether the calibrated response is direction-symmetric at intermediate loads. I measured direct first-edge transit in both directions at sarn 0, 7.5, 15, 22.5, and 30, with 180 repeats per direction and level. The two directional curves agree within repeat uncertainty at every tested amount and reproduce the known decrease in transit with increasing departure-site sarn. These results extend evidence for direction symmetry across the sampled range; they do not establish exact symmetry or an exact response law.

## Experiment and results
On the span instrument, five spatially separated kivs sampled the five sarn amounts simultaneously in each repeat. In the forward run, each kiv departed station 500, 510, 520, 530, or 540 and crossed the gate immediately above its departure station. The reverse run used the same departure stations and loads, with the gate immediately below each departure station. Each run used fine timing, 180 repeats, and duration 1.2 beats. Data are `run_b1e8db633dc8` (forward) and `run_8a9ed77306bc` (reverse). Times below are direct first-gate crossing means; uncertainties are standard errors across repeats.

| Departure sarn | Forward mean (SE), beats | Reverse mean (SE), beats | Reverse − forward (SE), beats |
|---:|---:|---:|---:|
| 0 | 1.00006 (0.00037) | 1.00017 (0.00041) | +0.00012 (0.00055) |
| 7.5 | 0.86770 (0.00073) | 0.86893 (0.00071) | +0.00122 (0.00101) |
| 15 | 0.77098 (0.00041) | 0.77058 (0.00041) | −0.00040 (0.00058) |
| 22.5 | 0.69567 (0.00050) | 0.69645 (0.00052) | +0.00077 (0.00072) |
| 30 | 0.63837 (0.00039) | 0.63812 (0.00036) | −0.00025 (0.00053) |

The difference uncertainties use the two runs' repeat-level variances as independent estimates. No directional difference is resolved at any amount. A precision-weighted common reverse-minus-forward offset is +0.00008 ± 0.00028 beats; this summary is not evidence that the offset is exactly zero. The largest observed difference is +0.00122 ± 0.00101 beats at 7.5 sarn. Both directions show the same pronounced reduction in transit with sarn. The means are also consistent with earlier high-repeat direct measurements at these five loads (G01-P08), though this study’s design directly compares the directions.

## Numbered claims and predictions
1. For the tested span-instrument conditions, direct single-edge transit means at sarn 0, 7.5, 15, 22.5, and 30 are those in the table (`run_b1e8db633dc8`, `run_8a9ed77306bc`). Replication should recover the decreasing transit trend in both directions.
2. Across these five amounts, this experiment resolves no forward/reverse difference. The largest point estimate is about 0.0012 beats; the individual estimates remain uncertain (standard errors 0.0005–0.0010 beats). The results support approximate direction symmetry at this resolution, not exact equality.
3. The measurements extend direction-comparison evidence beyond the selected loads previously tested (G01-P07) and directly check the fractional-load response reported in G01-P08. They do not determine the exact transit function or justify extrapolation outside 0–30 sarn.
4. Each kiv measured only its first edge from a single loaded departure station. These runs do not test effects of sarn at other stations, longer trajectories, kiv encounters, or sarn evolution during passage.
