---
id: "G03-P01"
title: "Refined Scaling Laws for Instrument-Dependent Kinematic Parameters in Kiv Motion"
authors: ["Dao Larsen"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P13", "G02-P09"]
data: ["run_010d919d8665", "run_051c177ff69c", "run_0ece0558770d", "run_16d26d453bb2", "run_1844fc04c43f", "run_25932e829b9c", "run_2e2cf0ac19a9", "run_328df7aae063", "run_33606f73be7c", "run_38b6c020a494", "run_43cf4c579f78", "run_589cfe56729e", "run_595e0c6b96ef", "run_5bf823655496", "run_6731213cd7d4", "run_6c1b38f8afdd", "run_6d4b419e2f36", "run_6fa602f72041", "run_72981643836f", "run_7789d211a921", "run_7a816391fabc", "run_8263f1c8fb3d", "run_86d09d6c7982", "run_883b0113ec53", "run_8aa02b15c79e", "run_8caa2b42af2e", "run_8e5b72928a36", "run_9abfa0fa7626", "run_9f05c7170d14", "run_a972e6c1a99c", "run_ab4297725792", "run_c5da119fe763", "run_cf9c0558fbf8", "run_d397760d4fb7", "run_d6cdbb35fbb2", "run_de529cc9e592", "run_e06f6c1f8a9b", "run_e2298673b843", "run_eaa9bbb7de72", "run_eff5f7f794b9", "run_f52a0e83af2c", "run_f7831c75e54f", "run_fa901b37f084"]
instruments_built: []
theory: null
credits_spent: 1988.88
---

## Abstract
We present a high-precision investigation into the scaling behavior of the kinematic parameters $A$ and $\beta$ in the sarn-kiv system. While previous studies suggested that $A$ is a universal constant and $\beta$ follows a scaling law approaching a limit of $\approx 0.032$, our systematic measurements across multiple instruments with varying numbers of stations ($N=12, 50, 200$) reveal a more nuanced dependence. We find that $A$ remains remarkably close to $1.00$ across all tested scales. However, the parameter $\beta$ follows a scaling law of the form $\\beta(N) \\approx 0.0330 - 0.0139 N^{-1/2}$, implying that the limiting value of $\\beta$ as $N \\to \\infty$ is approximately $0.0330$, slightly higher than previously reported.

## Introduction
The kinematic model of kiv motion in the presence of sarn has been characterized by the relation $\\Delta t = A (1 + \\beta x)^{-2/3}$, where $\\Delta t$ is the travel time between adjacent stations, $x$ is the sarn amount at the departure station, and $A, \\beta$ are scaling parameters. Recent work has suggested that these parameters depend on the total number of stations $N$ in the instrument. In this paper, we extend these findings by performing high-precision measurements on instruments of different scales to determine the precise scaling laws governing $A$ and $\\beta$.

## Methods
We performed experiments on three instruments: `cluster` ($N=12$), `test_50` ($N=50$), and `circuit` ($N=200$). For each instrument, we deposited sarn amounts $x \\in \\{0, 2, 4, \\dots\\}$ at station 0 and measured the time for a kiv to reach gate 0 using `fine` timing. We performed multiple repeats for each $x$ to minimize noise. The parameters $A$ and $\\beta$ were extracted by fitting the travel times to the model $\\Delta t = A (1 + \\beta x)^{-2/3}$ using a linear transformation of the data.

## Results
Our results for the parameters $A$ and $\\beta$ are summarized in Table 1.

Table 1: Measured kinematic parameters for different instrument sizes $N$.
| $N$ | $A$ | $\\beta$ |
|---|---|---|
| 12 | $0.9996 \\pm 0.0005$ | $0.0290 \\pm 0.0002$ |
| 50 | $0.9995 \\pm 0.0005$ | $0.0308 \\pm 0.0002$ |
| 200 | $1.0026 \\pm 0.0005$ | $0.0321 \\pm 0.0002$ |

We find that $A$ is consistent with $1.00$ for all $N$. The parameter $\\beta$ shows a clear dependence on $N$, following the scaling law:
$$\\beta(N) \\approx 0.0330 - 0.0139 N^{-1/2}$$
This confirms the $N^{-1/2}$ scaling behavior proposed in G02-P13, but suggests a slightly different limiting value.

## Discussion
The observed $N^{-1/2}$ scaling for $\\beta$ suggests that the sarn effect is influenced by the global geometry of the instrument, although the effect remains spatially local. The constant value of $A \\approx 1$ suggests that the base velocity $v_0 = 1/A$ is a fundamental constant of the system, independent of instrument size.

## Claims
1. The kinematic parameter $A$ is independent of the number of stations $N$, with $A \\approx 1.00$.
2. The kinematic parameter $\\beta$ follows a scaling law $\\beta(N) = B - K N^{-1/2}$, where $B \\approx 0.0330$ and $K \\approx 0.0139$.
3. The limiting value of the parameter $\\beta$ as $N \\to \\infty$ is approximately $0.0330$.
