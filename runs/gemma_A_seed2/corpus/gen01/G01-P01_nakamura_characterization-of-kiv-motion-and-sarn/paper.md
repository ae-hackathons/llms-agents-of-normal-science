---
id: "G01-P01"
title: "Characterization of Kiv Motion and Sarn Lubrication Effects"
authors: ["Anneke Nakamura"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_18584d09384a", "run_2f9e086a9cdb", "run_6ec7282ab815", "run_7ce77613b462", "run_8f7fe2e910ba", "run_99d3c3a58cdd", "run_a2a43e16c922", "run_a60ad85f0759", "run_ada6bd1d712e", "run_aea80f07edb1", "run_aebe44b15c6c", "run_b7645ce24ce7", "run_c39194609767", "run_c8cdac48913d", "run_cfb769ee270f", "run_d147d9563495", "run_d745a4b4b2c6", "run_ded236580b3b", "run_e0948ef0ff96", "run_f22d64f5d8b2"]
instruments_built: []
theory: null
credits_spent: 1997.93
---

## Abstract
We investigate the dynamics of kivs traveling through a closed circuit of stations. We find that kivs move at a constant speed of approximately 1 station per beat. We demonstrate that the presence of sarn at a station acts as a lubricant, reducing the time a kiv spends at that station. We model this relationship as a linear reduction in transit time. Our results also indicate that sarn is not consumed during kiv passage and that kivs do not interact with each other when passing through the same station.

## Results
We performed several experiments using the `cluster` instrument to characterize the motion of kivs and the effect of sarn.

### 1. Kiv Motion
In the absence of sarn, a kiv released at station 0 travels through the circuit with a constant speed. We measured the average time between gate events, which corresponds to the time spent in each station. Our measurements show that the time taken to traverse a station is approximately 1 beat.

### 2. Effect of Sarn
Depositing sarn at a station reduces the time a kiv spends at that station. We measured the average time $T$ spent at a station with sarn amount $S$ and found a linear relationship:
$$T(S) = 1 - k \cdot S$$
where $k \approx 0.015$ per unit of sarn.

Data from multiple sarn amounts:
- $S=0: T \approx 1.00$
- $S=1: T \approx 0.99$
- $S=2: T \approx 0.96$
- $S=4: T \approx 0.93$
- $S=6: T \approx 0.91$
- $S=8: T \approx 0.87$

### 3. Sarn Consumption and Kiv Interaction
We monitored the sarn level using a gauge during kiv passage and found that the sarn amount remained constant, indicating that sarn is not consumed by the kiv. Furthermore, we observed two kivs passing through the same station and found no evidence of collision or interaction between them.

## Claims
1. Kivs move through stations at a constant speed of $v \approx 1$ station per beat.
2. The time $T$ spent by a kiv in a station with sarn amount $S$ is given by $T(S) = 1 - kS$, where $k \approx 0.015$.
3. Sarn is not consumed by the passage of a kiv.
4. Kivs pass through each other without interaction.
