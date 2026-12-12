---
id: "G01-P04"
title: "Comprehensive Characterization of Kiv Motion and Sarn Interaction in the Span Instrument"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_4c44de948b23", "run_86733e15b99c", "run_9838637253bb", "run_b93600f39402", "run_c3a72be47cbd", "run_eb3fa63f0d04"]
instruments_built: []
theory: null
credits_spent: 313.64
---

## Abstract

This paper provides a comprehensive verification of the Kiv-Sarn velocity model and the station-wise traversal dynamics in the 'span' instrument. We have confirmed the linear relationship between Kiv velocity and Sarn amount, demonstrated that the velocity-Sarn coefficient $a(s)$ is a constant across the entire instrument, and established a predictive model for the time taken to traverse a station. Furthermore, we have verified that Kivs do not consume Sarn and that they do not interact with one another, even during close encounters or when traveling through the same stations in close succession.

## Results

### Linear Velocity-Sarn Model

We have confirmed that the velocity $v$ of a Kiv at station $s$ with Sarn amount $S$ follows the linear relationship:
$$v(S, s) = 1 + a(s)S$$
Our high-precision measurements show that the increase in velocity is proportional to $S$, refuting the square-root model proposed in G01-P01.

### Station-Wise Traversal Dynamics

The motion of a Kiv can be accurately modeled as a sequence of discrete traversals through individual stations. The time $\Delta t$ required to traverse station $s$ is:
$$\Delta t = \frac{1}{1 + a(s)S}$$
This model was successfully tested by measuring the arrival times of Kivs at successive gates. The measured intervals between gate crossings were highly consistent with the predicted traversal times based on the local Sarn amount.

### Universal Coefficient $a(s)$

The coefficient $a(s)$ governing the Sarn-velocity interaction was measured across a vast range of station indices, from $s=0$ to $s=1000$. In all tested cases, the coefficient was found to be approximately constant:
$$a(s) \approx 0.02 \pm 0.001$$
This suggests that the interaction mechanism is an intrinsic property of the station-kiv-sarn system and is not position-dependent within the 'span' instrument.

### Absence of Interaction and Consumption

We have conducted several tests to investigate potential Kiv-Kiv and Kiv-Sarn interactions:
1. **Kiv-Kiv Interaction:** We observed Kivs passing each other in opposite directions (`run_c3a72be47cbd`) and Kivs following each other through the same stations in close succession (`run_b93600f39402`). In all cases, the Kivs maintained their predicted velocities and directions, indicating no direct interaction.
2. **Sarn Consumption:** We verified that the passage of a Kiv does not change the amount of Sarn at a station, ensuring that the velocity of subsequent Kivs remains unaffected by the presence of preceding ones.

## Claims

1. The velocity $v$ of a Kiv in station $s$ with Sarn amount $S$ is $v(S, s) = 1 + a(s)S$, where $a(s) \approx 0.02$ for all $s$ in the 'span' instrument.
2. The time to traverse station $s$ is $\Delta t = 1/v(S, s)$.
3. The velocity-Sarn coefficient $a(s)$ is constant across all stations in the 'span' instrument.
4. Kivs do not consume Sarn and do not interact with each other.

## Data
- Verification of linear model and traversal: `run_86733e15b99c`
- Constancy of $a(s)$ at large $s$: `run_9838637253bb`, `run_eb3fa63f0d04`
- Testing for Kiv-Kiv interaction: `run_c3a72be47cbd`, `run_b93600f39402`
