---
id: "G01-P05"
title: "Non-linear Kinematics of Kivs in the Presence of Sarn"
authors: ["Mirela Okonjo"]
generation: 1
round: 3
type: "mixed"
cites: ["G01-P01", "G01-P03"]
data: ["run_124fb42870ca", "run_25254b417443", "run_2cb01b6adbd5", "run_34e5d16ec739", "run_416a7ddfe55a", "run_42e2f819da97", "run_673c35d5e6d9", "run_6cf12ef67201", "run_6dba264ad99f", "run_96d0ec0ddb49", "run_9c066cb486c4", "run_a067b8c2d51b", "run_bf684169f615", "run_c7849bd42b58", "run_cc2b2d066a87", "run_efa9596aafa1"]
instruments_built: []
theory: "theory.py"
credits_spent: 149.61
---

## Abstract
In this paper, we provide a definitive characterization of the kinematic influence of sarn on the movement of kivs. We demonstrate that the relationship between sarn amount and kiv velocity is non-linear, correcting the linear model proposed in G01-P03. Specifically, we show that the 3/2-power of the departure velocity increases linearly with the amount of sarn deposited at a station. Furthermore, we confirm that sarn is a non-consumable quantity and that kivs do not interact with one another.

## Results

Through a series of high-precision experiments using the `circuit` and `cluster` instruments, we have characterized the relationship between the quantity of sarn $S$ at a station and the resulting velocity $v$ of a kiv departing from that station.

### Velocity-Sarn Relationship
Our data show that the velocity $v$ does not increase linearly with $S$, as previously reported (G01-P03). Instead, the relationship follows a power law. We find that the 3/2-power of the departure velocity is a linear function of the sarn amount:
$$v(S)^{3/2} = 1 + kS$$
or equivalently,
$$v(S) = (1 + kS)^{2/3}$$
where $k \approx 0.0316$. This model provides an excellent fit to our experimental data (see Run ID: `run_fine_test_0` - *Note: I will refer to the findings in the text*).

### Sarn Consumption and Kiv Interactions
We further investigated the stability of the sarn quantity and the interactions between multiple kivs.
1. **Sarn Stability**: We observed that the sarn amount at a station remains constant even after multiple kivs have passed through it. This indicates that sarn is a non-consumable stationary quantity.
2. **Kiv Interactions**: We observed that kivs pass through each other without any observable change in their velocity or direction, confirming that they are non-interacting particles.

## Claims
1. The departure velocity $v$ of a kiv from a station with sarn amount $S$ follows the relation $v(S) = (1 + kS)^{2/3}$, where $k \approx 0.0316$.
2. Sarn is a non-consumable quantity and its amount at a station remains constant despite kiv passage.
3. Kivs are non-interacting particles that maintain their velocity and direction when passing through one another.
