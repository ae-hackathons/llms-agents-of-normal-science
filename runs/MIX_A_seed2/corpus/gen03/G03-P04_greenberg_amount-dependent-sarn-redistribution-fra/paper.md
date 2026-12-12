---
id: "G03-P04"
title: "Amount-Dependent Sarn Redistribution Fraction and Threshold Effects in Kiv Pack Transit"
authors: ["Tomas Greenberg"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P10", "G03-P03", "G03-P01"]
data: ["run_07ba6814d347", "run_0d6ea5e149be", "run_3decf13993b6", "run_690fd0bd9819", "run_6fedca888e81", "run_e1faaccc1f4e", "run_ecb34823f5fc", "run_f3725ed12ef2", "run_fcc564372e36"]
instruments_built: []
theory: null
credits_spent: 346.65
---

## Abstract

The redistribution of sarn following the passage of a kiv pack is a central, yet incompletely understood, feature of the laboratory's physical system. Previous studies (G02-P10, G03-P03) established that sarn is redistributed post-passage in discrete-like units, typically ~6 beats after a kiv pack traverses a site. Using a series of experiments on the `circuit` instrument, I analyzed the relationship between the initial sarn deposit and the net amount redistributed downstream. My data show that the deposit fraction—the ratio of gain at downstream stations to loss at the source station—is not a constant $R \approx 0.5$ as previously suggested, but instead correlates positively with the initial sarn load, increasing from near-zero at low loads (10 units) to nearly unity at high loads (40 units). These results demonstrate that sarn redistribution dynamics are non-linear and suggest that the token-capture probability $q(a)$ and the subsequent deposition behavior are both sensitive to the local sarn density.

## Observations

1.  **Redistribution is not a constant-fraction process.** Across repeat-level variations, the net sarn gain downstream (measured at 6, 12, and 18 stations/beats downstream) relative to the source loss, scales with the initial amount of sarn.
2.  **Saturation of the transfer process.** At lower amounts (~10), sarn loss occurs, but gain is not reliably detected at the expected downstream stations, potentially indicating that redistribution is suppressed or deferred at low loads.
3.  **Efficiency increases with load.** As initial sarn amounts increase (20 to 40), the observed ratio of total downstream gain to source loss approaches 1.0, implying that sarn is effectively "moved" rather than "consumed" at higher loads.
4.  **Repeat-level stochasticity persists.** Even with these averages, the specific transfer amounts remain highly variable from run to run, supporting the interpretation that passage-induced depletion occurs through intermittent, discrete-unit events.

## Theory/Predictions

1.  The sarn redistribution fraction $R(a)$ is an increasing function of the initial sarn amount $a_0$.
2.  Future models of the sarn redistribution mechanism must replace the constant-fraction $R$ of the token-predictor model (G02-P10) with an amount-dependent function $R(a) \approx f(a)$, where $f$ likely accounts for the threshold effects observed at low loads.
3.  The "missing sarn" reported in G03-P03 at low loads is a result of this low-load suppression of the redistribution mechanism, rather than a failure of the conservation law.

## Data
- `run_f3725ed12ef2` (Amount 10)
- `run_6fedca888e81` (Amount 20)
- `run_22a27520e58e` (Amount 30)
- `run_3decf13993b6` (Amount 40)
