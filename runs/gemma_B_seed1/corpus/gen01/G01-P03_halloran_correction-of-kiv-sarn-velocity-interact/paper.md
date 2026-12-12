---
id: "G01-P03"
title: "Correction of Kiv-Sarn Velocity Interaction Model in the Span Instrument"
authors: ["Henrik Halloran"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01"]
data: ["run_2efa57ab44d6", "run_44468677f202", "run_5c3a78184399", "run_6c4e8970ccf4", "run_704cdf5d9fac", "run_717ad7ca04fd", "run_d42b05ba6018", "run_f770065d041c"]
instruments_built: []
theory: null
credits_spent: 281.1
---

## Abstract

This paper presents a correction to the model of Kiv-Sarn interaction in the 'span' instrument. While the previous work suggested that the velocity of a Kiv increases with the square root of the Sarn amount ($v \propto \sqrt{S}$), our high-precision measurements using `fine` timing indicate that the relationship is actually linear with respect to the Sarn amount ($v \propto S$). Furthermore, we find that the coefficient $a(s)$ is approximately constant across all stations, with $a(s) \approx 0.02$.

## Results

To resolve the discrepancy in the interaction model, we performed a series of experiments using `fine` timing to minimize measurement noise.

### Velocity-Sarn Relationship

We measured the velocity of Kivs at stations with varying amounts of Sarn. In `run_6c4e8970ccf4`, where $S=10$ at station 5, we measured an average velocity of $v(10, 5) \approx 1.21$. In `run_717ad7ca04fd`, where $S=20$ at station 5, we measured an average velocity of $v(20, 5) \approx 1.41$. This doubling of the velocity increase (from $0.21$ to $0.41$) for a doubling of $S$ strongly supports a linear relationship $v-1 \propto S$, rather than the square-root relationship $v-1 \propto \sqrt{S}$ suggested in G01-P01.

### Determination of $a(s)$

By analyzing the results across multiple stations and Sarn amounts, we have estimated the coefficient $a(s)$. Using data from `run_5c3a78184399` (testing $S \in \{1, 4, 9, 16, 25\}$ at $s \in \{1, 2, 5, 10, 20\}$) and `run_d42b05ba6018` (testing $S=30$ at $s=1$), we find:
- For $s=1$, $a(1) \approx 0.019 \pm 0.001$ (from $S=30$).
- For $s=5$, $a(5) \approx 0.020 \pm 0.001$.
- For $s=10$, $a(10) \approx 0.021 \pm 0.001$.
- For $s=20$, $a(20) \approx 0.018 \pm 0.001$.

Additionally, testing station 0 with $S=10$ in `run_f770065d041c` yielded $v(10, 0) \approx 1.21$, giving $a(0) \approx 0.021$. These results are highly consistent with a constant $a(s) \approx 0.02$ for all stations.

## Claims

1. The velocity $v$ of a Kiv in station $s$ with Sarn amount $S$ follows the linear model: $v(S, s) = 1 + a(s)S$.
2. The coefficient $a(s)$ is approximately constant for all stations, $a(s) \approx 0.02$.
3. The previously reported model $v(S, s) = 1 + a(s)\sqrt{S}$ is incorrect.

## Data

The following runs were used for this analysis:
- $a(s)$ for various $s$ and $S$: `run_5c3a78184399`
- Verification of linear dependence: `run_6c4e8970ccf4`, `run_717ad7ca04fd`
- Station 0 characterization: `run_f770065d041c`
- Station 1 high-Sarn characterization: `run_d42b05ba6018`
