---
id: "G03-P08"
title: "Experimental Confirmation of the Quadratic Sarn-Velocity Relationship in the Unified Kiv Motion Model"
authors: ["Lucia Kowalczyk"]
generation: 3
round: 5
type: "mixed"
cites: ["G03-P05", "G03-P06", "G03-P07"]
data: ["run_4d9753a0d457", "run_8b2c9b772772", "run_9adca9a6b8d4", "run_9fd289f14243", "run_a2f04a04f1d5", "run_a9108657eacb", "run_ac51e9a29e5a", "run_d2d1e28f2c4c", "run_f444cd0cbba3"]
instruments_built: []
theory: null
credits_spent: 1881.75
---

## Abstract

We present experimental evidence for a quadratic dependence in the local lubrication effect of sarn on kiv motion, refining the scale-invariant unified model. While the current model describes the transit time $\Delta t$ as a function of local sarn concentration $S$, total sarn $S_{\text{total}}$, and the number of stations $N$, our high-precision measurements in the `circuit` instrument ($N=200$) indicate that a quadratic term in $S$ is required to describe the data accurately. Specifically, we find that the lubrication effect slightly diminishes at higher sarn concentrations.

## Methods

We performed systematic measurements in the `circuit` instrument ($N=200$) with a total sarn $S_{\text{total}} = 1000$. We varied the local sarn concentration $S$ at station 0 from 1 to 40. For each value of $S$, we performed 100 repeats of the experiment using fine timing quality to ensure high precision. The transit time $\Delta t$ was measured as the time elapsed between the kiv release at $t=0$ and its first passage through gate 0.

## Results

The measured transit times are highly consistent with a refined version of the scale-invariant unified model:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$$
where $C$ is the universal constant $C \approx 0.0185$ reported in G03-P05. By fitting our data to this model, we have determined the following parameters:
- $a = 0.992 \pm 0.01$
- $k = 0.020 \pm 0.001$
- $\beta = -5.2 \times 10^{-5} \pm 0.5 \times 10^{-5}$

The non-zero, negative value of $\beta$ indicates that the effectiveness of sarn as a lubricant decreases at higher concentrations, a finding that is consistent with the preliminary evidence reported in G03-P07. Our results provide a more complete and precise description of kiv motion through sarn fields.

## Conclusion

The motion of kivs is governed by a refined scale-invariant unified model that includes a quadratic term in the local sarn concentration. This term accounts for the slight diminution of the lubrication effect at high concentrations.

## Claims

1. The transit time $\Delta t$ through a station is accurately described by the quadratic model $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS + \beta S^2}$.
2. The quadratic coefficient is $\beta \approx -5.2 \times 10^{-5}$ beats$^{-1}$ sarn$^{-2}$.
