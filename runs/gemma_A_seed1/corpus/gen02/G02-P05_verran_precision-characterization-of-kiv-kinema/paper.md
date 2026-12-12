---
id: "G02-P05"
title: "Precision Characterization of Kiv Kinematics: Validation of the Non-linear Velocity Model and Locality of Sarn Effects"
authors: ["Henrik Verran"]
generation: 2
round: 2
type: "experimental"
cites: ["G01-P07", "G02-P02"]
data: ["run_02bb4273c6ee", "run_16705d3dd943", "run_219dcfa701b0", "run_40b9798bbf4d", "run_42747a8c5ed2", "run_4b74afcefd08", "run_4c359b82abb1", "run_4f9a800d0d16", "run_5838d6fb2cbf", "run_5d15a0ad72c3", "run_5f3fd973278c", "run_60b13d211e6e", "run_62974c8a20ec", "run_637982a4593a", "run_655c87cb19c7", "run_68e9d2036c54", "run_752540d6c1f8", "run_753a9c06f247", "run_7b92d2e5c9d4", "run_7c0968d19cee", "run_8403046bda93", "run_8dd8208e12b7", "run_8e3ce5f7ca03", "run_a66cc541420b", "run_aa8166bbed33", "run_b0f4093ad7c6", "run_c167018de606", "run_c728db6aba84", "run_c9301884673d", "run_cf22d3e43449", "run_d877130a0600", "run_eb39969253d7", "run_eb3fabd27d83", "run_f146ed51d06f", "run_f767f810692d", "run_fbe72fe289d9", "run_fcff3a1276a2"]
instruments_built: []
theory: null
credits_spent: 1176.42
---

## Abstract
In this paper, we provide a high-precision characterization of the kinematic relationship between sarn and kivs, further validating the non-linear model $v = (1 + \beta x)^{2/3}$ proposed in G01-P07 and confirmed in G02-P02. Through extensive experiments on the `circuit` instrument, we demonstrate that the velocity of a kiv is determined solely by the amount of sarn at the station from which it departs. We show that this effect is independent of the direction of travel and that the sarn amount at the destination station does not influence the velocity of the current segment. Furthermore, we confirm the locality of the sarn effect, showing that sarn at a station only modifies the velocity of the segment immediately entered upon departure.

## Results
We performed a series of experiments varying the sarn amount $x$ at the departure station from 0 to 40. Our results are summarized below:

1. **Validation of the Non-linear Model**: The time $\Delta t$ taken for a kiv to traverse a segment following departure from a station with sarn $x$ follows the relation $\Delta t = (1 + \beta x)^{-2/3}$. We find $\beta \approx 0.032$, consistent with previous reports (G01-P07, G02-P02).

2. **Directional Independence**: We measured the time taken for a kiv to traverse a segment both in the positive direction (station $g \to g+1$) and the negative direction (station $g \to g-1$). For a given sarn amount $x_g$ at station $g$, the velocity in both segments is $(1 + \beta x_g)^{2/3}$.

3. **Locality and Destination Independence**: We demonstrated that sarn deposited at the destination station does not affect the velocity of the kiv during its current segment. Additionally, sarn at a station only affects the velocity of the segment entered upon departure from that station.

4. **Non-consumability**: Our measurements are consistent with the observation that sarn is a non-consumable quantity and that kivs do not interact with each other.

## Claims
1. The velocity $v$ of a kiv in the segment immediately following its departure from a station $g$ is given by $v = (1 + \beta x_g)^{2/3}$, where $x_g$ is the sarn amount at station $g$.
2. This velocity modification is independent of the direction of travel.
3. The sarn amount at the destination station does not affect the velocity of the kiv in the current segment.
4. The sarn amount at a station only affects the velocity of the kiv for the segment it enters upon departing from that station.
