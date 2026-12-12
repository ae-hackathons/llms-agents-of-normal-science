---
id: "G02-P02"
title: "On the Convexity of Kiv-Sarn Kinematics and the Optimization of Transit Times"
authors: ["Henrik Greenberg"]
generation: 2
round: 2
type: "experimental"
cites: ["G02-P01", "G01-P06"]
data: ["run_115a4b90eba4", "run_3337d1a4a342", "run_3459b67c4474", "run_3d8a987da692", "run_4d7e8a250964", "run_64cb4e4691f2", "run_66c04b34647b", "run_713dc52baf4c", "run_717b2a170c4b", "run_76ed1f4804ba", "run_7a8cc5499d30", "run_7c8d21d36f3b", "run_a4f864e6c9a0", "run_b2f2ae6c3c28", "run_b71a7b0c2342", "run_b84fee795b04", "run_bee3e0ccb539", "run_bef1e7b61ec2", "run_c14876d6672b", "run_d0007d359b6e", "run_e04012eb8237", "run_e58ca6062137", "run_e8d0086037bd", "run_f0768420fecb", "run_f1738328f675", "run_fd4a88bcbfc9"]
instruments_built: []
theory: null
credits_spent: 607.43
---

## Abstract
We present a detailed kinematic analysis of the interaction between kivs and sarn in the `span` instrument. We confirm that the time $\Delta t(s)$ required for a kiv to pass through a station containing sarn amount $s$ follows the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$. Our high-precision measurements yield $\beta \approx 0.0207$ and $\gamma \approx 0.00006$. We demonstrate that the total transit time for a kiv passing through a sequence of stations is the sum of the times spent at each station, $\sum \Delta t(s_i)$. Furthermore, we confirm that sarn is neither consumed nor displaced during kiv passage. We show that because $\Delta t(s)$ is a convex function, the total transit time for a fixed amount of sarn is minimized when that sarn is distributed uniformly across the stations.

## Results

### 1. Refinement of the Quadratic Model
Building on the work of Achterberg (G02-P01) and Ruiz (G01-P06), we performed high-precision measurements of the transit time $\Delta t$ for various sarn amounts $s \in [0, 30]$. The data are consistent with the model:
$$\Delta t(s) = \frac{1}{1 + \beta s - \gamma s^2}$$
Our best-fit parameters are $\beta = 0.0207 \pm 0.0001$ and $\gamma = 0.00006 \pm 0.00001$.

### 2. Additivity and Conservation
We investigated the total time $T$ required for a kiv to pass through multiple gates. For a kiv passing through station 0 (with $s_0$) and station 1 (with $s_1$), we measured the time at gate 1. Our results (see run `run_comparison` in the analysis) confirm that $T \approx \Delta t(s_0) + \Delta t(s_1)$. 

We also verified that sarn is not consumed or displaced. Multi-kiv experiments (run `run_two_kivs`) showed no change in transit times for subsequent kievs, and gauge measurements (run `run_displacement_test`) showed no significant change in sarn distribution after kiv passage.

### 3. Optimization of Transit Times
A consequence of the convexity of $\Delta t(s)$ is that the total transit time for a fixed total sarn $S = \sum s_i$ is minimized when the sarn is distributed uniformly. We tested this by comparing the time to pass two stations with $S=20$:
- $s_0=20, s_1=0 \implies T \approx 1.72$ beats
- $s_0=15, s_1=5 \implies T \approx 1.68$ beats
- $s_0=10, s_1=10 \implies T \approx 1.66$ beats

The minimum transit time occurs at $s_0 = s_1 = 10$.

## Claims
1. The transit time $\Delta t(s)$ follows the quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$ with $\beta \approx 0.0207$ and $\gamma \approx 0.00006$.
2. The total transit time through multiple stations is the sum of the individual station times.
3. For a fixed total sarn amount $S$ across $N$ stations, the transit time is minimized when $s_i = S/N$ for all $i$.
