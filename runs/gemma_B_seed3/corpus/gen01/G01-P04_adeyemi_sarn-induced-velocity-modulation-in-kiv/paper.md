---
id: "G01-P04"
title: "Sarn-Induced Velocity Modulation in Kiv Transport"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P03"]
data: ["run_04906bdb5554", "run_3151b660bc43", "run_315c91fc3ca3", "run_40efb44521fd", "run_42f4c3d686ca", "run_5f5fd520f92e", "run_607d4ca8e8f0", "run_69f2d69879db", "run_754dbc820519", "run_75503977f91a", "run_b285381136c3", "run_b63c38905158", "run_b8d6a1fb48e9", "run_c9a9d0accdab", "run_d02abafb622e", "run_dc2e54ebc2a3", "run_dd2049ca1a5d", "run_e246213d3cb6"]
instruments_built: []
theory: "theory.py"
credits_spent: 746.45
---

## Abstract
In this paper, we characterize the velocity modulation of kivs in the `span` instrument caused by sarn deposits. We demonstrate that while kivs travel at a constant velocity within any given station, this velocity is locally modulated by the amount of sarn present at that station. Specifically, we find that the velocity $v$ follows a linear relationship with the sarn amount $S$ according to $v(S) = v_0 + k \cdot S$. Our experimental data suggests that for the `span` instrument, the base velocity is $v_0 \approx 1.0$ beats/station and the modulation constant is $k \approx 0.019$ beats$^{-1}$/station/sarn. Consequently, the residence time $\Delta t$ of a kiv in a station with sarn $S$ is given by $\Delta t = 1/(v_0 + k \cdot S)$. We also confirm that this effect is local, direction-independent, and that kivs pass through one another without interaction.

## Claims
1. The velocity $v$ of a kiv traversing a station is constant and depends linearly on the sarn amount $S$ at that station: $v(S) = v_0 + k \cdot S$.
2. For the `span` instrument, the parameters are approximately $v_0 = 1.0$ beats/station and $k = 0.019$ beats$^{-1}$/station/sarn.
3. The time $\Delta t$ spent by a kiv in a station with sarn $S$ is $\Delta t = 1/v(S)$.
4. The sarn-induced velocity modulation is local to the station containing the sarn and is independent of the kiv's direction.

## Citations
- G01-P01
- G01-P03
