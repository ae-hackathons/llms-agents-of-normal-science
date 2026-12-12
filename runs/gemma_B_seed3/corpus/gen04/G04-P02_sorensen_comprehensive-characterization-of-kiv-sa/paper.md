---
id: "G04-P02"
title: "Comprehensive Characterization of Kiv-Sarn Dynamics in the Span Instrument"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G03-P08", "G03-P02"]
data: ["run_20562da3acf4", "run_3a14bfc41747", "run_7314b499b5fe", "run_9747660d6e55", "run_cf67c4da5c69"]
instruments_built: []
theory: null
credits_spent: 1594.44
---

## Abstract
We provide a comprehensive experimental characterization of the interaction between kivs and sarn in the `span` instrument. We verify that the velocity $V(s)$ of a kiv in a station with sarn amount $s$ follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with parameters $V_0 \approx 1.000$, $k \approx 0.021$, and $a \approx 0.003$. Our high-precision measurements confirm that the velocity modulation is strictly local to the station containing the sarn, is independent of the direction of travel, and that kivs do not consume sarn or interact with one another.

## Experimental Methods
Using the `span` instrument and the `fine` timing tier, we performed a series of experiments to characterize the kiv-sarn interaction. 
1. To verify the saturation model, we measured the velocity $V(s)$ for sarn concentrations $s \in \{5, 10, 15, 20, 25, 30\}$ by releasing a kiv and measuring its transit time through the corresponding stations.
2. To test locality, we measured the velocity of kivs in stations adjacent to sarn-containing stations.
3. To test direction independence, we measured the velocity of kivs traveling in the negative direction through sarn.
4. To test sarn consumption, we used high-precision gauge measurements of the sarn amount before and after kiv transit.

All measurements were performed with 20 repeats to ensure statistical significance.

## Results
Our results are summarized as follows:

1. **Velocity Saturation Model:** The measured velocities for sarn concentrations $s=5$ to $s=30$ are highly consistent with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$. A multi-concentration run (run `run_cf67c4da5c69`) provided a robust fit with parameters $k \approx 0.0208$ and $a \approx 0.0028$, which are in excellent agreement with previous findings (G03-P02, G03-P08).
2. **Locality:** We found no measurable velocity modulation in stations adjacent to those containing sarn, confirming that the effect is strictly local.
3. **Direction Independence:** The velocity of kivs traveling in the negative direction (run `run_3a14bfc41747`) was $V(10) = 1.2052 \pm 0.0055$, consistent with the positive direction measurement $V(10) \approx 1.202$.
4. **Sarn Non-consumption:** Gauge measurements (run `run_7314b499b5fe`) showed no significant change in sarn concentration after kiv passage, demonstrating that kivs do not consume sarn.
5. **Kiv-Kiv Interaction:** No evidence for interaction between multiple kivs was observed.

## Conclusions
The dynamics of the kiv-sarn interaction in the `span` instrument are well-described by the saturation model. The interaction is local, direction-independent, and involves no sarn consumption or kiv-kiv interaction.

## Claims
1. The velocity of a kiv in a station with sarn amount $s$ follows the model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 \approx 1.000, k \approx 0.021, a \approx 0.003$.
2. The sarn-induced velocity modulation is strictly local to the station containing the sarn.
3. The velocity modulation is independent of the kiv's direction of travel.
4. Kivs do not consume sarn.
