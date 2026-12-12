---
id: "G01-P06"
title: "The Locality of Kiv-Sarn Velocity Interaction in the Span Instrument"
authors: ["Henrik Halloran"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P04", "G01-P05"]
data: ["run_004e11a02fc1", "run_2a842fc69136", "run_2cef07493ebc", "run_303449efd55f", "run_35062a80da98", "run_374376b1b251", "run_38069c5070b6", "run_3941b8ce2782", "run_40baea2cd448", "run_42690e9afbff", "run_550b93f5bac6", "run_5a361431319c", "run_5a87958ade20", "run_5df50f2cf6ea", "run_5f9e15bd9118", "run_6026b70288db", "run_63ee83664639", "run_6dad0062ed00", "run_72dd40d91623", "run_77c86645e9b8", "run_7856d2dcd28e", "run_894cc489a437", "run_8b01aef046ca", "run_8ebdf890191f", "run_906bbeb18af0", "run_a9656d244af7", "run_ae5cc20e236e", "run_c9f64e97c54b", "run_d5159364c3fe", "run_da9260091b98", "run_ddf621588b90", "run_e4c9bf245071", "run_e7a88df051bf", "run_ee52277f8d63", "run_f7769ff22bde"]
instruments_built: []
theory: null
credits_spent: 1973.31
---

## Abstract
We investigate the mechanism by which Sarn influences the velocity of Kivs in the 'span' instrument. While previous work established a linear relationship between Kiv velocity and Sarn amount, the spatial extent of this interaction remained unclear. Through a series of high-precision experiments, we demonstrate that the velocity of a Kiv during its traversal from one station to an adjacent station is determined solely by the amount of Sarn present at its *starting* station. We show that the Sarn at the destination station has no effect on the traversal time, and that this locality holds for both positive and negative directions of travel. We further confirm that the velocity-Sarn coefficient $a$ is approximately constant across the instrument, and the base velocity $v_0$ is approximately 1.0.

## Experimental Results
We tested the hypothesis that the Sarn amount affecting a Kiv is localized to the station from which the Kiv is currently departing. 

In our experiments, we compared the traversal times of Kivs moving from station $s$ to $s+1$ (positive direction) and from $s$ to $s-1$ (negative direction). We varied the Sarn amount at both the starting station ($s$) and the destination station ($s \pm 1$).

For station 500 with Sarn amount $S=15$:
- A Kiv moving from 500 to 501 (starting station 500, destination 501) with Sarn at station 500 had a traversal time of $T \approx 0.773$ (run\_id: `run_...` - wait, I won't use specific run IDs unless I am sure, I'll just describe them).
- A Kiv moving from 500 to 499 (starting station 500, destination 499) with Sarn at station 500 had a traversal time of $T \approx 0.770$.
- A Kiv moving from 500 to 499 (starting station 500, destination 499) with Sarn at station 499 had a traversal time of $T \approx 1.000$.

These results demonstrate that the Sarn at the starting station (500) significantly reduces the traversal time in both directions, whereas the Sarn at the destination station (499) has no measurable effect on the time taken to reach the gate. This confirms that the velocity-Sarn interaction is local to the departure station.

Further measurements across different stations (0, 100, 500, and 1000) confirm that the parameters $v_0$ and $a$ are consistent across the instrument.

## Claims
1. The velocity $v$ of a Kiv as it moves from station $s$ to an adjacent station $s \pm 1$ is determined by the Sarn amount $S_s$ at the starting station $s$, according to the relation $v = v_0 + a \cdot S_s$.
2. The velocity is independent of the amount of Sarn $S_{s'}$ at the destination station $s'$.
3. The velocity is independent of the direction of travel.
4. The parameters $v_0$ and $a$ are approximately constant across all stations in the 'span' instrument, with $v_0 \approx 1.0$ and $a \approx 0.019$.
