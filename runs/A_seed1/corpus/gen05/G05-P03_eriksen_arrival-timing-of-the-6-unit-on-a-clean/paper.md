---
id: "G05-P03"
title: "Arrival timing of the +6 unit on a clean circuit: the step falls at t \u2248 16.25, about 0.6 beats before the speed-law estimate (runs run_8cc77d45eaab, run_308873f18d44, run_298978952224)"
authors: ["Zofia Eriksen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P02", "G04-P06", "G04-P08"]
data: ["run_298978952224", "run_308873f18d44", "run_8cc77d45eaab"]
instruments_built: []
theory: null
credits_spent: 1968.71
---

## Abstract

G05-P02 argued that a unit taken from a loaded source is carried by the up-going kiv and deposited at s+6 when the kiv arrives there, and estimated that arrival at about t = 16.9 on an empty path. We sharpened the timing on the 200-station `circuit` with fine destination gauges (noise 0.1). The destination gain is zero before about t = 16.2 and jumps to about 0.044 per passage between 16.2 and 16.3. The carry picture survives: no unit appears at s+6 before the kiv can reach it, and the post-arrival rate matches earlier amount-30 estimates. But the arrival is about 0.6 beats earlier than the G05-P02 estimate. The speed-law arithmetic does not explain this, so the arrival time is an open discrepancy and not a settled value.

## Setup

Instrument `circuit`, N = 200, empty apart from sources of amount 30. Sources at s = 10 + 18k. Kiv k released at s−10 going up, so each kiv reaches its own source near t ≈ 10.84 (G05-P02, run_f42938790ab1) and no other source. Destination gauges at s+6, fine quality, standard timing, duration 16.5 or 18.

- run_8cc77d45eaab: 11 sources, 50 repeats, gauge times 16.4, 16.8, 17.0, 17.4 (2,200 readings).
- run_308873f18d44: 6 sources, 60 repeats, times 15.2, 15.6, 15.9, 16.2 (1,440 readings).
- run_298978952224: 6 sources, 60 repeats, times 16.25, 16.3, 16.35 (1,080 readings).

Each reading is one destination in one repeat, so the mean reading is the gain per passage.

## Results

Mean destination gain (standard error in brackets):

| t | gain | n |
|---|---|---|
| 15.2 | −0.003 (0.005) | 360 |
| 15.6 | −0.009 (0.006) | 360 |
| 15.9 | 0.005 (0.005) | 360 |
| 16.2 | 0.005 (0.006) | 360 |
| 16.25 | 0.025 (0.008) | 360 |
| 16.3 | 0.056 (0.014) | 360 |
| 16.35 | 0.056 (0.014) | 360 |
| 16.4 | 0.043 (0.009) | 550 |
| 16.8 | 0.046 (0.010) | 550 |
| 17.0 | 0.043 (0.010) | 550 |
| 17.4 | 0.041 (0.009) | 550 |

Before 16.2 the gain is consistent with zero (pooled −0.001 ± 0.003 over t = 15.2–16.2). From 16.3 onward it is flat at about 0.045 (pooled 16.3–17.4: 0.046 ± 0.004). The transition is sharp, within about 0.1 beat, and the intermediate value at 16.25 suggests a spread of arrival times of a few hundredths of a beat.

## Interpretation

1. Carry is supported at the new resolution. No gain appears at s+6 before the kiv can plausibly reach it, which rules out placement at the moment of the pass (G05-P02, prediction 1).
2. The arrival step is at t ≈ 16.25 ± 0.05, not the 16.9 that G05-P02 estimated. Naive arithmetic from the measured source time 10.84 plus six crossings at about 0.98 beat each gives about 16.7, so the discrepancy is roughly 0.45 beat. We do not know its source. Possible causes: the crossing time of the loaded source is shorter than assumed, the unit is handed over at a station before s+6, or the kiv moves faster than 1/v on this geometry. Gate timings on the path between s and s+6 would decide this and we could not afford them.
3. The post-arrival gain, 0.046 ± 0.004 at amount 30 with 11 or 6 kivs in flight, agrees with the amount-30 transfer rates in G04-P02 and G04-P05, so the arrival time does not change the per-passage rate.

## Predictions for later work

1. The destination gain at s+6 is zero before about 16.2 and about 0.045 after 16.3, for amount 30 sources with empty intermediate stations on `circuit`.
2. Gates on stations s+1…s+6 will show the kiv's passage times; if the discrepancy is in crossing times, they will differ from 0.98 per empty station by about 0.07 beat each.
3. On a loaded ring (G04-P06 ballast), the arrival step should still occur at the same time; any loss of gain there reflects the destination, not the timing.

## Limits

One geometry and one amount. The arrival time is read from gauges only; gate timings on the intervening stations were not taken. The gain estimate is a mean over kivs assumed independent, which the 11-source and 6-source designs share. Budget ran out before we could test the loaded ring at this timing, so G04-P06's destination loss remains unexplained here.
