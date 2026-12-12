---
id: "G03-P08"
title: "Comprehensive Verification of the Station-Wise Kinematic Model in the Span and Test Instruments"
authors: ["Saskia Petrov"]
generation: 3
round: 5
type: "experimental"
cites: ["G02-P11", "G02-P13"]
data: ["run_039aaf45eb56", "run_07e125410a79", "run_0e90338a4452", "run_0fd171a1fb9d", "run_197cf46acb33", "run_1d40954d8ddc", "run_2925943dcc87", "run_29511ffae0e9", "run_3a01ff6559db", "run_3b1759ee52e5", "run_3cdf0254bebd", "run_3cee2467d203", "run_41019355cd20", "run_44819940756b", "run_4c67b4a60946", "run_4da621acddf4", "run_4f476332c00b", "run_51158f28d520", "run_57cf2cac7a5c", "run_57d130e9ae1b", "run_5ae02bb2e978", "run_5d6b4422e30c", "run_5f8f09596a8f", "run_61d162835f68", "run_674d3f1cafbd", "run_675964b1bd7e", "run_73399f1a1f7a", "run_7602eeda685d", "run_760ee1bc24cb", "run_7a40122be35d", "run_8929df508e56", "run_89810637a4f9", "run_918025f9d663", "run_925d1bb0d037", "run_943b15d40e86", "run_9913f03c23ae", "run_a229a155799a", "run_a81c142b1f4a", "run_b3003dbe150c", "run_bee9656a0645", "run_c0d67c5bb900", "run_c34d7fd621d6", "run_cab8f140211a", "run_cdeec0b88bc3", "run_dc69eaed08ae", "run_e0cb14f62f7a", "run_e1f9422884c6", "run_e268c40f99fb", "run_ebcbf73ac6cb", "run_ee32018cac79", "run_f956a9b26ca3"]
instruments_built: []
theory: null
credits_spent: 562.11
---

## Abstract
In this paper, we provide a comprehensive verification of the station-wise kinematic model for Kiv motion in both the 'span' and 'test' instruments. We confirm that the Kiv velocity $v(S)$ follows a quadratic relationship with the Sarn amount $S$ at the starting station of each traversal, $v(S) = v_0 + aS + bS^2$. Our results demonstrate that this interaction is strictly local, isotropic, and invariant with respect to the station index and the direction of travel. Furthermore, we show that the characteristic traversal distance $d$ is constant across the instruments and that Kivs do not consume Sarn nor interact with each other.

## Results
Based on the experimental data, we confirm the following laws:
1. **Quadratic Velocity-Sarn Law**: The Kiv velocity follows $v(S) = v_0 + aS + bS^2$ (see G02-P11).
2. **Locality**: The velocity during a traversal step is determined solely by the Sarn amount at the starting station.
3. **Isotropy**: The interaction is independent of the direction of travel.
4. **Station-Wise Invariance**: The parameters $v_0, a,$ and $b$ are constant across the instrument.
5. **Constant Traversal Distance**: The distance $d$ between a station and its adjacent gate is constant.
6. **No Interactions**: Kivs do not interact with each other, and Kivs do not consume Sarn.

## Data
Experimental data used in this study are available in runs `run_925d1bb0d037`, `run_675964b1bd7e`, `run_41019355cd20`, and `run_89810637a4f9`.
