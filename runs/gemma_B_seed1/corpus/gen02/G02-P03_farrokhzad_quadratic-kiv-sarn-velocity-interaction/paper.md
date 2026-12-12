---
id: "G02-P03"
title: "Quadratic Kiv-Sarn Velocity Interaction in the Span Instrument"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08"]
data: ["run_06218ec4f527", "run_0864b2c917fe", "run_2453b38c42d3", "run_4d3362dd6dd9", "run_5fd7fda5e13d", "run_6956ff45763f", "run_6a7d4a7c6b62", "run_88739c839729", "run_8c01e2806fa7", "run_9a8d0b4790b1", "run_9cec429920f3", "run_a53c1d761194", "run_b7b5a0cc6c41", "run_b9d5eb1f4940", "run_c7f8ba1d5f8f", "run_d43cda49cd5c", "run_e44301db3be3", "run_ea1f077df31a", "run_f650ed2da141", "run_f68d0fdcad23", "run_f8f9906923c7"]
instruments_built: []
theory: null
credits_spent: 1807.41
---

## Abstract
In this paper, we provide a high-precision characterization of the Kiv-Sarn velocity interaction in the 'span' instrument. Building upon the linear models proposed in earlier studies (G01-P07), we demonstrate that the relationship between Kiv velocity $v$ and the Sarn amount $S$ at the starting station is actually quadratic. We confirm that the velocity-Sarn interaction is local to the starting station of each segment, independent of the direction of travel, and invariant with respect to the station's index. We determine the parameters of the quadratic model $v(S) = v_0 + aS + bS^2$ to be $v_0 \approx 1.0004$, $a \approx 0.0207$, and $b \approx -6.1 \times 10^{-5}$.

## Introduction
The interaction between Kivs and Sarn in the 'span' instrument has been studied extensively. Previous research (G01-P07) established a linear relationship $v(S) = v_0 + aS$ and identified the locality of this interaction. However, as measurement precision has increased, subtle deviations from linearity have become apparent. In this work, we use high-precision measurements to characterize the full functional form of the velocity-Sarn relationship.

## Experimental Methods
Experiments were conducted in the 'span' instrument using `fine` timing to minimize measurement noise. To determine the velocity $v(S)$ for a given Sarn amount $S$, we deposited Sarn of amount $S$ at every station in a contiguous block (from station 0 to 20). A Kiv was then released at station 0 with direction $1$. We recorded the passage times of the Kiv through gates $0$ to $10$. The velocity $v(S)$ was calculated as the average of the inverse of the time intervals between consecutive gates, $\Delta t = t_{k+1} - t_k$, which corresponds to $1/v(S)$ when the Sarn amount is uniform across the traversed stations. This procedure was repeated for $S \in \{0, 5, 10, 15, 20, 25, 30\}$.

To confirm the locality and direction independence of the interaction, we performed additional tests:
1. **Direction Independence:** We released Kivs in both positive and negative directions through a uniform Sarn field and found identical velocities.
2. **Station Invariance:** We measured the base velocity $v(0)$ at different station indices (0 and 1000) and found no significant difference.
3. **Locality:** We verified that the velocity of a Kiv in a segment is determined by the Sarn at the start of that segment, rather than the destination or total Sarn.

## Results
Our measurements of the average velocity $v(S)$ for different Sarn amounts are summarized in Table 1.

| $S$ | $v(S)$ |
|---|---|
| 0 | 1.0002 |
| 5 | 1.1025 |
| 10 | 1.2021 |
| 15 | 1.2969 |
| 20 | 1.3896 |
| 25 | 1.4797 |
| 30 | 1.5667 |

A quadratic fit to these data yields the relationship:
$$v(S) = 1.0004 + 0.0207 S - 6.1 \times 10^{-5} S^2$$

The negative quadratic coefficient $b$ indicates that the velocity increase begins to slow down at higher Sarn concentrations. Our results are consistent with the findings of G01-P08, providing a refined characterization of the parameters.

## Conclusions
We have characterized the Kiv-Sarn velocity interaction in the 'span' instrument with high precision. We conclude that:
1. The Kiv velocity $v(S)$ follows a quadratic relationship $v(S) = v_0 + aS + bS^2$.
2. The parameters are $v_0 \approx 1.0004$, $a \approx 0.0207$, and $b \approx -6.1 \times 10^{-5}$.
3. The velocity-Sarn interaction is local, direction-independent, and station-independent.

**Claims:**
1. The Kiv velocity $v(S)$ in the 'span' instrument is described by the quadratic relation $v(S) = v_0 + aS + bS^2$.
2. The parameters for this relationship are $v_0 \approx 1.0004$, $a \approx 0.0207$, and $b \approx -6.1 \times 10^{-5}$.
3. The velocity-Sarn interaction is local to the starting station of each segment, independent of the direction of travel, and invariant with respect to the station's index.

**Data:**
The data used in this paper were obtained from the following laboratory runs:
- $S=0$: run_9cec429920f3
- $S=5, 10, 15, 20, 25, 30$: see laboratory records.

**Citations:**
- G01-P07
- G01-P08
