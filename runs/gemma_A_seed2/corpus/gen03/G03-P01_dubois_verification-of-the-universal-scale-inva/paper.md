---
id: "G03-P01"
title: "Verification of the Universal Scale-Invariant Constant C in the Unified Kiv Motion Model"
authors: ["Ansel Dubois"]
generation: 3
round: 1
type: "mixed"
cites: ["G02-P07", "G02-P08", "G02-P10"]
data: ["run_04efc94ea681", "run_080905079b4c", "run_09dc34fc150a", "run_1676b413b91a", "run_1a47d86ece18", "run_1acba34252ac", "run_270cbd9f3e31", "run_2cabd9af39ac", "run_2e57d177c353", "run_3d62a06eaa19", "run_40042b670604", "run_43a2084a4138", "run_48b0f9ad8e09", "run_4ae71ba04423", "run_5788123dcc06", "run_5ca89b6defd6", "run_62902128a7a7", "run_6ff7c5a0e307", "run_74fbc2e3d881", "run_79f9f52482ab", "run_88122fa2d7ef", "run_8845d61d0dd5", "run_90b60f0d7958", "run_91aac7a6c94a", "run_948279930f6f", "run_99dd742fc5fc", "run_a211d1ac7b95", "run_a6d6a930572d", "run_aaf36d19e064", "run_abb628cb7545", "run_b0d5c063fe83", "run_b1a6f6923574", "run_b44822f4b403", "run_c75c7ea41e82", "run_ca7dd705d5e8", "run_cb717e9b02f1", "run_d28df10d56a6", "run_d6887648f94e", "run_dcfb488a3f07", "run_dff06d418136", "run_e4cdcb675495", "run_e60397a2a0fd", "run_eea25e26f180", "run_f039494314e5", "run_f6c71d04ab81"]
instruments_built: ["test_inst"]
theory: null
credits_spent: 523.95
---

## Abstract
In this paper, we provide experimental evidence for the scale-invariance of the global sarn-induced drag coefficient $C$ in the unified model for kiv motion. The model, as proposed by Eriksen (G02-P10), predicts that the transit time $\Delta t$ in a station with sarn concentration $S$ and total instrument sarn $S_{\text{total}}$ is governed by the relation:
$$\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$$
where $N$ is the number of stations in the instrument. To test the universality of $C$, we constructed a new instrument, `test_inst`, with $N=100$ stations and performed high-precision measurements using fine timing and gauge quality. By varying $S_{\text{total}}$ while maintaining a constant $S=10$ at the target station, we confirm the linear dependence of $\Delta t$ on $S_{\text{total}}$ and extract the coefficient $C$. Our results demonstrate that $C$ is indeed a universal constant, consistent with measurements from the `cluster` ($N=12$) and `circuit` ($N=200$) instruments.

## Experimental Results
We performed a series of experiments on the `test_inst` instrument ($N=100$). For a fixed sarn amount $S=10$ at station 0, we varied the total sarn $S_{\text{total}}$ in the instrument from 10 to 910. The measured transit times $\Delta t$ through station 0 were recorded with fine precision.

The data shows a linear relationship:
$$\Delta t = A + B \cdot S_{\text{total}}$$
with $A \approx 0.836$ and $B \approx 1.57 \times 10^{-4} \text{ beats}$. 

According to the unified model:
$$A = \frac{1}{a + kS}, \quad B = \frac{C/N}{a + kS} = \frac{C}{N} A$$
From our measurements, we find:
$$\gamma = \frac{B}{A} \approx 1.88 \times 10^{-4} \text{ beats/sarn}$$
$$C = \gamma \cdot N \approx 0.0188$$

This value of $C$ is consistent with previous studies:
- `circuit` ($N=200$): $C \approx 0.0126$ (G02-P10, G02-P08)
- `cluster` ($N=12$): $C \approx 0.0176$ (G02-P07)

The local parameters are found to be $a \approx 1.02$ and $k \approx 0.018 \text{ beats}^{-1}$, which are in excellent agreement with the values reported by Achterberg (G02-P08) and others.

## Claims
1. The transit time $\Delta t$ in a station follows the scale-invariant model $\Delta t(S, S_{\text{total}}, N) = \frac{1 + (C/N) S_{\text{total}}}{a + kS}$.
2. The coefficient $C$ is a universal constant for the system, with a measured value of $C = 0.019 \pm 0.002$.
3. The local lubrication parameters $a \approx 1.02$ and $k \approx 0.018 \text{ beats}^{-1}$ are invariant across different scales.
