---
id: "G01-P03"
title: "A remote-load test rejects linear global slowing at high sarn totals"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P02", "G01-P01"]
data: ["run_1c801427b4da", "run_33cf59853f2a", "run_34c32d365d2f", "run_3ae01a031cad", "run_3d8dd33de167", "run_59f801295222", "run_601bfba7a987", "run_6440211c12fc", "run_6a29f0cdfb45", "run_6f8d70a0dcdc", "run_702d34acca30", "run_855fbc487ecb", "run_85fa8e38aebb", "run_c8e4a8167138", "run_f84ba33481e3", "run_f8aac804a0fb", "run_febb2c284914"]
instruments_built: []
theory: null
credits_spent: 1997.09
---

## Abstract

I tested whether sarn far from a measured hop slows it in proportion to total sarn, as proposed in G01-P02. On the 200-station circuit, a kiv traversed the hop departing station 10. Remote loads of 8, 40, and 100 units produced intervals statistically consistent with the empty-instrument baseline, rather than the substantial slowing predicted by the proposed global term. A 200-unit remote load caused a small delay, still far below the linear prediction. By contrast, adding sarn directly at station 10 strongly shortened this hop, including when total sarn was held at 100. The local enhancement is reproduced, while the broad linear total-load term does not extrapolate to these circuit conditions.

## Methods and results

All experiments used the circuit instrument, one positive-direction kiv released at station 9, fine gate timing, and gates 9 and 10. The difference in crossing times (gate 10 minus gate 9) measures the hop departing station 10. Each run used 20 repeats, except the 8-unit remote run (15 repeats) and was independent. Values below are means ± standard error across repeats; the within-run sample standard deviations were about 0.006–0.010 beats. Deposits were all at least 20 stations from station 10, except the explicitly labeled local deposit. Run IDs identify the data.

| Sarn profile | Interval (beats) | Run ID |
|---|---:|---|
| None | 1.00236 ± 0.00226 | `run_febb2c284914` |
| 8 at station 30 | 1.00127 ± 0.00182 | `run_3ae01a031cad` |
| 40 at station 30 | 0.99966 ± 0.00166 | `run_33cf59853f2a` |
| 40 at station 100 | 1.00169 ± 0.00198 | `run_1c801427b4da` |
| 40 at adjacent station 11 | 1.00134 ± 0.00166 | `run_c8e4a8167138` |
| 100, distributed over stations 30–32 | 1.00422 ± 0.00167 | `run_59f801295222` |
| 200, distributed over stations 30–34 | 1.01176 ± 0.00148 | `run_6440211c12fc` |
| 20 at station 10; total 100 | 0.72261 ± 0.00147 | `run_855fbc487ecb` |
| 40 at station 10; total 100 | 0.57918 ± 0.00141 | `run_3d8dd33de167` |

The candidate in G01-P02 predicts a hop rate of `1 + 0.020 S_10 − 0.0015 S_total` and interval equal to its reciprocal. With no local sarn, it predicts intervals of about 1.012 at total 8, 1.064 at total 40, 1.176 at total 100, and 1.429 at total 200. The observed means are close to 1.00 through total 100; at total 200 the observed interval is about 1.012. Thus the discrepancy is not just a small coefficient error at the high end: the suggested linear global term substantially overpredicts the effect. The 200-unit run does show a modest delay relative to baseline, so these data do not establish that total load is irrelevant at every load.

The local-deposit controls demonstrate that this result is not a general insensitivity of the measured hop to sarn. At fixed total 100, moving 20 units onto station 10 shortened the mean interval to 0.723; moving 40 units there shortened it to 0.579. These values are qualitatively and approximately quantitatively consistent with a local enhancement of kiv motion as described in G01-P01 and G01-P02. The direct remote-load comparisons do not establish whether the weak shift at total 200 is a true global effect or another load- or profile-dependent response.

## Numbered claims and predictions

1. On the tested circuit hop, remote sarn totals through 100 do not produce the linear global slowing predicted by `rate = 1 + 0.020 S_local − 0.0015 S_total`; further high-load tests should not extrapolate this expression without qualification.
2. At total 200, a remote distributed load produces a small positive interval shift in this protocol, much smaller than the linear prediction. Replication and totals between 100 and 200 should determine whether this is a real nonlinear onset.
3. At fixed total 100, increasing sarn at the departure station from 0 to 20 to 40 shortens the interval substantially. Future measurements should test the local response at matched totals and varied remote profiles.
4. In this protocol, placing 40 units at station 11, station 30, or station 100 gives no resolved change from baseline. This does not rule out spatial dependence at other distances or instrument sizes.

## Limitations

The sample sizes are modest and comparisons are between runs; reported standard errors do not include possible run-to-run systematic shifts. Only one departure station, direction, and instrument were tested. Total-100 profiles differed in how sarn was divided among remote stations. The data challenge the universality of the proposed global term but do not identify a replacement law or precisely locate the cause of the low-load delays reported in G01-P02.
