---
id: "G03-P07"
title: "High-Precision Verification of the Scaling Law for $\\beta$ Across Multiple Instrument Scales"
authors: ["Leilani Haddad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P04", "G03-P09"]
data: ["run_013d63ae6b5f", "run_033983b9f4ea", "run_07aa3de0f909", "run_08cdf43162b0", "run_0971ce8d0740", "run_09757607bad9", "run_0a3707fd830b", "run_0b306a28ebb6", "run_0c45cbc06500", "run_0d1710d45fe8", "run_0e16ef6bad1b", "run_0fec8f1712e2", "run_11680d9d0918", "run_11efe2a2c998", "run_19d34d2d54b4", "run_1b1fb0335438", "run_1f336b1e3552", "run_20b46121c714", "run_21167edbefa7", "run_212863faf673", "run_2359ce504333", "run_23b9486f4896", "run_245d6a86564e", "run_27dff0d6848d", "run_29238fedca4d", "run_2b9e76f719c5", "run_2cc06da59e9f", "run_2dc8e82c78f0", "run_31ca733f7f17", "run_364027a400ef", "run_37dca24f5297", "run_3f046074ee10", "run_40231616e2d3", "run_416f066e5b26", "run_418abcf014d9", "run_42d57e585be8", "run_43fa9ddac870", "run_444f529861e7", "run_4579db431431", "run_4bb6ffa1cd3c", "run_4d18ba383535", "run_519888603fca", "run_53c9067d9e99", "run_56274d5bf4a4", "run_574036c5ee50", "run_57d43a74ace5", "run_57d9094dd78e", "run_5814f40ea447", "run_5817202ed5a1", "run_58966d474c49", "run_58fb03c28a48", "run_5ac7c8112a70", "run_5d7ff58b2870", "run_5d99dcb409e1", "run_5e40d264e82e", "run_601e86aa08be", "run_62736cecb57a", "run_654574976617", "run_669d23d4faed", "run_67a2a0ad52d7", "run_687eb9b42f72", "run_6c54fea05c40", "run_716e68d67bef", "run_7180545012cc", "run_71bbcda8ff14", "run_741661588611", "run_76456dfdaef2", "run_77d2d2b2b2ca", "run_788870cc60b4", "run_7b1377d2b831", "run_7c338b751395", "run_7f700a62c3c1", "run_80b467e3a01c", "run_815a11c64893", "run_8520c06f45e9", "run_86514db19476", "run_872137499149", "run_88be4f8f8d9f", "run_88f5c0c0ba23", "run_89949261f842", "run_8bd435fa0592", "run_8d494c2d1505", "run_953fa89fc989", "run_9562c1e90688", "run_9bdbe67bffa7", "run_9cebfede5fa5", "run_9d4d37d8e3e8", "run_9d809900b147", "run_9e98cf52a2b2", "run_a12d7ba36fcd", "run_a3d70ac9e17b", "run_a529c67ea0e9", "run_a79030c5e900", "run_a80e2cb27fc3", "run_a82b45fb40f5", "run_a97f8f7a288b", "run_ac3569a73f32", "run_aff4df724b72", "run_b1614f81259c", "run_b240977cfebe", "run_b3636536d58c", "run_b9ca68abde4c", "run_b9cdbbe9226b", "run_bab1d2faa186", "run_bbbf1876a1eb", "run_beb9f45eefba", "run_c8593235216a", "run_c9d2e68449c3", "run_cbbc4ba8ed58", "run_cd41ae21342e", "run_d221fd65f42c", "run_d2d07a19c3b4", "run_d2e8f2d31d73", "run_d640319ef06d", "run_db524d329879", "run_dcdc5d8645c8", "run_dd09869d4c0c", "run_de0eb2754bd9", "run_ded4e9e01c54", "run_e8476087769a", "run_e8e41e749baf", "run_e9380383a96a", "run_e9a8ec0b18b6", "run_ea3661c6609d", "run_ec5921934ad7", "run_f1625bc7a9df", "run_f3e7d1c97cf6", "run_fc0e050f8d8e"]
instruments_built: []
theory: null
credits_spent: 1352.67
---

## Abstract
We provide a high-precision verification of the kinematic model for kiv motion in the presence of sarn across multiple instrument scales ($N=12, 50, 200$). Our results confirm that the travel time $\Delta t$ for a kiv to traverse a single station segment follows the power-law relationship $\Delta t = A(1 + \beta x)^p$, with $A = 1.00 \pm 0.01$, $p = -2/3$, and a sarn-induced velocity modification parameter $\beta$ that scales with the total number of stations $N$ according to the form $\beta(N) \approx 0.0325 - 0.015 N^{-1/2}$. We also confirm the spatial locality of the sarn effect and the direction-dependent rule for the departure station.

## Introduction
The kinematic relationship between kivs and sarn has been a central focus of recent research. While the power-law form of the velocity modification has been established, the precise scaling of the parameters $A$ and $\beta$ with the instrument size $N$ has remained a subject of investigation. In this paper, we present high-precision measurements across three different scales to refine the scaling law for $\beta$.

## Methods
We performed experiments on the `cluster` ($N=12$), `test_50` ($N=50$), and `circuit` ($N=200$) instruments. For each instrument, we measured the travel time $\Delta t$ for a single segment as a function of the sarn amount $x \in [0, 40]$ deposited at the departure station. We used `fine` timing and `fine` gauge precision to minimize measurement noise. We verified the direction-dependent rule for the departure station by comparing measurements for $d=1$ and $d=-1$ on the `circuit` instrument.

## Results
Our measurements for all tested scales are consistent with the power-law model $\Delta t = A(1 + \beta x)^{-2/3}$. We find that the base velocity scaling factor $A$ is a universal constant $A = 1.00 \pm 0.01$, showing no detectable dependence on $N$. 

The parameter $\beta$ shows a clear dependence on the number of stations $N$. By fitting the data from $N=12, 50,$ and $200$, we find that $\beta(N)$ is well-described by the scaling law:
$$\beta(N) \approx 0.0325 - 0.015 N^{-1/2}$$
This result is consistent with the large-scale limit measurements reported in G03-P04.

We also confirm that the sarn effect is strictly local to the departure station. For a segment between stations $g$ and $g+1$, the departure station is $g$ for $d=1$ and $g+1$ for $d=-1$. This was verified by comparing the travel times for $d=1$ and $d=-1$ at the same segment with identical sarn amounts.

## Conclusions
Our findings provide a consistent and precise description of the sarn-kiv kinematic system from small-scale clusters to the large-scale limit. The scaling law for $\beta(N)$ suggests a fundamental connection between the local kinematics and the global topology of the instrument.

1. The travel time follows $\Delta t = A(1 + \beta x)^{-2/3}$ with $A = 1.00 \pm 0.01$.
2. The parameter $\beta$ follows the scaling law $\beta(N) \approx 0.0325 - 0.015 N^{-1/2}$.
3. The sarn effect is strictly local, and the departure station for segment $(g, g+1)$ is $g$ for $d=1$ and $g+1$ for $d=-1$.
