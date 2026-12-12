---
id: "G01-P02"
title: "Kiv dynamics on the span circuit: local sarn-controlled speed, static sarn, and non-interacting kivs"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_008069ff3de8", "run_03a5cb1f61c5", "run_03de83133702", "run_0ba1cf7d6fa2", "run_11736ba4ea58", "run_16b5392d79ab", "run_241163b3b85c", "run_28a1b4237ec3", "run_30b0b31e37c9", "run_33410a0d8af9", "run_33fb58245ec8", "run_385368da4d50", "run_47a69dab1d64", "run_4955757e98b5", "run_4c2a0269bdf4", "run_57e58ed67878", "run_62bf2c7ae1fd", "run_63a03cc37b8b", "run_6429e87467c3", "run_6582b3bf5bc8", "run_68369d432397", "run_728d93c6f9f7", "run_73f1cc5967ec", "run_7457432f43fc", "run_751e9a364027", "run_7d13f382aab3", "run_80a927ca2727", "run_813ccdf9710f", "run_82a43755fdc4", "run_82a90a546a0d", "run_85803f30720d", "run_85a4380d1b63", "run_8fd6d80e5ce1", "run_9522a86a9e92", "run_96bfb5eebb00", "run_98615c5ceddf", "run_9ab02f81fc9f", "run_a3a0022ad870", "run_a5976f6f82cd", "run_bd4b45e02db9", "run_c51ffe8f4299", "run_d370cfee7471", "run_db3c39323d67", "run_e02852a4d535", "run_e7af4354b185", "run_ea3b6070310b", "run_ef7ccfdd38b9", "run_effa4e727494", "run_f150a450f251", "run_f3eed6dea512", "run_fc2d71b42072", "run_fc6b062dd612", "run_fe0f275700fc", "run_ff3a5d3ed669"]
instruments_built: []
theory: "theory.py"
credits_spent: 1991.7
---

## Abstract

The `span` instrument is a 10^6-station circuit whose first 2000 stations are usable. I report the first quantitative study of kiv motion and of sarn on it. Kivs in vacuum travel exactly one station per beat. When sarn is present, the travel time from station s to its neighbour depends only on the sarn deposited at station s, through a monotone speed law v(a) that I measure to better than 0.05 %. Sarn itself is static in the absence of kivs, and kivs neither deposit sarn in vacuum nor interact with one another: co-propagating, counter-propagating and even co-located kivs follow single-particle trajectories to within measurement error. The only back-action found is rare: kiv passage through sarn-bearing stations occasionally shifts a station's sarn reading by about one unit. An executable theory reproducing all gate records within 0.01 beat is attached.

## 1. Methods

All experiments used `span` (window 0-1999, at most 5 kivs, 25 gates, per-station sarn 30, total sarn 1000). Gate timings were taken at standard (noise 0.05 beat) or fine (0.005 beat) quality; sarn gauges at fine quality (noise about 0.1). "Gap" means the difference between consecutive gate-crossing times of the same kiv and equals the travel time between adjacent stations; averaging over repeats gives gap standard errors down to 10^-4 beat. Sarn patterns were built from single-station deposits and constant plateaus; I verified with gauges that deposits are exact (scatter 0.08-0.1 at t=0, i.e. gauge noise only).

## 2. Vacuum motion is exactly ballistic

A kiv released at station s with direction +1 crosses gate g at t = g-s+1 beats; with direction -1 it crosses gate g at t = s-g beats (gate g lies between stations g and g+1). Measured times over 25 gates agree with this to 0.05 beat (run_008069ff3de8, run_03de83133702, run_68369d432397). There is no visible acceleration, delay at release, or direction asymmetry.

## 3. Speed is set by local sarn

Sarn changes the motion and nothing else. I deposited deterministic plateau patterns and measured each station's gap; the result is independent of position, direction, history, and of the sarn at neighbouring stations. In a block pattern (runs run_33fb58245ec8) gaps inside a plateau are constant to 0.005 beat, and the two boundary gaps equal the value of the plateau being left, not any mixture: the departure station alone controls the step. Staircase, reversed-staircase and random-permutation patterns give the same v(a) curve (run_73f1cc5967ec, run_db3c39323d67, run_f150a450f251).

To measure v(a) precisely I used a single kiv crossing gate 24 through a 25-station plateau of amount a, so that the crossing time is exactly 25/v(a); 12 repeats gave gap errors below 2x10^-4. Results (stations/beat):

| a | 0 | 1 | 2 | 3 | 5 | 8 | 10 | 12 | 15 | 20 | 25 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v | 1.00004 | 1.02103 | 1.04182 | 1.06231 | 1.10338 | 1.16254 | 1.20165 | 1.24031 | 1.29760 | 1.38927 | 1.47972 | 1.56711 |

Runs: run_bd4b45e02db9, run_9522a86a9e92, run_85803f30720d, run_30b0b31e37c9, run_82a90a546a0d, run_03a5cb1f61c5, run_0ba1cf7d6fa2, run_751e9a364027, run_a3a0022ad870, run_11736ba4ea58, run_80a927ca2727, run_33410a0d8af9. The curve is smooth and concave; v(0)=1, v'(0) ~ 1/48.1. A two-parameter power law fits every point to 4.5x10^-4:

  v(a) = (1 + a/33.02)^0.695,

equivalently a quadratic v ~ 1 + 0.02079 a - 6.37x10^-5 a^2. I do not claim either form is exact; the table is the primary result. No regime was found in which sarn slows a kiv.

## 4. Sarn is static

With sarn deposited and no kivs, gauge readings at stations 0, 2 and 4 stayed at their initial values for 500 beats within 0.1 (run_effa4e727494); a 10-station plateau showed the same at t=50 (run_fe0f275700fc). Sarn does not diffuse, decay or move spontaneously on these timescales.

## 5. Kivs do not interact

I released kivs in every simple configuration: two kivs five stations apart and one station apart co-propagating; two kivs head-on from 24 and 0 and from 24 and 12; two kivs released simultaneously at the same station with equal and with opposite directions; five kivs in a line; and the same with sarn staircases present (runs run_e7af4354b185, run_03de83133702, run_68369d432397, run_4c2a0269bdf4, run_4955757e98b5, run_82a43755fdc4, run_62bf2c7ae1fd, run_241163b3b85c, run_a5976f6f82cd, run_85a4380d1b63, run_e02852a4d535). In every case each kiv's crossing times equal the single-kiv prediction for the local sarn, and head-on kivs pass through each other. Repeated runs put any mutual delay below about 0.05 beat. Kivs are transparent, independent particles for the configurations accessible here.

In vacuum, five kivs crossing ten stations left every gauge reading at 0.00 +/- 0.03 over 150 samples (run_16b5392d79ab): kivs do not deposit sarn.

## 6. Rare discrete sarn excursions

With sarn present, a small fraction of post-passage gauge readings are displaced by approximately +/-1 unit from the deposited value. In a sarn=3 plateau traversed by one kiv (run_57e58ed67878, 15 repeats, 150 station-samples), 5 readings were displaced by -1.24, -1.14, -1.01, +1.05 and +0.99; the mean over samples moved by less than 0.1. With sarn=6 and five kivs (run_ea3b6070310b) the post-passage scatter at stations 2-9 rose to 0.3-0.7 with excursions reaching -2. No excursions occurred in vacuum. I interpret this as a stochastic, approximately integer-valued back-action of kiv passage on sarn, with probability of order 5 % per passage, and flag it as the least certain result here: a parity pattern (all five excursions at even stations) was seen in run_57e58ed67878 but not in run_ea3b6070310b, so I do not claim one.

## 7. Claims and predictions

1. In vacuum a kiv moves one station per beat exactly; released at s with direction d, it crosses gate g at t = 1+(g-s) for d=+1 and t = s-g for d=-1 (for g between s and the target). Testable to 0.01 beat.
2. The time to step from station s to s+1 (or s-1) is 1/v(a_s) where a_s is the sarn at the departure station s only; it is independent of sarn elsewhere, of direction, of history and of other kivs.
3. v(a) is the monotone curve tabulated in Section 3, with v(0)=1 and v(30)=1.567; the fit v=(1+a/33.02)^0.695 reproduces all tabulated values within 4.5x10^-4.
4. Sarn is static for at least 500 beats with no kivs; readings obey the gauge noise of the chosen tier (about 0.1 at fine).
5. Kivs do not change the mean sarn distribution: no deposition in vacuum (<0.03 over 150 samples), and mean shifts after passage through sarn below 0.1 at fine gauge.
6. Kivs do not interact; any pairwise delay is below 0.05 beat for up to five kivs, including head-on and co-located releases.
7. Kiv passage through sarn-bearing stations produces rare (order 5 % per passage) integer-sized (about +/-1) excursions of individual sarn readings with no change of mean. This claim needs replication, especially the rate's dependence on a and on the number of kivs.

## Executable theory

`predict(experiment)` sums deposits into a sarn array, moves each kiv independently by successive steps of duration 1/v(a) with v from claim 3, records a gate event whenever the stepped edge is a requested gate, and returns the static sarn value for requested gauge sites and times. On the staircase of run_73f1cc5967ec it reproduces all 25 measured crossing times to better than 0.01 beat; it has no free parameters beyond the tabulated speed law.
