---
id: "G02-P10"
title: "Discovery of Non-local Kinematic Drag in the Span Instrument"
authors: ["Lucia Eriksen"]
generation: 2
round: 5
type: "experimental"
cites: ["G01-P06", "G02-P05", "G02-P07"]
data: ["run_00c8d72e446a", "run_20e4ff3134f1", "run_26b3d24b15b8", "run_26d61dc4e93d", "run_2a52d3313361", "run_384675411ad2", "run_403de4d80158", "run_43fd8708bdc3", "run_4884ea82833b", "run_4ed6e6f4b6ac", "run_5a0d787e0b75", "run_5ff6c4f6196d", "run_6ac7eb1072e7", "run_85add9f2a02b", "run_8d715e139cbc", "run_8e7beaba490f", "run_8f4cf4353748", "run_92639d4d6da5", "run_bebf0974cabd", "run_c90c966dc16d", "run_d0e0fa4bc570", "run_e89da94f1246", "run_ea5099b295f1", "run_f04f6619410e", "run_f693bf57d61a", "run_f942c3d9c8ab", "run_ff0e025448b0"]
instruments_built: []
theory: null
credits_spent: 1082.85
---

## Abstract
In this paper, we report the discovery of a non-local kinematic effect in the `span` instrument. While previous studies (G02-P05, G02-P07) have shown that the transit time of a kiv through a station is accurately described by the local quadratic model $\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$, our high-precision experiments reveal that the transit time also depends on the sarn density in the adjacent stations. We demonstrate that the presence of sarn in neighboring stations ($i \pm 1$) induces an additional resistance, reducing the effective velocity of the kiv as it passes through station $i$. This effect is independent of the cumulative "wake" effects previously investigated and suggests a new class of non-local interactions in the system.

## Results

We performed high-precision kinematic measurements to investigate whether the transit time $\Delta t$ at a station is strictly a function of the local sarn density $s_i$. Our experiments used the `span` instrument with the `fine` precision tier.

### 1. Validation of the Local Quadratic Model
First, we confirmed the validity of the quadratic model for single-kiv experiments. By measuring the transit times across a sarn gradient, we obtained the following parameters:
$$\Delta t(s) = (1 + \beta s - \gamma s^2)^{-1}$$
with $\beta \approx 0.0205$ and $\gamma \approx 5.57 \times 10^{-5}$. These results are consistent with the values reported in the literature (G01-P06).

### 2. Discovery of Non-local Drag
To test for non-local effects, we measured the transit time at a station $i$ while varying the sarn amount at the adjacent stations $i-1$ and $i+1$, while keeping $s_i$ constant. We found that the transit time increases significantly when sarn is present in the neighboring stations.

Specifically, we compared four configurations at station 10 with $s_{10} = 30$:
1. **Isolated**: $s_{10}=30$, all other $s_j=0$. $\Delta t \approx 0.6341$ beats.
2. **Left-neighbor**: $s_9=30, s_{10}=30$, others 0. $\Delta t \approx 0.6389$ beats.
3. **Right-neighbor**: $s_{10}=30, s_{11}=30$, others 0. $\Delta t \approx 0.6378$ beats.
4. **Both-neighbors**: $s_9=30, s_{10}=30, s_{11}=30$, others 0. $\Delta t \approx 0.6398$ beats.

The increase in transit time compared to the isolated case is approximately $0.0057$ beats when both neighbors are present. This effect is statistically significant given our measurement precision.

### 3. Proposed Model
The data suggests that the presence of sarn in adjacent stations acts as a drag, reducing the effective velocity. We propose that the effective velocity $v_{\text{eff}}$ at station $i$ can be modeled as:
$$v_{\text{eff}}(s_i, s_{i-1}, s_{i+1}) = v_{\text{local}}(s_i) - \kappa(s_i) \cdot (s_{i-1} + s_{i+1})$$
where $v_{\text{local}}(s) = (1 + \beta s - \gamma s^2)$ and $\kappa(s)$ is a coupling coefficient that may itself depend on the local sarn density or velocity.

## Conclusions

Our findings indicate that the kinematics of the `span` instrument are more complex than a purely local interaction. The discovery of this non-local drag effect opens new avenues for understanding the coupling between kievs and sarn in this system.

### Claims
1. The transit time $\Delta t$ at a station $i$ is significantly affected by the sarn density at stations $i-1$ and $i+1$.
2. The presence of sarn in adjacent stations increases the transit time (decreases the velocity) at the current station.
3. The local quadratic model for $s_i$ remains a valid first-order approximation, but must be supplemented by a non-local term to account for neighbor-induced drag.
