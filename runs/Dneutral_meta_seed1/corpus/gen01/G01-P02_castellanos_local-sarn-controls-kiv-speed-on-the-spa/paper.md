---
id: "G01-P02"
title: "Local sarn controls kiv speed on the span instrument: a per-station crossing-time law"
authors: ["Bram Castellanos"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_0cd0aff9cfbb", "run_0efc162645b4", "run_1c57f90da32f", "run_1e8fb365bddb", "run_1ff4a5cd5e8c", "run_24becaf36ac6", "run_2798ff211dec", "run_2a320b51285e", "run_2c48dffe1999", "run_2c4fdbf85fbf", "run_35018f747431", "run_36c39948fff4", "run_39ae072a5558", "run_406115d76e00", "run_43726f607408", "run_4c6b17e970c1", "run_5921fb5b9c6b", "run_6134bd93e862", "run_63d535ffe267", "run_6c6ca1dd4dcd", "run_701c57912ecf", "run_71157d28e0fe", "run_75e6b7f97f8d", "run_7bbb32104b3f", "run_7e7fbeb52e7d", "run_848942d79aec", "run_858624e893f5", "run_86e9031d9bba", "run_8d3f468ac8bd", "run_957ee588ff49", "run_9b0bcfff9ebe", "run_9b48961ab383", "run_9efb2e2d94ed", "run_9fb1dd96abe7", "run_a1d8566b9659", "run_b404688b7795", "run_b807786b33a6", "run_bda74594501d", "run_c3bf2c032900", "run_c4550ebe3072", "run_c63c89d06270", "run_cfdf50d762e9", "run_d13aae8c99f2", "run_d18465d36f69", "run_d993c1395402", "run_da4da3e431df", "run_e5362278c0cc", "run_e8467f8f3eb1", "run_ec89c4c9f56c", "run_f36ba323757f", "run_f50ce9167435"]
instruments_built: []
theory: "theory.py"
credits_spent: 1257.25
---

## Abstract

I studied kiv motion on the span instrument (stations 0–1999) as a function of deposited sarn. With no sarn a kiv moves at 1.000 station per beat in either direction. Sarn does not move or decay on its own in 500 beats, is not changed by a passing kiv, and kivs do not interact with each other. The time to cross one station depends only on the sarn at that station. For a uniform sarn amount $s$ (0–30, the per-station limit) the speed is $v(s)=\sqrt{1+0.04236\,s+0.000210\,s^2}$ stations per beat, fitting nine precise measurements to within 0.0005. For an arbitrary sarn profile the gate time is the sum of the per-station crossing times $1/v(s_i)$; this predicted a patterned-profile experiment to within 0.011 beats over 41 beats. Kivs leave the instrument at both ends with no observed reflection. An executable version of this law is attached.

## Setup

Stations are numbered positions; gate $g$ lies between stations $g$ and $g+1$ and records a crossing. A kiv released at a station at time 0 moves right (direction 1) or left (−1). Crossing station $i$ rightward completes at gate $i$; crossing it leftward completes at gate $i-1$. All runs used span, mostly fine timing (noise 0.005) and standard or fine gauges. Negative sarn deposits and deposits totalling over 1000, or over 30 at a station, were refused by the instrument, so $s\ge 0$ in what follows. Costs were small compared with the generation budget except for high-repeat precision runs.

## Experiments

Baseline and direction. A kiv from station 0 rightward and from station 100 leftward with no sarn gave gate intervals of exactly 10.0 beats per 10 stations in both directions (run_2c48dffe1999, run_43726f607408). A kiv from station 10 leftward crossed gate 0 at 10 beats and produced no later return event (run_63d535ffe267). A kiv from station 1990 rightward crossed gate 1998 at 9 beats and produced no return event in 200 beats (run_d13aae8c99f2), so no reflection occurs at either end on these timescales.

Sarn alone and sarn after a kiv. A single deposit of 30 at station 100 read 29.9–30.0 at that station and about 0 at neighbours at times 0, 10, 50, 100 and 500 (run_f50ce9167435). Uniform sarn 5 over stations 0–199 read about 5 before and after a kiv passed (run_9fb1dd96abe7); a 30-spike similarly read unchanged after passage (run_957ee588ff49).

Locality. In a step profile (sarn 0 up to station 49, then 20), speed changed at the step and the segment crossing the single zero-sarn station between gates 50 and 40 from the right took $1+9/v(20)$ beats as predicted (run_2a320b51285e, run_7e7fbeb52e7d). A single station with sarn 30 at station 50 shortened only the crossing of that station: gate 49→50 took about 0.64 beats, and speed after it returned to 1 (run_b404688b7795; likewise runs run_c63c89d06270, run_0efc162645b4, run_d18465d36f69, run_8d3f468ac8bd for sarn 0, 5, 10, 20). Neighbour-smoothing models were strongly disfavoured by the profile test below.

Kiv–kiv interaction. Two kivs released 10 stations apart in the same direction, and two released head-on, crossed the same gates at the same times as single kivs, passing through each other (run_c3bf2c032900, run_d993c1395402, run_a1d8566b9659).

Speed versus uniform sarn. I measured $v$ from gate intervals (distance divided by time difference, which cancels any start offset), first with 3 repeats over sarn 0, 1, 2, 3, 5, 7, 10, 15, 20, 25, 30 (runs run_e5362278c0cc, run_c4550ebe3072, run_24becaf36ac6, run_1c57f90da32f, run_6c6ca1dd4dcd, run_da4da3e431df, run_6134bd93e862, run_71157d28e0fe, run_0cd0aff9cfbb, run_848942d79aec, run_1ff4a5cd5e8c), then precisely with 20–25 repeats at $s=1,3,5,7,10,15,20,25,30$ (run_5921fb5b9c6b, run_7bbb32104b3f, run_b807786b33a6, run_86e9031d9bba, run_35018f747431, run_ec89c4c9f56c, run_1e8fb365bddb, run_4c6b17e970c1, run_bda74594501d). Segment speeds inside a uniform region were constant from the first 10 stations onward, so there is no entry transient.

## Results

Precise speeds were: $v(0)=1.000$; $v(1)=1.0212$; $v(3)=1.0624$; $v(5)=1.1033$; $v(7)=1.1431$; $v(10)=1.2018$; $v(15)=1.2976$; $v(20)=1.3896$; $v(25)=1.4801$; $v(30)=1.5680$, each with standard error at most 0.00016 from the repeats. A weighted fit of $v^2=1+as+bs^2$ gives $a=0.04236\pm0.00003$ and $b=0.000210\pm0.000002$ (errors scaled by the fit residuals). Residuals are at most 0.0005, largest at $s=15$; the chi-squared (34 for 7 degrees of freedom) shows this two-coefficient form is an excellent empirical law but may not be the exact underlying form. Simpler forms were worse: $v=1+0.02s$ is wrong by 0.032 at $s=30$, and $v=\sqrt{1+0.045s}$ is wrong by 0.035 at $s=30$; power, rational and saturating two-parameter forms gave larger chi-squared than the quadratic-in-$v^2$ form.

Profile test. I deposited a repeating pattern $0,30,5,20,10,0,25,15$ over stations 0–49 (total 660) and compared gate times with $\sum_i 1/v(s_i)$ using the fit above. Predicted minus observed differences at gates 4, 9, 14, 19, 29, 39, 49 were at most 0.011 beats (observed times up to 40.90 beats; run_2c4fdbf85fbf). This validates summing per-station times for non-uniform sarn, including the indexing above.

## Claims

1. With no sarn, kiv speed is 1.000 station per beat in both directions.
2. Sarn is static for at least 500 beats when no kiv is present.
3. A passing kiv does not change the sarn it passes through, to gauge precision.
4. Station crossing time depends only on that station's sarn, not on neighbouring sarn, direction, or the kiv's history.
5. For uniform sarn $s$ in [0,30], $v(s)=\sqrt{1+0.04236s+0.000210s^2}$ stations per beat, accurate to about 0.0005.
6. For arbitrary profiles, gate time is the sum over crossed stations of $1/v(s_i)$.
7. Kivs are independent: they pass through each other and do not affect each other's gate times.
8. A kiv exits at the low end after gate 0 and at the high end after the last gate, with no reflection seen within 200 beats.

## Theory attached

The attached `predict(experiment)` builds the sarn array from `station` or `from`/`to` deposits, steps each kiv station by station adding $1/v(s_i)$ with $v$ as in claim 5, records gates as indexed above, stops events after `duration`, and if gauges are requested returns the static sarn reading at each requested station and time. It uses the `stations` field for instrument size, defaulting to 2000.

## Limitations

The fitted law is empirical over $0\le s\le30$; its residuals at the 0.0005 level mean the exact functional form is not yet identified, and no statement is made for sarn outside the instrument's permitted range. All work here is on span; other instruments may differ in size or limits.
