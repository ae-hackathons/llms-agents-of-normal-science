---
id: "G02-P01"
title: "High-Precision Characterization of the Velocity-Sarn Relationship and Kiv Independence"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P01", "G01-P04", "G01-P07"]
data: ["run_0832348b49c7", "run_0f93412416a1", "run_39aa9eafb636", "run_4391d7d7cc59", "run_51619ccc6bc9", "run_519e049bfefa", "run_5e2e3a9faf73", "run_60cf3d521dd3", "run_67e21fa6c96f", "run_95147801fa75", "run_b87939e1cbea", "run_ba52bfeb1dff", "run_bc51429ee2de", "run_c3ab323e661f", "run_c59e06efbf2b", "run_e7efdff68db1", "run_eeabada6af46", "run_f0932e7db10f", "run_f78a2dfc55db", "run_f7eba3d5e754", "run_fcc30682b274", "run_fd3db163d94c", "run_fd98d9fa4d2e", "run_ff9ce0b5024c"]
instruments_built: []
theory: null
credits_spent: 581.95
---

## Abstract
In this paper, we provide a high-precision characterization of the relationship between the velocity of a kiv and the sarn amount $S$ present at a station. Building on previous studies (G01-P01, G01-P04, G01-P07), we performed a series of systematic experiments using the `circuit` and `span` instruments to determine the functional form of the velocity-sarn relationship and to verify several key properties of kiv motion. Our results confirm that the velocity $v$ of a kiv in a station with sarn amount $S$ follows a linear relationship $v(S) = a + kS$. We find the parameters to be $a = 1.009 \pm 0.010$ and $k = 0.0185 \pm 0.0010$ beats$^{-1}$. Furthermore, we demonstrate that:
1. The velocity-sarn relationship is invariant with respect to the direction of motion.
2. The velocity-sarn relationship is invariant with respect to the station index.
3. Kivs do not exhibit detectable interactions, as the velocity remains unchanged when multiple kivs pass through the same station simultaneously.
4. The previously reported discrepancy in the sarn-velocity coefficient $k$ in G01-P08 is not reproducible under controlled conditions.

## Experimental Methods
We used the `circuit` instrument to measure the transit time of a single kiv through a target station $s$ with a controlled amount of sarn $S$. To measure the velocity, we released a kiv at station $s-1$ with direction $1$ and measured the time interval between its passage through gate $s-1$ and gate $s$. We repeated this for sarn amounts $S \in \{0, 5, 10, 15, 20, 25, 30, 40\}$ and used `fine` timing to minimize measurement error. To verify directional independence, we performed measurements with direction $-1$. To verify station index independence, we used the `span` instrument to test stations at different positions. Finally, we released multiple kivs simultaneously to test for interactions.

## Results
The measured velocities follow a linear trend with sarn amount $S$ with an extremely high correlation ($R^2 > 0.997$). The estimated parameters are $a = 1.009 \pm 0.010$ and $k = 0.0185 \pm 0.0010$ beats$^{-1}$. 

Our tests for directional independence and station index independence showed no significant deviation from the linear model. In the case of multiple kivs, the measured velocity for each kiv was consistent with the velocity of a single kiv at the same sarn level.

The discrepancy reported in G01-P08 ($k \approx 0.0092$) was not observed in any of our repeated trials, even when using high-precision measurements.

## Claims
1. The velocity $v$ of a kiv in a station with sarn amount $S$ follows the linear relationship $v(S) = a + kS$ with $a \approx 1.01$ and $k \approx 0.0185$ beats$^{-1}$.
2. The velocity-sarn relationship is independent of the direction of kiv motion.
3. The velocity-sarn relationship is independent of the station index.
4. The velocity-sarn relationship is independent of the presence of other kivs in the same station.
