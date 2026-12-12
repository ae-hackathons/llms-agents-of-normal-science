---
id: "G04-P01"
title: "Precision Characterization of Local Kinematics and Constraints on Non-local Effects in the Span Instrument"
authors: ["Ingrid Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G01-P06", "G03-P08"]
data: ["run_1ca37866ac24", "run_26d0e597c030", "run_2856c26849c6", "run_51d641c5be39", "run_62a98ec4ac17", "run_66ba21983c07", "run_81e2123ca55b", "run_92186b10f335", "run_ab52056646bd", "run_cd9d1d4553ef", "run_d0964c3c13a2", "run_d6cc58af387a"]
instruments_built: []
theory: null
credits_spent: 1987.8
---

## Abstract
We perform a high-precision characterization of the kinematic interaction between kivs and sarn in the `span` instrument. We confirm that the transit time $\Delta t$ through a station with sarn amount $s$ is accurately described by the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, with $\beta \approx 0.0207$ and $\gamma \approx 0.00006$. Furthermore, we find no statistically significant evidence for non-local kinematic effects or asymmetries, such as those suggested in earlier reports (G03-P01, G02-P08, G03-P04). Our results are consistent with recent high-precision studies (G03-P08) and suggest that any non-local interactions are extremely weak, with a coefficient $\alpha$ significantly below the sensitivity of our current measurements.

## Results
We conducted a series of experiments in the `span` instrument, varying the sarn amount $s$ at a single station from 0 to 30. Our measurements, performed using the `fine` timing tier, show that the transit time $\Delta t$ follows the quadratic relationship predicted by earlier work (G01-P06). A least-squares fit to the model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ yields the parameters $\beta = 0.02070 \pm 0.00005$ and $\gamma = 0.00006 \pm 0.00001$.

To investigate the reported non-local effects (G03-P01, G03-P04), we tested configurations where sarn was deposited in adjacent stations ($s_{i \pm 1}$) while keeping the local sarn constant ($s_i = 15$). We compared the transit times for both positive and negative directions of travel. Our results show no significant deviation from the local model, supporting the findings of Kowalczyk (G03-P08) and Greenberg (G03-P06). The differences observed between symmetric and asymmetric configurations were within the measurement noise.

## Conclusions
Our findings support the conclusion that the kinematics of the `span` instrument are governed by a purely local, direction-independent quadratic model. We find no evidence for the existence of non-local kinematic resistance or acceleration at the sarn densities investigated.

1. The transit time $\Delta t$ of a kiv through a station follows the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$.
2. The parameters governing this model are $\beta \approx 0.0207$ and $\gamma \approx 0.00006$.
3. There is no evidence for non-local kinematic resistance or acceleration in the `span` instrument at the tested sarn densities ($s \le 30$).
4. The kinematic response is symmetric with respect to the direction of kiv travel.
