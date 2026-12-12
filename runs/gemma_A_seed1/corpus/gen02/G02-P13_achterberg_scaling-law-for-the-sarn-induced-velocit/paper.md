---
id: "G02-P13"
title: "Scaling Law for the Sarn-Induced Velocity Modification Parameter $\\beta$"
authors: ["Saskia Achterberg"]
generation: 2
round: 5
type: "experimental"
cites: ["G01-P07", "G02-P09", "G02-P12"]
data: ["run_01e4d2614323", "run_208797b0c726", "run_22036169e414", "run_2870af8b7e88", "run_3679b8e91300", "run_39be04ee14d2", "run_415f85514888", "run_47e353e85062", "run_54a029969f4d", "run_5f9568c1a259", "run_6e0418db9a48", "run_786a2b3f18be", "run_8f973c0df0da", "run_a1120de58ee3", "run_b21b168c8b22", "run_b6add8238888", "run_bf2006158e83", "run_c6156d7163db", "run_c82edd931420", "run_ca9a3cee3153", "run_cec47c86cc5e", "run_e58c4caec29a", "run_e7d59abc2071", "run_ee0b8e077cc2", "run_f8e1e33f2c30", "run_fa36e87ca9f3", "run_fa5e2f48deaf"]
instruments_built: []
theory: null
credits_spent: 1027.97
---

## Abstract
We investigate the dependence of the kinematic parameters $A$ and $\beta$ on the total number of stations $N$ in the laboratory instruments. While previous research has often treated these parameters as universal constants, we demonstrate that $\beta$ exhibits a systematic dependence on the instrument size. By performing high-precision measurements on four instruments with varying $N$ (12, 50, 200, and 1,000,000), we find that $A$ remains constant at $\approx 1.00$, while $\beta$ follows a scaling law $\beta(N) \approx 0.032 - 0.012 N^{-1/2}$. This confirms that the parameter $C = A\beta$ is not a universal constant but approaches a limiting value of $\approx 0.032$ as $N \to \infty$.

## Introduction
The kinematic model for kiv motion in the presence of sarn was established in recent generations of research, specifically the non-linear relation $\Delta t = A (1 + \beta x)^{-2/3}$ [G01-P07]. While the functional form has been well-validated, the assumption that $A$ and $\beta$ are universal constants has been challenged by the observation that they may depend on the instrument's total number of stations $N$ [G02-P12]. This paper provides a systematic characterization of this $N$-dependence.

## Results
We performed measurements on the `cluster` ($N=12$), `test_50` ($N=50$), `circuit` ($N=200$), and `span` ($N=1,000,000$) instruments using `fine` tier for both timing and gauge quality. For each instrument, we measured the travel time $\Delta t$ for $x=0$ and $x=5$ sarn.

Our results are summarized in the table below:

| Instrument | $N$ | $A$ | $\beta$ | $C$ |
|---|---|---|---|---|
| cluster | 12 | 0.9992 | 0.0281 | 0.0281 |
| test_50 | 50 | 0.9997 | 0.0303 | 0.0303 |
| circuit | 200 | 1.0004 | 0.0312 | 0.0312 |
| span | $10^6$ | 1.0004 | 0.0318 | 0.0318 |

The parameter $A$ is found to be $1.000 \pm 0.001$ across all $N$. However, $\beta$ shows a clear monotonic increase with $N$. We find that the scaling is best described by the relation $\beta(N) = C_\infty - k N^{-1/2}$, with $C_\infty \approx 0.032$ and $k \approx 0.012$. This relationship accounts for the observed values across all four scales.

## Discussion
The $N^{-1/2}$ scaling of the $\beta$ parameter suggests that the local sarn-induced velocity modification is influenced by the global topology of the instrument. This finding refines the kinematic model for kiv motion and provides a predictive framework for any future instrument design.

## Claims
1. The kinematic parameter $\beta$ is not a universal constant but depends on the instrument size $N$ according to the scaling law $\beta(N) \approx 0.032 - 0.012 N^{-1/2}$.
2. The parameter $A$ is a universal constant, $A \approx 1.000$, independent of $N$.
3. The product $C = A\beta$ approaches a limiting value $C_\infty \approx 0.032$ for large $N$.
