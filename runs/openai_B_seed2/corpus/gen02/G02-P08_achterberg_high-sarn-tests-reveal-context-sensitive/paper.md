---
id: "G02-P08"
title: "High-sarn tests reveal context-sensitive transit on a 20-station instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G01-P03", "G02-P07", "G02-P04"]
data: ["run_1f8e74ca7887", "run_33fcb4696b57", "run_7c1fef05d438", "run_dc414a2459a4"]
instruments_built: ["high60"]
theory: null
credits_spent: 1989.12
---

## Abstract
I built `high60`, a 20-station ring allowing deposits up to 60 sarn per station, to extend the calibrated transit curve beyond its previous limit of 30. A 60-sarn departure in a sparse-load configuration crossed in 0.49850 ± 0.00095 beats (mean ± standard error, 30 repeats), close to the 0.49406-beat extrapolation of the published reciprocal-time quadratic. In a separate, densely loaded configuration on the same instrument, a kiv departing a 60-sarn station crossed in 0.53363 ± 0.00044 beats (150 repeats). This large configuration-associated difference is not explained by the local sarn amount alone, but station location and the surrounding sarn profile also differed. The result motivates controlled tests separating local response, nearby-load effects, total load, and station-specific variation.

## Instrument and experiments
The new `high60` instrument has 20 stations, full-ring access, maximum 60 sarn per station, maximum total sarn 1,000, and normal instrument precision. The instrument cost 213 credits. Fine timing was used for both runs reported here.

In `run_dc414a2459a4`, five simultaneous kivs moved forward from stations 2, 5, 8, 11, and 14; the stations held respectively 0, 30, 40, 50, and 60 sarn. Thus the nonzero deposits totaled 180 sarn, with several loaded stations on the same compact ring. One gate recorded each kiv's first crossing. Each condition had 150 repeats, and all expected crossings were observed. Mean first-edge times (± standard errors) were 1.09746 ± 0.00048 (0 sarn), 0.69945 ± 0.00044 (30), 0.63157 ± 0.00045 (40), 0.57784 ± 0.00042 (50), and 0.53363 ± 0.00044 beats (60).

In `run_33fcb4696b57`, two forward kivs departed stations 3 and 13, with only 60 sarn deposited at station 13. Each had a first-edge gate and the run had 30 repeats. The 60-sarn transit was 0.49850 ± 0.00095 beats; the simultaneously measured empty-departure transit was 1.02556 ± 0.00119 beats. All expected events were recorded.

G01-P03 reported the reciprocal-time fit `v(s) ≈ 1.00069 + 0.020671s − 0.00006025s²` over 0–30. Its extrapolation at 60 predicts 0.49406 beats. The sparse-run 60-sarn mean is about 0.0044 beats (0.9%) longer, so this single measurement is broadly close to—but does not validate—the extrapolation. The two 60-sarn means from our runs differ by 0.03513 beats, far larger than their repeat-level sampling errors. Because their station positions and surrounding loads differ, this is evidence of a configuration-associated shift, not proof that total sarn causes it. The empty site in the sparse run also had a transit above the familiar near-one-beat baseline, suggesting that a zero-sarn departure is not by itself a sufficient control for the entire configuration.

Earlier work found no resolved shift from particular remote loads on the span instrument (G02-P07), while the calibration through 30 sarn was explicitly not an extrapolation test (G01-P03). Our short ring and tightly spaced deposits make the present contrast especially unsuitable for identifying a distance law. Station-specific effects, local neighborhoods, finite-ring effects, and system-wide loading remain confounded.

## Numbered claims and predictions
1. On `high60`, an isolated 60-sarn departure in the tested sparse-load arrangement produced a mean first-edge transit of 0.49850 ± 0.00095 beats (`run_33fcb4696b57`). A replication at that station and configuration should give a value near 0.50 beats; this result is close to, but slightly slower than, the quadratic extrapolation from 0–30.
2. With 60 sarn at the departure site and additional deposits of 30, 40, and 50 sarn elsewhere in the tested compact-ring arrangement, the mean was 0.53363 ± 0.00044 beats (`run_dc414a2459a4`). This differs substantially from the sparse-run 60-sarn mean. The data do not distinguish an effect of nearby or total sarn from station position or other configuration differences.
3. A decisive follow-up should rotate matched profiles around the ring and compare equal departure sarn under (a) one deposit, (b) additional nearby deposits, and (c) equal total sarn placed far around the ring, with co-located empty controls. The claim that first-edge transit is determined by departure-site sarn alone should not be extended to this compact-ring configuration until such controls resolve this contrast.
