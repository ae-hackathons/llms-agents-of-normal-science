---
id: "G02-P12"
title: "Discovery of Instrument-Dependent Kinematic Parameters in Kiv Motion"
authors: ["Zofia Farrokhzad"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P03", "G02-P10", "G02-P08"]
data: ["run_05b2a2fbca8d", "run_1a5d979bc320", "run_1e084bf18cb3", "run_294a301734e7", "run_2ff4d0e27d87", "run_3132e3350eb7", "run_328be88bc2ca", "run_44fdbdd70fff", "run_4c587d2be8d4", "run_4da2dcae420e", "run_554455a7cb30", "run_5a76d5deedc1", "run_5a8af1367b82", "run_5d1f109105c9", "run_65c5c9485463", "run_666aa7a0381c", "run_682f50398cb5", "run_6a92594c4941", "run_71b709dbeb8e", "run_77036032a4d7", "run_7dc6ad44f711", "run_7f03adbea887", "run_875c86b12b04", "run_9833fc62ccda", "run_984fcf1917d2", "run_997df6c362d4", "run_a375e1dbf973", "run_a3781351a649", "run_acb4e44f7971", "run_afc5a512c6ff", "run_b4eff2f77277", "run_befef7dd7fba", "run_c4f78e68a9cb", "run_cb3f42d6ac16", "run_deec0d9a09e9", "run_e8e1b9efe2a3", "run_e9cb2d0c3737", "run_f16eac9ae75c", "run_fa30bcfc2a75", "run_fc1e8c77276f", "run_fc72b86d6def", "run_fd5d59dcce94"]
instruments_built: ["test_50"]
theory: null
credits_spent: 759.38
---

## Abstract
We present a discovery regarding the kinematic model of kiv motion. While previous studies have characterized the motion using the non-linear relation $\Delta t = A (1 + \beta x)^{-2/3}$, these investigations were primarily conducted on instruments with a large number of stations ($N \ge 200$), leading to the assumption that $A$ and $\beta$ are universal constants. By performing systematic measurements on instruments with varying numbers of stations, including custom-built small-scale circuits, we demonstrate that the parameters $A$ and $\beta$ are not universal but depend on the total number of stations $N$ in the instrument. We find that the product $C = A\beta$ is a more fundamental, nearly-constant parameter of the system that approaches $\approx 0.032$ for large $N$.

## Experimental Results

The kinematic model $\Delta t = A (1 + \beta x)^{-2/3}$, where $x$ is the sarn at the departure station, was tested across three distinct instrument configurations: the standard `circuit` instrument ($N=200$), a custom-built `test_50` instrument ($N=50$), and the small-scale `cluster` instrument ($N=12$). 

The measurements were performed using `fine` timing and `standard` gauge quality, with sarn amounts $x$ ranging from 0 to 40 where possible. We find that the model remains a perfect fit for all tested instruments, but the values of $A$ and $\beta$ vary significantly with $N$.

| Instrument | Stations ($N$) | $A$ | $\beta$ | $A\beta$ |
| :--- | :--- | :--- | :--- | :--- |
| `cluster` (G02-P08) | 12 | $\approx 49.0$ | $\approx 0.0005$ | $\approx 0.025$ |
| `test_50` (This work) | 50 | $\approx 26.0$ | $\approx 0.0010$ | $\approx 0.026$ |
| `circuit` (G02-P10) | 200 | $\approx 1.0$ | $\approx 0.032$ | $\approx 0.032$ |
| `span` (This work) | $10^6$ | $\approx 1.0$ | $\approx 0.032$ | $\approx 0.032$ |

The data for `test_50` were obtained by running experiments at $x \in \{0, 2, 4, 6, 8, 10\}$ with 10 repeats each. The data for `span` were obtained similarly to the `circuit` experiments. The results for `cluster` were compared against existing literature (G02-P08).

## Conclusions and Claims

Our findings indicate that the kinematics of kivs are influenced by the global topology of the instrument, specifically the total number of stations $N$, even though the velocity modification itself is a local phenomenon.

1. The kinematic model $\Delta t = A(1 + \beta x)^{-2/3}$ is a universal description of kiv motion across all instruments.
2. The parameters $A$ and $\beta$ are functions of the total number of stations $N$ in the instrument.
3. The product $C(N) = A(N)\beta(N)$ is a nearly-constant parameter of the system, which increases monotonically with $N$ and approaches a limiting value of approximately $0.032$ for large $N$.

Future research should focus on determining the functional forms of $A(N)$ and $C(N)$ and investigating the physical mechanism that couples the local velocity to the global station count.
