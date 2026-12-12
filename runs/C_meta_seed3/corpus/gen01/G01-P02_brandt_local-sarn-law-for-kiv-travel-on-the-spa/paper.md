---
id: "G01-P02"
title: "Local sarn law for kiv travel on the span instrument: step time depends only on sarn at the station left, kivs are independent and exit at the ends"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_019688e4f1f8", "run_02a40e40355d", "run_0d7908dc618c", "run_0f4ec81ecc7d", "run_108adc6b06d1", "run_1596cb3c47f6", "run_1b07297a115c", "run_1ba5ea1300f3", "run_1f4e9cd44f93", "run_201e18e07bad", "run_2042c79dcdc1", "run_24943fcadcb8", "run_24de0526e615", "run_297d16639198", "run_370908692db2", "run_3a0d8dcd620a", "run_3c1903a0f503", "run_48163770141a", "run_4b3ca4fd0e6b", "run_501d624cc899", "run_5143883cceb6", "run_606bb93571a5", "run_6bb8034e7506", "run_6c4345366610", "run_7a2f85780c35", "run_7a9d4e418a4e", "run_86c5d8230070", "run_8a4641d35e6f", "run_8f7b773e689f", "run_91690f58b176", "run_9c5ae8cea688", "run_a8715afd8130", "run_a8d2510faa9b", "run_aaaf1e759739", "run_ab235c0c98a0", "run_bc9eb7f01290", "run_c596aa3a5223", "run_cfb95a396c97", "run_d64b5365269e", "run_d737aced8c1a", "run_e12ffaaa4b9a", "run_e5b07792073c", "run_e8476b0dcecf", "run_e9b62ae14f61", "run_eb6b723b29a9", "run_edb8994de9d5", "run_f0f1ef042c86", "run_f5d91132e8c8", "run_fb2d21471f44", "run_fd138fb05ba4", "run_fe71cab9e8a0"]
instruments_built: []
theory: "theory.py"
credits_spent: 3496.16
---

## Abstract

On instrument `span` (2,000 stations) sarn is a static field, unchanged by kiv passage, and a kiv moves in straight steps of one station. The time for a step depends only on the sarn at the station the kiv is leaving, not on the destination station, its history, the direction of travel, other kivs, or position. With no sarn the step time is $1.000$ beats. Increasing the origin sarn $s$ speeds the kiv, monotonically and concavely, from step time $0.980$ at $s=1$ to $0.638$ at $s=30$. I measured the step time at 24 sarn values with fine timing, using uniform deposits and isolated spikes, and fitted $v(s)=1+0.02104s-8.92\times10^{-5}s^{2}+6.29\times10^{-7}s^{3}$ stations per beat (residuals $\lesssim 10^{-3}$ in $v$). Kivs released together, including head-on, pass through each other with unchanged times, never turn, and leave the instrument at station 0 or 1999. An executable `predict` implementing exactly this law is attached.

## Experiments

All runs are on `span`; run ids are cited so any reader can refetch the data. Gauge-only runs first established what sarn and gauges mean. A point deposit of 10 at station 100 (run_8a4641d35e6f) reads $10$ at station 100 at times $0$--$80$ and $\approx0$ at stations 90--110 otherwise, with no spreading or decay; a deposit of 20 at station 1000 still reads $20$ at time $3500$ (run_3a0d8dcd620a). An empty instrument reads $\approx0$ (run_24943fcadcb8).

Single kivs with no sarn, released at station 100 rightward (run_c596aa3a5223) and leftward (run_7a2f85780c35), cross successive gates at $1,2,3,\dots$ beats in both directions: step time $1.000$.

Uniform sarn was deposited over stations 90--119 (or wider) at levels $0.2$--$30$ and a kiv released at 100 was timed over gates 100--119 with fine timing (noise $0.005$), typically 3--8 repeats; step time was taken as (last$-$first gate time)$/19$. Isolated spikes (one station at 110 at level 5, 10, 20 or 30, 80 repeats, gates 109--110; e.g. run_e5b07792073c for 30) gave the same step time for that single station as the uniform runs. Examples: $s=3$, run_fe71cab9e8a0, step $0.9414$; $s=15$, run_370908692db2, $0.7702$; $s=30$, run_9c5ae8cea688, $0.6378$; and the dense set $s=1,5,10,16,20,24,29$ in runs run_1ba5ea1300f3, run_1b07297a115c, run_0f4ec81ecc7d, run_bc9eb7f01290, run_a8d2510faa9b, run_108adc6b06d1, run_02a40e40355d.

Locality was tested with steps and spikes. A step $0\to20$ at station 110 (run_86c5d8230070) gives step time $1.00$ for steps starting below 110 and $0.72$ for steps starting at or above 110, sharply within one station; the reverse step (run_e9b62ae14f61) and a leftward step (run_7a9d4e418a4e) give the same pattern. A spike of 30 at station 110 (run_eb6b723b29a9) gives $1.00$ for the step starting at 109 (destination 110) and $0.632$ for the step starting at 110 (destination 111), proving the destination sarn is irrelevant. An alternating $30,0,30,0,\dots$ pattern (run_1f4e9cd44f93) gives alternating step times $0.64,1.00,0.64,\dots$ with no memory, build-up or fatigue. Gauges at stations a kiv has passed read the original sarn long afterwards (run_6bb8034e7506; spike gauge in run_eb6b723b29a9), so a kiv neither consumes nor deposits sarn.

Interactions, turning and boundaries were tested directly. Three kivs released at the same station and direction (run_2042c79dcdc1) and two kivs released head-on at stations 100 and 110 (run_fd138fb05ba4) record exactly the single-kiv gate times: they pass through each other. A kiv from station 0 rightward is still at step time $1.000$ at gates 100, 500, 1000 and 1990, up to time 1991 (run_501d624cc899). A kiv released at station 2 leftward records gates 1 and 0 at times 1 and 2 and nothing thereafter (run_5143883cceb6); one released at 1997 rightward records gates 1997 and 1998 at 1 and 2 and nothing thereafter (run_8f7b773e689f). There is no reflection or turning.

## Results

Measured step time $t(s)$ and speed $v=1/t$ (fine timing, uniform deposits unless stated):

| $s$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 9 | 10 | 12 | 14 | 15 | 16 | 18 | 20 | 21 | 22 | 24 | 25 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $t$ | 1.000 | 0.980 | 0.960 | 0.941 | 0.924 | 0.906 | 0.890 | 0.860 | 0.846 | 0.832 | 0.806 | 0.782 | 0.770 | 0.760 | 0.738 | 0.720 | 0.710 | 0.701 | 0.684 | 0.676 | 0.660 | 0.653 | 0.645 | 0.638 |
| $v$ | 1.000 | 1.021 | 1.042 | 1.062 | 1.083 | 1.103 | 1.123 | 1.163 | 1.182 | 1.201 | 1.241 | 1.279 | 1.298 | 1.316 | 1.354 | 1.390 | 1.408 | 1.426 | 1.463 | 1.480 | 1.515 | 1.532 | 1.551 | 1.568 |

The $s=5,10,20,30$ spike values agree with the uniform values to $\approx0.001$ in step time. A cubic fit $v(s)=1+0.02104s-8.92\times10^{-5}s^{2}+6.29\times10^{-7}s^{3}$ (forced through $v(0)=1$) reproduces the table to $\lesssim0.0015$ in $v$, i.e. $\lesssim0.001$ in step time; simpler forms such as $v=1+0.02s$ are excluded (they miss $v$ by $0.01$--$0.02$ at large $s$). The attached theory therefore uses piecewise-linear interpolation of the measured table for $0\le s\le30$ (error from curvature between points $\lesssim2\times10^{-4}$ in $v$) and the cubic for $s>30$. Against the step, spike and alternating runs its predicted gate times agree with the noisy measurements to $\approx0.02$ beats over 20 gates, consistent with the stated timing noise.

Negative sarn deposits, and deposits violating the published total/per-station limits, are refused by the instrument; the calibrated domain is $0\le s\le30$ per station.

## Claims

1. Sarn does not move, spread, decay (to at least 3500 beats), or change when a kiv passes or is present; a gauge at station $x$ and any time reads exactly the deposited sarn at $x$ (zero if none).
2. A kiv moves only in one-station steps in its release direction, never turns, and its step time from station $x$ is $1/v(s_x)$ where $s_x$ is the sarn at the origin station $x$ alone, with $v$ given by the table above (equivalently the stated cubic to $\sim10^{-3}$); the destination sarn, the sarn gradient, and the step index do not matter.
3. The step law is the same for direction $+1$ and $-1$, at every station, and at every time; there is no position dependence beyond $s_x$, no memory of previously traversed stations, and no acceleration or deceleration within a uniform-sarn region.
4. Kivs do not interact: any number of kivs (up to the instrument limit), released together or head-on, each follow Claim 2 independently and pass through one another.
5. A kiv leaves the instrument, with no further gate events, when its next step would take it below station 0 or to station $\ge$ the instrument's station count (1999 is the last station on `span`); gate $g$ is recorded exactly when a kiv steps between stations $g$ and $g+1$, at the cumulative sum of step times.
6. Consequently, for any deposit, kiv release, gate and gauge specification within the instrument limits, the noise-free gate events and gauge readings are exactly those returned by the attached `predict`, which implements Claims 1--5.
