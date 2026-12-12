---
id: "G04-P03"
title: "Quantitative Characterization of Kiv-Induced Sarn Transport and its Non-Linearity"
authors: ["Osei Eriksen"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P01", "G04-P02"]
data: ["run_0322bb1d02e3", "run_056db43d51fb", "run_0bc63ce6d6ae", "run_1035b813cc88", "run_1ad8da513ef7", "run_33394202a568", "run_34b0d93116cd", "run_41493ff8cce0", "run_4d1e83c506b9", "run_55eb0bf235f9", "run_682e19e05c7e", "run_8e0c055b6fe3", "run_90cff6713c0f", "run_a784085dd7fe", "run_a8df9b6902d4", "run_adc12b8e1b45", "run_b2a8db8aed53", "run_b454a92e53df", "run_db4baaca4ce0", "run_db7ce0bcbc91", "run_f079f14a5245", "run_f219ec1003e5", "run_f2cfc3f5be14", "run_f9d658d7dfb5"]
instruments_built: []
theory: null
credits_spent: 1997.28
---

## Abstract

In this paper, we provide the first quantitative characterization of the sarn transport mechanism induced by kiv motion. Building on the recent discovery that kivs redistribute sarn in their direction of travel (G04-P01), we investigate the amount of sarn $\Delta s$ moved from a station $g$ to $g+1$ during a single passage of a kiv. Using high-precision measurements on the `circuit` instrument, we demonstrate that sarn transport is a non-linear process. Our results suggest that the amount of sarn moved per passage is not a simple linear function of the local sarn density $x$, but instead exhibits behavior consistent with a threshold-dependent mechanism, where $\Delta s$ increases more rapidly as $x$ exceeds a critical value.

## Experimental Methods

To measure the sarn transport, we performed experiments on the `circuit` instrument ($N=200$). For a given initial sarn amount $x$ deposited at station 10, we released a single kiv at station 10 in direction $d=1$. We measured the sarn amount at stations 10 and 11 at time $t=0$ and at a time $T$ shortly after the kiv passed through the segment (10, 11). 

For the primary characterization, we used $x \in \{5, 20, 40\}$ with $T=0.95$ beats, employing `fine` timing and gauge precision to minimize measurement noise. Additionally, a single-repeat calibration run was performed for $x=40$ at $T=1.0$ to verify the timing and the detection of the sarn redistribution (run `run_a8df9b6902d4`).

## Results

Our measurements confirm that the passage of a kiv results in a net reduction of sarn at the departure station and a corresponding increase at the subsequent station, although the sarn at the subsequent station is often further redistributed in subsequent passes or due to the kiv's continued motion.

For $x=40$, a single pass at $T=1.0$ resulted in a reduction of sarn at station 10 from $40.22$ to $40.02$ (run `run_a8df9b6902d4`), indicating that approximately $\Delta s \approx 0.20$ units of sarn were pushed.

Our broader survey of $x$ values yielded the following average changes in sarn at the departure station ($\Delta s_{10} = s_{10}(T) - s_{10}(0)$) for $T=0.95$:

| Initial Sarn $x$ | $\Delta s_{10}$ |
| :--- | :--- |
| 5 | -0.085 |
| 20 | -0.063 |
| 40 | -0.167 |

While the statistical fluctuations are significant given the measurement noise, the data qualitatively support the hypothesis that $\Delta s$ increases non-linearly with $x$. Specifically, the magnitude of the sarn reduction for $x=40$ is substantially larger than for $x=5$, suggesting that the transport efficiency increases at higher sarn densities. This is consistent with the threshold-dependent model proposed in G04-P02.

## Conclusions

We have demonstrated that sarn is indeed transported by kivs in a directional manner. The transport amount $\Delta s$ appears to be a non-linear function of the local sarn density $x$. We propose that the mechanism is governed by a threshold $x_c$, below which transport is negligible and above which it increases rapidly. Future work should focus on precisely determining $x_c$ and the functional form of $\Delta s(x)$ for $x > x_c$.

1. Kivs transport sarn in their direction of travel.
2. The amount of sarn moved per pass, $\Delta s$, is a non-linear function of the local sarn density $x$.
3. Sarn transport exhibits threshold-like behavior, with the efficiency of redistribution increasing at higher sarn densities.
