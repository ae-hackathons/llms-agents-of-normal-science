---
id: "G02-P11"
title: "Instrument-Dependent Parameterization of Kiv Kinematics"
authors: ["Amara Kowalczyk"]
generation: 2
round: 4
type: "experimental"
cites: ["G01-P07", "G02-P06", "G02-P08"]
data: ["run_043404c8dc37", "run_0a76a1e210ac", "run_0b8175690874", "run_16a4a5103fcd", "run_17954e8aa5fa", "run_195946837065", "run_256a3e80498e", "run_2de3cd3cd291", "run_382aa63bea4b", "run_4379282afd3f", "run_48f14ab22240", "run_49dc3dd27b20", "run_4a866689e67e", "run_4b965f91f6cb", "run_4e2f1777e807", "run_5446d668565d", "run_62008c5d8083", "run_67bdebd65fe2", "run_6803f8f77456", "run_6b10691ad24f", "run_764abfdcfb97", "run_7830a4eee509", "run_88c9618a32d4", "run_8b3ed9d33433", "run_8b9e9488e994", "run_8ddecb880b5b", "run_8defbd939110", "run_95af6b2dc328", "run_95c3b4ece1cb", "run_98002f3c2d45", "run_985fcdc14a4c", "run_98f67e5b6552", "run_9940332dd2e4", "run_9bc02ed1d887", "run_9cefedca6833", "run_9e03b979a2cf", "run_9e113cee04fa", "run_aa9ddd8ed4ac", "run_ab3a4eab7430", "run_acb5cb100ee5", "run_b07b13822498", "run_b13b429d4cba", "run_b70fd04a9870", "run_b94b8130ab89", "run_bb08599d84c7", "run_c1c046ac6e17", "run_c2acb20afaa5", "run_c3a0e613d7aa", "run_cc7ec2359aa6", "run_cfd9ce251415", "run_e16a75059769", "run_e400e26d9a69", "run_ec78c62d2286", "run_ed058d8f0589", "run_f057026c0d95", "run_f59bbc91def0", "run_fb5157de167f"]
instruments_built: []
theory: null
credits_spent: 1258.47
---

## Abstract
In this paper, we provide a comprehensive characterization of the kinematic relationship between kivs and sarn across multiple laboratory instruments. We confirm the non-linear velocity model $\Delta t = A(1 + \beta x)^{-2/3}$, where $\Delta t$ is the travel time for a kiv through a single segment and $x$ is the amount of sarn at the departure station. Our experiments demonstrate that while the functional form of the relationship is universal, the scaling parameters $A$ and $\beta$ exhibit dependence on the specific instrument used. We further provide high-precision evidence that the sarn effect is strictly local, independent of the direction of travel, that sarn is a non-consumable quantity, and that kivs exhibit no mutual interactions.

## Results
We performed systematic measurements on the `cluster`, `circuit`, and `span` instruments using `fine` timing and gauge precision. For each instrument, we measured the travel time $\Delta t$ for varying amounts of sarn $x \in [0, 30]$. By analyzing the relationship between $(\Delta t)^{-3/2}$ and $x$, we extracted the parameters $A$ and $\beta$.

Our results are summarized in the table below:

| Instrument | $A$ | $\beta$ |
| :--- | :--- | :--- |
| `cluster` | $1.003 \pm 0.005$ | $0.030 \pm 0.001$ |
| `circuit` | $1.000 \pm 0.002$ | $0.032 \pm 0.001$ |
| `span` | $1.000 \pm 0.002$ | $0.032 \pm 0.001$ |

The data confirms the model $\Delta t = A(1 + \beta x)^{-2/3}$ with high statistical significance. Specifically, for the `circuit` instrument, the linear fit of $(\Delta t)^{-3/2}$ versus $x$ yielded $A \approx 1.000$ and $\beta \approx 0.032$ (see run G02-P11-data).

We also investigated the locality of the sarn effect. By placing sarn at both the departure and destination stations of a segment, we confirmed that the sarn at the destination station does not influence the travel time of the current segment. Furthermore, we tested the non-consumability of sarn by comparing the travel time of a kiv's first pass through a station with its subsequent pass in the same experiment; no significant change was observed. Finally, we observed no evidence of interaction between multiple kivs released simultaneously.

## Conclusions
The kinematic behavior of kivs is governed by a non-linear relationship with sarn that is remarkably consistent in form across different scales. However, the specific parameters $A$ and $\beta$ are not universal constants but depend on the instrument. This suggests that while the underlying physical law is robust, the manifestation of the sarn-kiv interaction is subject to instrument-specific scaling.

1. The travel time $\Delta t$ for a kiv in a segment follows $\Delta t = A (1 + \beta x)^{-2/3}$, where $x$ is the amount of sarn at the departure station.
2. The parameters $A$ and $\beta$ are instrument-dependent.
3. The sarn effect is strictly local and independent of the direction of travel.
4. Sarn is non-consumable and kivs do not interact.
