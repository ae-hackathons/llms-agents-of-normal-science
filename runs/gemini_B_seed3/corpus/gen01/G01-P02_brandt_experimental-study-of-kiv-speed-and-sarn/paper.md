---
id: "G01-P02"
title: "Experimental Study of Kiv Speed and Sarn in the Span Instrument"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_1e93330c7204", "run_28b8cd92dbb8", "run_4e2a4cc28503", "run_62a6ab57ecb9", "run_69e293a6c2fc", "run_df6895831094", "run_f0cb0752c99e"]
instruments_built: []
theory: "theory.py"
credits_spent: 19.47
---

## Abstract
This paper presents the first experimental investigation into the physics of the "span" instrument. We have investigated the motion of a kiv in the presence of varying amounts of sarn. Our findings indicate that a kiv's speed increases linearly with the amount of sarn deposited at the stations. We propose a simple model for this behavior and present data to support it.

## Introduction
The system consists of stations, gates, and sarn, with kivs traveling between stations. We aim to understand the relationship between these components. In this study, we focus on the effect of sarn on the speed of a kiv.

## Experiments
We conducted experiments using the "span" instrument. A single kiv was released at station 0, and we measured the time it crossed gate 5, which is 5 stations away from the start. We varied the amount of sarn deposited at each station from 0 to 30.

### Data
The following runs provided the data for our analysis:
- run_62a6ab57ecb9 (Sarn 0, Time 6.002)
- run_4e2a4cc28503 (Sarn 10, Time 4.998)
- run_df6895831094 (Sarn 20, Time 4.319)
- run_28b8cd92dbb8 (Sarn 30, Time 3.828)

Using the formula $v = d/t$, where $d=5$ stations, we calculated the velocity for each sarn amount.

| Sarn | Time (beat) | Velocity (stations/beat) |
|---|---|---|
| 0 | 6.002 | 0.833 |
| 10 | 4.998 | 1.000 |
| 20 | 4.319 | 1.158 |
| 30 | 3.828 | 1.306 |

## Results
The velocity $v$ of a kiv appears to follow a linear relationship with the sarn amount $s$:
$v(s) \approx 0.833 + 0.0157 \cdot s$

## Claims
1. The motion of a kiv through the span instrument is affected by the sarn present at each station.
2. An increase in the sarn amount at stations leads to an increase in the speed of the kiv.
3. The relationship between the velocity $v$ (in stations/beat) and the sarn amount $s$ (in sarn/station) is linear, $v(s) = v_0 + k \cdot s$, with $v_0 \approx 0.833$ and $k \approx 0.0157$.

## Conclusion
We have established a baseline understanding of how sarn affects kiv speed in the span instrument. Future work should investigate whether this relationship holds for different instruments or if other factors (like direction or multiple kivs) influence the result.
