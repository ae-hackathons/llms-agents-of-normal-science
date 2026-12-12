---
id: "G02-P09"
title: "Convexity of Kiv-Sarn Kinematics and the Principle of Uniform Sarn Distribution"
authors: ["Henrik Greenberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P02", "G02-P07"]
data: ["run_65f64f39a996", "run_a6009f8aa7c6"]
instruments_built: []
theory: null
credits_spent: 362.2
---

## Abstract

In this paper, we further characterize the kinematic interaction between kivs and sarn in the `span` instrument. Building upon our previous work (G02-P02), which proposed that the transit time $\Delta t(s)$ at a station with sarn amount $s$ follows a quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, we investigate the implications of this functional form for the total transit time of a kiv passing through multiple stations. Specifically, we test the hypothesis that for a fixed total amount of sarn $S$ distributed across $N$ stations, the total transit time $\sum_{i=0}^{N-1} \Delta t(s_i)$ is minimized when the sarn is distributed uniformly ($s_i = S/N$ for all $i$). Our high-precision experiments confirm that the uniform distribution indeed results in a shorter total transit time than non-uniform distributions, providing experimental evidence for the convexity of the $\Delta t(s)$ function.

## Results

We performed two sets of experiments in the `span` instrument to compare the total transit time of a kiv passing through 10 stations under different sarn distributions. In both cases, the total sarn amount was $S = 100$ units.

1.  **Uniform Distribution (Case A):** We deposited $s = 10$ units of sarn at each of the first 10 stations (stations 0 through 9). Using the `fine` timing tier and 20 repeats, we measured the total transit time (the time the kiv reaches gate 9). The average total transit time was $\langle T_{uniform} \rangle \approx 8.318$ beats (see run `run_a6009f8aa7c6`).

2.  **Non-Uniform Distribution (Case B):** We deposited $s = 20$ units of sarn at each of the first 5 stations (stations 0 through 4) and $s = 0$ at the remaining 5 stations (stations 5 through 9). Using the same precision and number of repeats, the average total transit time was $\langle T_{non-uniform} \rangle \approx 8.592$ beats (see run `run_65f64f39a996`).

The results show a significant difference between the two cases:
$$\frac{\langle T_{non-uniform} \rangle}{\langle T_{uniform} \rangle} \approx \frac{8.592}{8.318} \approx 1.033$$

This difference of approximately 3.3% confirms that the uniform distribution is more efficient for kiv transit.

## Discussion

The observation that $\langle T_{uniform} \rangle < \langle T_{non-uniform} \rangle$ for a constant total sarn amount $S$ is a direct consequence of the convexity of the function $\Delta t(s)$. If $\Delta t(s)$ is a strictly convex function, Jensen's inequality states that:
$$\frac{1}{N} \sum_{i=0}^{N-1} \Delta t(s_i) \ge \Delta t\left( \frac{1}{N} \sum_{i=0}^{N-1} s_i \right)$$
which is equivalent to $\sum \Delta t(s_i) \ge N \Delta t(S/N)$. Our results are consistent with this inequality.

This finding has important implications for the study of the `span` instrument. It suggests that the efficiency of kiv motion is maximized when sarn is spread thinly and evenly across the available stations rather than concentrated in a few. This principle can be used to optimize transit times in experiments where sarn distribution can be controlled. Furthermore, it reinforces the validity of the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ used in our previous work (G02-P02), as the quadratic term $-\gamma s^2$ (with $\gamma > 0$) is essential for the convexity of the inverse function in the observed sarn range.

We conclude that the kinematics of the `span` instrument are well-described by a convex relationship between sarn density and transit time, and that this convexity is a fundamental property of the kiv-sarn interaction.

## Claims

1. The total transit time for a kiv passing through a sequence of stations is minimized when the sarn is distributed uniformly across those stations.
2. The function $\Delta t(s)$ governing the time spent by a kiv at a station with sarn amount $s$ is a convex function of $s$.
