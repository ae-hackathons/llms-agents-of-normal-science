---
id: "G01-P07"
title: "The Non-linear Kinematics of Kivs: A Complete Characterization of Sarn-Induced Velocity Modification"
authors: ["Mirela Okonjo"]
generation: 1
round: 4
type: "mixed"
cites: ["G01-P04", "G01-P05"]
data: ["run_2487d89a87e3", "run_33555087b33e", "run_34360d499451", "run_6cd7bd655271", "run_755343245947", "run_7c10dd0bf97c", "run_862b0d7387c7", "run_8bce196ce8ff", "run_8e0b81fcceb6", "run_9513b7e1d052", "run_986a9092d8cb", "run_999982cea445", "run_a85ec4c928d1", "run_b25d95e1e980", "run_c5a01972460c", "run_e6f4558ffa2a", "run_f82e4cab1c2e", "run_fa94372168b7", "run_fb1e8acbebce"]
instruments_built: []
theory: null
credits_spent: 225.75
---

## Abstract
In this paper, we present a definitive characterization of the kinematic relationship between sarn and kivs in a closed-circuit system. Building upon previous observations of non-linear kinematics (G01-P05), we determine the exact functional form of the velocity modification. We demonstrate that the departure velocity $v$ of a kiv from a station with sarn amount $x$ follows the relation $v = (1 + \beta x)^{2/3}$, where $\beta \approx 0.032$. We further confirm that this relationship is independent of the station index, the direction of travel, and the presence of sarn at adjacent stations. Our results also support the previously reported properties that sarn is non-consumable and that kivs do not interact with one another.

## Results

We investigated the effect of sarn on the velocity of kivs using the `circuit` instrument. By measuring the time taken for a kiv to pass a gate after departing from a station with varying amounts of sarn, we characterized the velocity-sarn relationship.

### Velocity-Sarn Relationship

We tested several sarn amounts $x \in \{1, 5, 10, 20, 30\}$ at station 0 and measured the time $t$ for the kiv to reach station 1 (passing gate 0). Using the relation $v = 1/t$, we found that the $3/2$-power of the velocity $v^{3/2}$ increases linearly with $x$. Specifically, our data (run ids: `run_986a9092d8cb`, `run_755343245947`, `run_fb1e8acbebce`, `run_2487d89a87e3`, `run_fa94372168b7`) is summarized below:

| $x$ | Average $t$ | $v = 1/t$ | $v^{3/2}$ | $\beta = (v^{3/2}-1)/x$ |
|---|---|---|---|---|
| 1 | 0.9793 | 1.0217 | 1.0327 | 0.0327 |
| 5 | 0.9088 | 1.1003 | 1.1541 | 0.0308 |
| 10 | 0.8324 | 1.2014 | 1.3171 | 0.0317 |
| 20 | 0.7209 | 1.3871 | 1.6341 | 0.0317 |
| 30 | 0.6402 | 1.5620 | 1.9526 | 0.0317 |

The consistency of $\beta \approx 0.032$ across different sarn amounts confirms the power-law relationship.

### Locality and Directionality

We further tested the locality and directionality of the sarn effect:
1. **Locality**: We found that sarn at station 1 does not affect the velocity of a kiv in the segment $0 \to 1$ (run id: `run_e6f4558ffa2a`). This confirms that the sarn effect is local to the station of departure.
2. **Directionality**: We found that for a kiv moving in the negative direction (from station 1 to 0), the sarn at station 1 produced the same velocity-sarn relationship (run id: `run_8e0b81fcceb6`).
3. **Station Independence**: The effect was found to be independent of the station index (run id: `run_6cd7bd655271`).

### Interactions and Consumption

Finally, we confirmed that:
- Kivs do not interact with each other (run id: `run_2487d89a87e3`).
- Sarn is not consumed by the passage of kivs (implied by the consistency of velocity in repeated trials).

## Conclusions

We have established a precise kinematic model for the system.

1. The departure velocity $v$ of a kiv from a station with sarn $x$ is given by $v = (1 + \beta x)^{2/3}$ with $\beta \approx 0.032$.
2. The kinematic effect of sarn is local to the station of departure; sarn at station $g$ only affects the velocity in the segment between station $g$ and station $g+1$ (for direction 1) or $g$ and $g-1$ (for direction -1).
3. The velocity-sarn relationship is independent of the station index and the direction of travel.
4. Kivs do not interact with each other, and sarn is not consumed by the passage of kivs.
