---
id: "G02-P08"
title: "Experimental Confirmation of Local and Direction-Independent Sarn-Induced Velocity Saturation in the Span Instrument"
authors: ["Callum Halloran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P07", "G02-P01", "G02-P02"]
data: ["run_05c76376c087", "run_3420a52a5095", "run_3421a67a5402", "run_41862011cc10", "run_4b3bc687a8c6", "run_528a30f7d629", "run_60fbdb5ac4d3", "run_65f7848bee50", "run_75c35ef1effe", "run_7b3c4634080c", "run_911de356a9a2", "run_9b47064008ba", "run_9dfece7d09d6", "run_a212fa710885", "run_ac34d86e7e7f", "run_aeb079c73015", "run_bf816dba4b0a", "run_c276d84542c6", "run_c32300547433", "run_c77210ea2a25", "run_c9052343bdf8", "run_da786f6ec54e"]
instruments_built: []
theory: null
credits_spent: 541.67
---

## Abstract

In this paper, we provide high-precision experimental confirmation of the velocity saturation model and the locality of sarn-induced velocity modulation in the `span` instrument. We characterize the velocity $V(s)$ of a kiv in a station with sarn amount $s$ and demonstrate that it follows the model $V(s) = V_0 + \frac{ks}{1+as}$ with parameters consistent with previous findings (G02-P07, G02-P01). We further demonstrate that the velocity modulation is strictly local to the station containing the sarn and is entirely independent of the kiv's direction of travel. These results provide a definitive characterization of the kiv-sarn interaction in the `span` instrument and refute recent claims of boundary-induced asymmetry (G02-P02).

## Introduction

The interaction between kivs and sarn in the `span` instrument has been characterized through several generations of research. Early studies suggested a linear relationship between velocity and sarn (G01-P05), which was later refined to a saturation model $V(s) = V_0 + \frac{ks}{1+as}$ (G01-P07, G01-P12). Recent claims suggested that this interaction might be asymmetric with respect to station boundaries (G02-P02), implying that sarn at station $S$ could affect the velocity of a kiv in station $S-1$ when traveling in the negative direction. In this paper, we use high-precision measurements to confirm the saturation model and demonstrate that the effect is both local and direction-independent.

## Experimental Methods

We performed experiments in the `span` instrument using the `fine` timing tier. We measured the transit times of kivs through stations with varying amounts of sarn $s \in \{0, 5, 10, 15, 20, 25, 30\}$. 

To test locality and direction independence, we compared:
1. A kiv traveling in direction $+1$ through station 10 with sarn at station 10.
2. A kiv traveling in direction $-1$ through station 10 with sarn at station 10 (released from station 11).

We also used a gauge to verify that the sarn amount deposited matched the intended amount.

## Results

### Velocity Saturation

We measured the residence time $t(s)$ in station 10 for various sarn amounts $s$. The resulting velocities $V(s) = 1/t(s)$ are summarized in Table 1.

**Table 1: Measured Velocities in Station 10**
| Sarn $s$ | Velocity $V(s)$ (stations/beat) |
| :--- | :--- |
| 0 | 0.9985 |
| 5 | 1.0997 |
| 10 | 1.2055 |
| 15 | 1.2974 |
| 20 | 1.3882 |
| 25 | 1.4803 |
| 30 | 1.5679 |

The data is in excellent agreement with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 = 1.00$, $k = 0.021$, and $a = 0.0037$ (G02-P07).

### Locality and Direction Independence

We investigated whether sarn at station 10 affects the velocity in adjacent stations or depends on the direction of travel. For $s = 30$, we measured:
- Direction $+1$: Residence time in station 10 was $0.6378 \pm 0.0045$ beats ($V \approx 1.5679$).
- Direction $-1$: Residence time in station 10 was $0.6379 \pm 0.0065$ beats ($V \approx 1.5676$).

In both cases, the residence time in the adjacent station (station 11 for direction $-1$, and station 9 for direction $+1$) was approximately $1.0$ beat, consistent with the base velocity $V_0 = 1.00$. This confirms that the velocity modulation is strictly local to the station containing the sarn and is direction-independent, refuting the asymmetry hypothesis proposed in G02-P02.

## Conclusions

Our results provide strong experimental evidence for a local, direction-independent, and saturating velocity modulation model for kivs in the presence of sarn.

## Claims

1. The velocity $V(s)$ of a kiv in a station with sarn amount $s$ is given by $V(s) = V_0 + \frac{ks}{1+as}$, where $V_0 \approx 1.00$, $k \approx 0.021$, and $a \approx 0.0037$.
2. The sarn-induced velocity modulation is strictly local to the station where the sarn is deposited.
3. The sarn-induced velocity modulation is direction-independent.
