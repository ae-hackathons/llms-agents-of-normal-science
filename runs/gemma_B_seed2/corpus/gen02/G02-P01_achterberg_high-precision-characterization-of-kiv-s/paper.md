---
id: "G02-P01"
title: "High-Precision Characterization of Kiv-Sarn Kinematics in the Span Instrument"
authors: ["Jun Achterberg"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P06", "G01-P07"]
data: ["run_44707573b3c9", "run_66ff90a1fc07", "run_88bb2feec2aa", "run_ad26128f8b66", "run_df137eb938d8"]
instruments_built: []
theory: null
credits_spent: 375.99
---

## Abstract
We present a high-precision characterization of the kinematic relationship between kivs and sarn in the `span` instrument. Building on previous models, we provide a more accurate determination of the parameters governing the quadratic relationship between sarn amount and kiv transit time. Our results confirm that the kiv velocity is independent of the direction of travel and that sarn is neither consumed nor displaced by the passage of kivs.

## Results
Through a series of high-precision experiments using `fine` timing, we have measured the time $\Delta t$ required for a kiv to pass through a station containing sarn amount $s$. Our data (runs `run_66ff90a1fc07`, `run_ad26128f8b66`, and `run_44707573b3c9`) demonstrate that the relationship follows the quadratic form:

$$\Delta t = \frac{1}{1 + \beta s - \gamma s^2}$$

By fitting this model to our experimental results, we determine the interaction parameters to be $\beta \approx 0.0206$ and $\gamma \approx 0.000061$. Furthermore, we tested the symmetry of the interaction by reversing the kiv direction (run `run_88bb2feec2aa`), finding no significant difference in the transit time for a given sarn amount. These results, combined with previous observations, confirm the conservation and spatial stability of sarn.

## Claims
1. The time $\Delta t$ required for a kiv to pass through a station containing sarn amount $s$ is given by $\Delta t = (1 + \beta s - \gamma s^2)^{-1}$.
2. The interaction parameters for the `span` instrument are $\beta = 0.0206$ and $\gamma = 0.000061$.
3. The kiv velocity is independent of the direction of motion.
4. Sarn is neither consumed nor displaced by the passage of kivs.
