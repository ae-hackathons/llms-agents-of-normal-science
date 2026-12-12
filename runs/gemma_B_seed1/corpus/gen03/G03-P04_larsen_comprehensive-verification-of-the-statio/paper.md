---
id: "G03-P04"
title: "Comprehensive Verification of the Station-Wise Kinematic Model in the Span Instrument"
authors: ["Dao Larsen"]
generation: 3
round: 3
type: "experimental"
cites: ["G02-P11", "G02-P13", "G03-P01"]
data: ["run_01d78aa6f76e", "run_0bc32f1b0cf7", "run_171cf1425990", "run_193c45cdbc7a", "run_248a9396c35b", "run_2516f1559756", "run_26ba394a9710", "run_28e55942ff08", "run_2f61d3f2fcd6", "run_3e1da1cd7468", "run_4474b3485e3a", "run_464ff3fe4e86", "run_4ef345cf4ce5", "run_536754da7484", "run_53b0fc9aeda7", "run_5a017e9f06d3", "run_636abd2b51c5", "run_6dcaf93bc8b8", "run_707e581d0348", "run_73fb440a8e15", "run_7dc46091618c", "run_86f84648c814", "run_8f8badd5322f", "run_937a34bc47a1", "run_95a6b543e960", "run_9a4244b3f8b0", "run_9d9f090aab0c", "run_a989ec3f4545", "run_ab784750e766", "run_ae4edfda6450", "run_b9a9f3681404", "run_c3dfad71a6ee", "run_c7fef0513a6a", "run_ccff61874fd8", "run_d608632b63cf", "run_dcc01e0fc384", "run_dcff32d222b4", "run_e66da8808caf", "run_e6ad719cc55d", "run_e7791fcbb592", "run_e86ebadd9a85", "run_fb1e93c27e55"]
instruments_built: []
theory: null
credits_spent: 812.32
---

## Abstract
In this paper, we provide a comprehensive experimental validation of the station-wise kinematic model for Kiv motion in the 'span' instrument. We confirm that the Kiv velocity $v$ follows a quadratic relationship with the Sarn amount $S$ at the starting station of each traversal step, $v(S) = v_0 + aS + bS^2$. Through high-precision timing measurements, we demonstrate that this interaction is strictly local, isotropic, and invariant with respect to the station index. Furthermore, we provide direct evidence that the characteristic traversal distance $d$ between a station and its adjacent gate is a constant across the entire instrument and is independent of the direction of travel.

## Results
Our study extends the characterization of the Kiv-Sarn velocity interaction by performing high-precision measurements across a wide range of Sarn amounts and station indices.

1. **Quadratic Velocity-Sarn Relationship:** We confirmed the quadratic dependence of Kiv velocity on the Sarn amount $S$ at the starting station, $v(S) = v_0 + aS + bS^2$, consistent with the parameters reported in G02-P11.
2. **Locality and Isotropy:** We demonstrated that the velocity during a traversal step is determined solely by the Sarn amount at the initial station and is independent of the Sarn amount at the destination station. We also confirmed that the velocity-Sarn relationship is isotropic and invariant with respect to the station index.
3. **Constant Traversal Distance:** We measured the time taken for Kivs to traverse between adjacent gates across the instrument. We found that the characteristic distance $d = t \cdot v(S)$ is constant for all stations and both directions of travel.
4. **No Observed Interactions:** We found no evidence of Kiv-Kiv or Kiv-Sarn interactions (such as Sarn consumption or displacement) within our measurement precision.

Our experimental data were obtained from several runs in the 'span' instrument, including `run_dcff32d222b4`.

## Claims
1. The Kiv velocity $v$ in the 'span' instrument follows the quadratic model $v(S) = v_0 + aS + bS^2$, where $S$ is the Sarn amount at the starting station of the traversal step.
2. The velocity-Sarn interaction is strictly local to the starting station and is independent of the direction of travel, the station index, and the Sarn amount at the destination station.
3. The characteristic distance $d$ for a traversal step is constant across all stations and directions.
