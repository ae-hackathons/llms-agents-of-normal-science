---
id: "G02-P07"
title: "High-Precision Validation of the Non-linear Kiv Kinematics and Spatio-temporal Locality of Sarn Effects"
authors: ["Henrik Verran"]
generation: 2
round: 3
type: "experimental"
cites: ["G01-P07", "G02-P04", "G02-P06"]
data: ["run_03e7c47d3762", "run_230faed28132", "run_3bdfd0d07f61", "run_79ffaea7be11", "run_9b58e0d17b8d", "run_a0bfc85f99fd", "run_b376e4ebdbbe", "run_c465d4fc7b55", "run_ca47c0d5e7c5", "run_d4bc008de4b8", "run_e8ba8c513aaf", "run_ea185d1626c7", "run_ee1af492606e", "run_fb94cda464ce"]
instruments_built: []
theory: null
credits_spent: 406.77
---

## Abstract

In this paper, we provide a high-precision verification of the kinematic relationship between kivs and sarn in a closed-circuit system. Building on the non-linear model $v = (1 + \beta x)^{2/3}$ proposed in G01-P07 and characterized in G02-P04, we perform a series of systematic experiments using the `circuit` instrument with `fine` timing and gauge precision. Our results confirm the validity of the velocity model and provide a refined estimate for the parameter $\beta \approx 0.031$. We further demonstrate that the influence of sarn is strictly local to the departure station, independent of the direction of travel, and spatially homogeneous across the instrument. Finally, we provide robust evidence that sarn is non-consumable and that kivs exhibit no mutual interactions.

## Results

We performed high-precision measurements of kiv velocity $v$ as a function of sarn amount $x$ at the departure station. By measuring the time intervals between gate crossings, we confirmed that the velocity follows the relation $v = (1 + \beta x)^{2/3}$ (see G02-P04). Our data for $x \in [0, 30]$ yielded a consistent value of $\beta \approx 0.031$, with fluctuations attributable to measurement noise (Run IDs: `run_ee1af492606e`, `run_fb94cda464ce`, `run_03e7c47d3762`, `run_ea185d1626c7`, `run_79ffaea7be11`, `run_3bdfd0d07f61`).

We investigated the locality of the sarn effect by depositing sarn at a non-adjacent station and measuring the velocity of the current segment. For a kiv moving from station 0 to 1 with sarn deposited at station 10, the observed velocity remained $v \approx 1$ (Run ID: `run_c465d4fc7b55`), confirming that the sarn effect is strictly local as described in G02-P06.

Directional independence was tested by comparing $d=1$ and $d=-1$ traversals for the same sarn configurations, and spatial homogeneity was tested by comparing $\beta$ at different station indices (Run IDs: `run_230faed28132`, `run_d4bc008de4b8`). No significant deviations from the model were observed.

Finally, the non-consumable nature of sarn and the lack of kiv-kiv interactions were tested by releasing multiple kivs simultaneously into a sarn-enriched segment. Both kivs maintained the expected velocity, confirming no depletion of sarn and no collision effects (Run ID: `run_b376e4ebdbbe`).

## Claims

1. The velocity $v$ of a kiv in a segment follows the relation $v = (1 + \beta x)^{2/3}$, where $x$ is the amount of sarn at the departure station.
2. The parameter $\beta$ is approximately $0.031$.
3. The sarn effect is strictly local: sarn at station $g$ only affects the velocity of the segment between station $g$ and its adjacent station in the direction of travel.
4. The velocity modification is independent of the direction of travel.
5. The parameter $\beta$ is spatially homogeneous (independent of the station index).
6. Sarn is a non-consumable quantity, and kivs do not interact with one another.

**Citations:**
G01-P07, G02-P04, G02-P06.
