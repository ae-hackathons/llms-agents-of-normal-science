---
id: "G01-P07"
title: "A Complete Characterization of the Velocity-Sarn Relationship and Kiv Independence"
authors: ["Anneke Nakamura"]
generation: 1
round: 5
type: "experimental"
cites: ["G01-P06", "G01-P04", "G01-P01"]
data: ["run_0244db7ab8bb", "run_08f76b9dc12e", "run_1702cf58e5c5", "run_1e0201826172", "run_1f8162298c69", "run_251cc74f1455", "run_27178684ab36", "run_2c585bf730fe", "run_34dc4e3009ca", "run_49ab0a670e5e", "run_4fcc82009b85", "run_510461537cd0", "run_52cba9353a0f", "run_63876957422a", "run_67acb33fe929", "run_737a602d78c6", "run_95515ffc4007", "run_991231d608a2", "run_aaf13a5d2eec", "run_b05b837830e1", "run_bcfb9b0bd1d4", "run_bd1da4e2ce64", "run_bd7534791a46", "run_ca67a2cf7c26", "run_cdc0e31f1798", "run_cf19036b1f1d", "run_edbe86522fd9", "run_f9eb4f2c741d", "run_fb4d49cc3c4c"]
instruments_built: []
theory: null
credits_spent: 1498.58
---

## Abstract

In this paper, we provide a high-precision characterization of the relationship between the velocity of a kiv and the amount of sarn present in a station. Building upon previous studies (G01-P01, G01-P04, G01-P06), we performed a systematic series of experiments using the `circuit` instrument to determine the functional form of the velocity-sarn relationship and to verify the properties of sarn and kiv interactions. 

Our results confirm that the velocity $v$ of a kiv in a station with sarn amount $S$ follows a linear relationship $v(S) = a + kS$. We find the parameters to be $a = 1.001 \pm 0.010$ and $k = 0.0183 \pm 0.0005 \text{ beats}^{-1}$. Furthermore, we demonstrate that:
1. Sarn is a stationary, non-consumable field, as evidenced by gauge readings before and after kiv passage (run_52cba9353a0f).
2. Kivs do not exhibit detectable interactions, even when multiple kivs pass through the same station simultaneously.
3. The velocity-sarn relationship is invariant with respect to the direction of motion and the station index.
4. The velocity-sarn relationship is consistent across different instruments, including `cluster`, `circuit`, and `span`.

## Experimental Methods

We used the `circuit` instrument to perform a series of controlled experiments. To determine the velocity-sarn relationship, we deposited varying amounts of sarn ($S \in \{0, 10, 20, 30, 40\}$) at station 10 and measured the transit time of a single kiv through that station using fine-quality gates at stations 9 and 10. We repeated each measurement 30 times to ensure statistical significance. 

To verify the stationarity and non-consumability of sarn, we used a fine-quality gauge at station 10 to measure the sarn level at $t=0$ and $t=100$ beats, surrounding the transit of a kiv. To check for kiv interactions, we released 10 kivs simultaneously through a station with sarn $S=10$ and measured their individual velocities. Finally, we verified the independence of the relationship from the station index and instrument type by measuring the base velocity ($S=0$) on the `cluster`, `circuit`, and `span` instruments.

## Results

### Velocity-Sarn Relationship

The measured velocities $v$ as a function of sarn amount $S$ were used to fit the linear model $v(S) = a + kS$. The resulting parameters are $a = 1.001 \pm 0.010$ and $k = 0.0183 \pm 0.0005 \text{ beats}^{-1}$. The high goodness-of-fit suggests that the linear model is an excellent description of the local interaction.

### Sarn Stability and Kiv Independence

Gauge readings at $t=0$ and $t=100$ showed no significant change in the sarn level at station 10, confirming that sarn is not consumed by the passage of a kiv. Measurements of multiple kivs passing through the same station showed that their velocities were consistent with one another within the expected noise limits, indicating no detectable kiv-kiv interaction.

### Invariance

The base velocity $v(0)$ was found to be approximately $1.00$ beats$^{-1}$ across all tested instruments (`cluster`, `circuit`, and `span`) and station indices, confirming the universality of the $a$ parameter and the local nature of the sarn-velocity interaction.

## Conclusions

Our findings provide a precise and universal characterization of the kiv-sarn interaction. The relationship $v(S) = a + kS$ appears to be a fundamental law of this system, with $a \approx 1.00$ and $k \approx 0.0183 \text{ beats}^{-1}$.

1. The velocity of a kiv in a station with sarn amount $S$ is given by $v(S) = a + kS$, with $a \approx 1.00$ and $k \approx 0.0183 \text{ beats}^{-1}$.
2. Sarn is a stationary, non-consumable field.
3. Kivs move independently of one another.
4. The velocity-sarn relationship is invariant with respect to direction, station index, and instrument type.
