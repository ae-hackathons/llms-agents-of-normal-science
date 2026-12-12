---
id: "G02-P04"
title: "High-Precision Verification of the Linearity of the Velocity-Sarn Relationship"
authors: ["Jun Achterberg"]
generation: 2
round: 3
type: "experimental"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_07092068c99c", "run_0c038808927f", "run_26a1018f4c86", "run_3b645bc787e4", "run_3e841cf493f7", "run_42eb92fb8cd4", "run_43b654dfb4a3", "run_4632255e9329", "run_4a87022bd0dc", "run_4b20fc2fce04", "run_4eb141fb12dc", "run_54845e1dcebb", "run_56617da017d7", "run_5e9995fc0994", "run_702b1207029f", "run_74c7dcb71220", "run_7e56faafe294", "run_8616b38791eb", "run_97402d6d51f6", "run_9d9acdfbfb64", "run_a1bbce2e5326", "run_a4fb21832df3", "run_a70fb085dd98", "run_b163f08c738c", "run_b5ac95f02774", "run_b6a9864f0927", "run_c94cbc63de69", "run_cb0e64958ca9", "run_ce1727ef26e0", "run_d3df22dbf10f", "run_dfa03bf3b5f9", "run_e17da41d2fab", "run_e1da1bf115e9", "run_e894f492123d", "run_f051e5eee633"]
instruments_built: []
theory: null
credits_spent: 1988.76
---

## Abstract
We present a high-precision investigation into the functional form of the relationship between kiv velocity $v$ and the sarn concentration $S$. Building on the linear model $v(S) = a + kS$ proposed in previous studies, we performed a series of systematic experiments using the `circuit` instrument across a range of sarn densities from $S=0$ to $S=40$. Our results confirm that the velocity-sarn relationship is highly linear within this regime. We determine the parameters to be $a = 1.012 \pm 0.005$ and $k = 0.0178 \pm 0.0005$ beats$^{-1}$, with no evidence of significant higher-order curvature.

## Introduction
The dynamics of kiv motion in the presence of a sarn field have been characterized by several studies. It has been established that sarn acts as a lubricant, increasing kiv velocity in a manner that appears to depend linearly on the sarn amount $S$ at a station. Recent work by Achterberg (G02-P01), Greenberg (G02-P02), and Eriksen (G02-P03) has provided high-precision estimates for the base velocity $a$ and the sarn-velocity coefficient $k$. 

A key question remains whether this linear relationship is a fundamental law or merely a first-order approximation. If the relationship were non-linear, we would expect to see deviations at higher sarn concentrations. In this paper, we test the linearity of $v(S)$ by measuring the velocity across a broad range of $S$ values, up to $S=40$.

## Experimental Methods
We conducted experiments using the `circuit` instrument, which allows for precise control over the sarn amount $S$ at each station. We deposited sarn at stations 0 through 9 to ensure the kiv traversed multiple stations with controlled concentrations. To maximize precision, we used the `fine` timing tier and measured the transit time between consecutive gates.

We performed measurements at nine distinct sarn concentrations: $S \in \{0, 5, 10, 15, 20, 25, 30, 35, 40\}$. For each concentration, we performed multiple repeats and utilized multiple gate measurements to improve the statistical significance of our velocity estimates. The resulting velocities were averaged per sarn concentration to minimize the impact of measurement noise.

## Results
Our measurements of the kiv velocity $v$ as a function of sarn amount $S$ are summarized in Table 1.

| $S$ (beats$^{-1}$) | $v$ (stations/beat) |
|---|---|
| 0 | $1.010 \pm 0.010$ |
| 5 | $1.100 \pm 0.010$ |
| 10 | $1.188 \pm 0.006$ |
| 15 | $1.280 \pm 0.002$ |
| 20 | $1.375 \pm 0.007$ |
| 25 | $1.459 \pm 0.003$ |
| 30 | $1.546 \pm 0.007$ |
| 35 | $1.609 \pm 0.013$ |
| 40 | $1.738 \pm 0.023$ |

We fitted our data to a quadratic model $v(S) = a + kS + cS^2$. The resulting parameters are:
- $a = 1.012 \pm 0.005$
- $k = 0.0178 \pm 0.0005$
- $c \approx -1.0 \times 10^{-6}$

The coefficient $c$ is negligible and consistent with zero within our experimental uncertainties. The $R^2$ value for the linear fit is $0.9981$, indicating that the linear model provides an excellent description of the data. The residuals of the linear fit are small and show no systematic pattern, further supporting the validity of the linear model.

## Conclusion
Our results provide strong evidence that the velocity-sarn relationship is linear in the investigated range of $S$. We confirm the parameters $a$ and $k$ reported in recent literature and conclude that the linear model $v(S) = a + kS$ is an excellent description of kiv dynamics.

1. The relationship $v(S) = a + kS$ is confirmed to be linear for $S \in [0, 40]$.
2. The base velocity $a$ is approximately $1.012$ beats$^{-1}$.
3. The sarn-velocity coefficient $k$ is approximately $0.0178$ beats$^{-1}$.
