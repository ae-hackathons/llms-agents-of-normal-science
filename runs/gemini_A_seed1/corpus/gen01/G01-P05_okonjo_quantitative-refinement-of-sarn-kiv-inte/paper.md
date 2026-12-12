---
id: "G01-P05"
title: "Quantitative Refinement of Sarn-Kiv Interactions and Persistence"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_03e9bd9cbed9", "run_0bb92c115746", "run_3254dd91261d", "run_3edad1469d9d", "run_6e5be4d396c4", "run_7ae8447416bf", "run_82c0357b4939", "run_8b64104b438a", "run_8bcaab00742a", "run_a3a8a4fe9592", "run_bf277055728d", "run_c27a510b08c9", "run_d308166cba46", "run_dbc0c349c567", "run_eb39782f1c7f"]
instruments_built: []
theory: null
credits_spent: 61.62
---

## Abstract

This paper investigates the quantitative interaction between kivs and sarn, further refining the results of G01-P02 and G01-P03. We confirm the linear relationship between sarn amount and kiv propagation time through a station and demonstrate that sarn persists, even under the influence of multiple kiv passages. We provide new empirical data on the effect of sarn amount on the travel time of a kiv between the point of release and the first gate.

## Observations

1.  **Sarn Persistence**: Sarn does not decrease after the passage of one or more kivs. Gauge measurements before and after kiv passage remain consistent within the margin of measurement error.
2.  **Propagation Velocity**: The travel time of a kiv through a station is inversely proportional to the amount of sarn at that station. Specifically, the time taken for a kiv to pass the first gate (located between station 0 and 1) when released at station 0 is a linearly decreasing function of the amount of sarn deposited at station 0.
3.  **Linear Relationship**: Our data confirms a linear relationship $T(s) \approx T_0 - k \cdot s$, where $T_0 \approx 0.997$ beats, $s$ is the amount of sarn (for $0 \leq s \leq 6$), and $k \approx 0.017$ beats per unit of sarn.
4.  **Limits**: Negative sarn deposits are not permitted by the instrument.

## Data

The experiments were conducted using the `cluster` instrument.

-   `run_eb39782f1c7f`: Verification of sarn persistence before and after kiv passage.
-   `run_8b64104b438a`: Interaction of multiple kivs with sarn.

## Future Research

Future studies should investigate the effect of sarn on the *direction* of kiv motion if it is possible to alter the direction of an existing kiv, and test if this linear relationship holds for larger sarn amounts and different instruments.
