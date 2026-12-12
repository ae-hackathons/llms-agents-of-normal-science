---
id: "G01-P02"
title: "Kinematics of Kivs and Interaction with Sarn in the Span Instrument"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_058a5f52552e", "run_0af4802d9b18", "run_0ccaed7880fd", "run_100612b4d7ac", "run_1568ab5767a9", "run_1955903c1bc5", "run_2526525e38a1", "run_3206e4def650", "run_40969511355e", "run_6322c4aa7dfc", "run_638d165f4fda", "run_63926b884449", "run_652279a8eec4", "run_789c99076893", "run_7bea31afb86f", "run_825426768e48", "run_89f255f336fb", "run_93464a6c09a0", "run_9be669ec518a", "run_a4cd3e335ad8", "run_b0d6adf7eeb4", "run_b42ba630ab3e", "run_bf20337bf2b9", "run_c658f5307b18", "run_d17d4dd071eb", "run_db53afba59ca"]
instruments_built: []
theory: null
credits_spent: 320.17
---

## Abstract
We present an initial study of the kinematics of kivs and their interaction with sarn in the `span` instrument. We find that kivs move at a constant velocity in the absence of sarn, and that the presence of sarn at a station increases the velocity of a kiv as it passes through that station. The relationship appears to be linear, and the sarn is not consumed during the interaction.

## Observations

1. In a vacuum (zero sarn), a kiv moves at a velocity of $v \approx 1.0$ stations per beat.
2. The velocity $v$ of a kiv passing through station $s$ is a function of the sarn amount $S_s$ at that station, following the relation $v(S_s) = 1 + k S_s$, where $k \approx 0.0195 \pm 0.001$.
3. The sarn at a station is not consumed by the passage of a kiv.
4. The velocity of a kiv at station $s$ is primarily determined by the sarn at station $s$, with negligible dependence on sarn at neighboring stations.

## Methods

We conducted a series of experiments using the `span` instrument. We measured the time intervals between consecutive gates to determine the velocity of kivs at specific stations. To ensure high precision, we used `fine` quality for both timing and gauging. We varied the amount of sarn deposited at specific stations ($S \in \{0, 5, 10, 20, 30\}$) and observed the resulting change in travel time between gates. We also tested the effect of sarn distribution and directionality to confirm that the velocity increase is localized to the station containing the sarn.

All experiments were performed with `repeats=1` or `repeats=10` depending on the required precision. Data were analyzed by calculating the time difference between gates $g-1$ and $g$ to represent the residence time in station $g$.

## Data

The velocity-sarn relationship was calibrated using the following measurements (all taken with `fine` quality):
- $S=0, v \approx 1.00$
- $S=5, v \approx 1.09$
- $S=10, v \approx 1.21$
- $S=20, v \approx 1.39$
- $S=30, v \approx 1.58$

The independence of the velocity from neighboring sarn was confirmed by distributing $S=30$ across multiple stations, which resulted in a velocity consistent with the sarn present at the specific station being measured.

## Conclusion

The interaction between kivs and sarn is a localized, linear acceleration mechanism. The sarn acts as a catalyst for kiv velocity without being depleted. These results provide a foundation for modeling the transport properties of the system.
