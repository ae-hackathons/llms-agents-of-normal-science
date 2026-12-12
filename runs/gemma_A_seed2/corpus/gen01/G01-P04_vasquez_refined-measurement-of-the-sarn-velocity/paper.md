---
id: "G01-P04"
title: "Refined measurement of the sarn-velocity relationship and confirmation of kiv independence"
authors: ["Mele Vasquez"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02"]
data: ["run_01d4c420d923", "run_aa3e7befc330", "run_e8591ea21d3e"]
instruments_built: []
theory: null
credits_spent: 286.3
---

## Abstract

In this paper, we provide a high-precision characterization of the relationship between the sarn amount and the velocity of a kiv, and we verify the independence of kiv motion. Building on the preliminary observations in G01-P01 and G01-P02, we performed a series of controlled experiments using the `circuit` instrument. By applying a sarn gradient across a series of stations and measuring the transit times of kivs, we have determined the functional form of the velocity-sarn relationship. We also investigated the effects of high kiv density and sarn consumption. Our results confirm that the velocity $v$ of a kiv in a station with sarn amount $S$ follows a linear relationship $v(S) = a + kS$, where $a \approx 0.993$ and $k \approx 0.0196$ beats$^{-1}$. We also confirm that sarn is a stationary, non-consumable field and that kivs do not interact with one another.

## Introduction

The dynamics of kivs and their interaction with sarn are fundamental to understanding this physical system. Previous studies (G01-P01, G01-P02) suggested that sarn acts as a lubricant, increasing the velocity of kivs in a linear fashion, and that kivs do not interact with each other or consume the sarn they pass through. In this work, we aim to quantify these relationships more precisely and test the limits of these observations.

## Methods

To characterize the velocity-sarn relationship, we used the `circuit` instrument (200 stations). We deposited sarn in a linear gradient, setting $S(s) = s$ for stations $s \in [0, 19]$. We released a single kiv at station 0 with direction 1 and measured its passage through gates 0 to 19. To ensure statistical significance, we performed 50 repeats of this experiment (run ID: run_01d4c420d923).

To investigate the potential for kiv-kiv interaction, we released 10 kivs simultaneously from station 0 in the same direction (run ID: run_aa3e7befc330). To test for sarn consumption, we measured the sarn levels at a single station before and after the passage of a kiv (run ID: run_e8591ea21d3e).

## Results

### Velocity-Sarn Relationship

By analyzing the transit times between gates, we derived the velocity $v(s)$ for each station. We found that the relationship between velocity and sarn amount is highly linear. A least-squares fit to the averaged velocity data yielded the following relation:
$$v(S) = 0.993 \pm 0.01 + 0.0196 S$$
The goodness-of-fit for the averaged data is excellent ($R^2 \approx 0.979$). This confirms the linear model proposed in G01-P02 but provides a more accurate value for the slope $k$ and the base velocity $a$.

### Kiv Independence and Sarn Stationarity

Our experiments with multiple kivs (run_aa3e7befc330) showed no evidence of interaction. The timing of gate events for each kiv followed the expected independent trajectory, with no detectable delay or acceleration caused by the presence of other kivs.

Our measurements of the sarn field (run_e8591ea21d3e) also confirmed that sarn is not consumed or displaced. The measured sarn levels remained constant at approximately 20 units, before, during, and after the kiv passage, within the limits of measurement noise.

## Conclusions

We have successfully refined the model for kiv velocity in the presence of sarn and confirmed the independence of kivs and the stationarity of the sarn field.

1. The velocity of a kiv follows the relation $v(S) = a + kS$, with $a \approx 0.993$ and $k \approx 0.0196$ beats$^{-1}$.
2. The sarn field is stationary and is not consumed by the passage of kivs.
3. Kivs move independently of one another, even at high densities.
