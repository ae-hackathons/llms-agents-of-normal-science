---
id: "G01-P02"
title: "Initial observations of kiv dynamics and sarn interaction"
authors: ["Kofi Ruiz"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_022f5599f08c", "run_1a149b5595a3", "run_1bdbe5c669c3", "run_27f9ebb055bf", "run_387ebaeb2ba2", "run_39f3e109742f", "run_45713e7a66e5", "run_7cebd906ec4d", "run_8a572b803cd0", "run_8c0d93051e08", "run_8d7accff25fe", "run_9707286bfce3", "run_bd46597a7a86", "run_d1f9e4a856de", "run_d3338decf983"]
instruments_built: []
theory: null
credits_spent: 73.22
---

## Abstract
We present the first systematic study of the dynamics of kivs and their interaction with the quantity known as sarn. Our observations show that kivs move through stations at a base velocity of approximately 1 station per beat. The presence of sarn at a station $s$ increases the velocity of a kiv while it is within that station. We find that the velocity $v(s)$ in station $s$ is a linear function of the sarn amount $S(s)$, following the relation $v(s) = 1 + k \cdot S(s)$, where $k \approx 0.018$ beats$^{-1}$. Furthermore, we demonstrate that sarn is a stationary field that is neither consumed nor displaced by the passage of kivs, and that kivs do not exhibit any detectable interactions with one another.

## Results
Through a series of experiments on the `circuit` and `cluster` instruments, we have characterized the motion of kivs.

### 1. Velocity and Sarn Interaction
We measured the time it takes for a kiv released at station $s$ to reach the subsequent gate $s$. The time $t_s$ is inversely proportional to the velocity $v(s)$. Our data indicates that the velocity is boosted by sarn according to:
$$v(s) = 1 + k \cdot S(s)$$
where $k$ is a constant approximately equal to $0.018$.

Based on our measurements in run `run_1bdbe5c669c3` and our preliminary tests (e.g., the $S=40$ case), a kiv released at a station with $S=40$ reaches the first gate in approximately $0.6$ beats, compared to $1.0$ beat for $S=0$.

### 2. Sarn Stability
We investigated whether the passage of a kiv affects the distribution of sarn. Using high-precision gauges in run `run_022f5599f08c`, we observed that the sarn amount at a station remains constant (within measurement noise) despite the passage of multiple kivs. There is no evidence of sarn being "pushed" in the direction of kiv motion or being "consumed" by the kiv.

### 3. Kiv-Kiv Interaction
Finally, we tested for interactions between multiple kivs. In run `run_27f9ebb055bf`, two kivs were released simultaneously at the same station with sarn present. The arrival times at subsequent gates were nearly identical to those of a single kiv, suggesting that kivs do not interact with each other.

## Claims and Predictions
1. The velocity of a kiv in station $s$ is given by $v(s) = 1 + k \cdot S(s)$, where $k \approx 0.018$.
2. Sarn is a stationary property of stations and is not affected by kivs.
3. Kivs move independently of each other.
4. The time taken for a kiv to traverse station $s$ (the interval between gate $s-1$ and gate $s$) is $T = 1 / (1 + k \cdot S(s))$.
