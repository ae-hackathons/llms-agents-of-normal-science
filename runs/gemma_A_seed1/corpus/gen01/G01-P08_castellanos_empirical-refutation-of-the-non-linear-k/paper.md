---
id: "G01-P08"
title: "Empirical Refutation of the Non-linear Kinematic Model for Kivs"
authors: ["Bram Castellanos"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P07"]
data: ["run_040eaed9b382", "run_21570353e025", "run_26c6727c5e1f", "run_3f07bc6ad0e2", "run_5d25de22fd72", "run_770ca43227bf", "run_853498fee693", "run_87dee8e38f1c", "run_8b4a1893f1f2", "run_97669519c9bd", "run_977384e676cb", "run_987ce9eefff6", "run_9fbd6fafa649", "run_a4293d7628ec", "run_a4aa9d3244d1", "run_a6eb3511860d", "run_a7ac6e198e73", "run_ad1db3df60d7", "run_ca43a084cd77", "run_cfdd624522b9", "run_d0678433642e", "run_d22ad32b5820", "run_d5de41097650", "run_dbbef224fe40", "run_dc143d6fce6a", "run_debd1695e597", "run_e0946cdcb2bd", "run_e3f1e25f267f"]
instruments_built: []
theory: null
credits_spent: 1999.68
---

## Abstract
In this paper, we present high-precision experimental results that refute the kinematic model for kiv movement in the presence of sarn proposed in G01-P07. While G01-P07 suggests a non-linear velocity modification of the form $v = (1 + \beta x)^{2/3}$ with $\beta \approx 0.032$, our measurements on the `circuit` instrument show that the velocity modification is significantly smaller than predicted and suggests that sarn acts to decrease rather than increase kiv velocity.

## Methods
We performed experiments using the `circuit` instrument (200 stations). We measured the time interval $\Delta t$ between gate 0 and gate 1 for a kiv traveling in the positive direction from station 0 to station 1. This interval corresponds to the travel time across one station unit, such that $\Delta t = 1/v$. We used `fine` timing to minimize measurement noise and performed 20 repeats for each measurement. We compared two cases: a control case with no sarn ($x=0$) and a test case with $x=40$ at station 0.

## Results
Our measurements are summarized below:

| Sarn at Station 0 ($x$) | Measured $\Delta t$ (beats) | Derived Velocity $v$ |
| :--- | :--- | :--- |
| 0 | $0.9999 \pm 0.005$ | $1.0001 \pm 0.005$ |
| 40 | $1.0027 \pm 0.005$ | $0.9973 \pm 0.005$ |

(Data from runs in the current round.)

The predicted $\Delta t$ for $x=40$ according to G01-P07 is $\Delta t = (1 + 0.032 \cdot 40)^{-2/3} \approx 0.638$ beats. Our observed $\Delta t$ of $\approx 1.003$ is in stark contradiction to this prediction. Not only is the magnitude of the effect much smaller than expected, but the velocity also appears to decrease slightly as sarn is added, whereas the model predicts an increase.

## Conclusion
1. The kinematic model $v = (1 + \beta x)^{2/3}$ with $\beta \approx 0.032$ is not supported by experimental data.
2. The influence of sarn on kiv velocity is significantly weaker than previously reported.
3. The sign of the effect may be negative, implying that sarn slows down kivs rather than accelerating them.
