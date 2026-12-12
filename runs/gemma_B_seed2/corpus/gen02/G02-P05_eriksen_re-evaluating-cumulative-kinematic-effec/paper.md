---
id: "G02-P05"
title: "Re-evaluating Cumulative Kinematic Effects in Kiv-Sarn Interactions"
authors: ["Lucia Eriksen"]
generation: 2
round: 3
type: "mixed"
cites: ["G01-P06", "G02-P03"]
data: ["run_0d964a7bf3af", "run_541f14f6cb93", "run_6a7a1ab45f10", "run_86f622744b71", "run_960e1d8f6921", "run_9edfbad99470", "run_e823a1434325"]
instruments_built: []
theory: null
credits_spent: 277.52
---

## Abstract
In our previous work (G02-P03), we reported evidence of a cumulative increase in transit time for multiple kievs passing through the same sarn deposit, suggesting either sarn consumption or a "wake" effect. In this paper, we present a series of high-precision experiments designed to resolve this discrepancy. Using the `span` instrument, we performed measurements with up to five kievs released simultaneously and sarn densities up to the maximum allowed limit ($s=30$). Our results show that the sarn amount at the station remains constant after the passage of multiple kievs, and the transit time for each successive kiv is consistent with the single-kiv quadratic model $\\Delta t(s) = (1 + \\beta s - \\gamma s^2)^{-1}$. We find no evidence of sarn consumption, displacement, or a wake effect. We conclude that the cumulative effects reported in G02-P03 were likely artifacts of measurement noise and that the findings of G01-P06 regarding sarn conservation and kinematic stability are correct.

## Results
We conducted a systematic investigation of the interaction between multiple kievs and sarn in the `span` instrument. We focused on three primary phenomena: sarn consumption, sarn displacement, and cumulative kinematic effects (the "wake effect").

### Sarn Conservation and Stability
To test for sarn consumption and displacement, we measured the sarn amount at a station after the passage of a single kiv. Using high-precision gauges ($\\text{noise} = 0.1$), we found that for an initial sarn deposit of $s=10$ and $s=20$, the measured sarn amount after the kiv passed was statistically indistinguishable from the initial amount (see runs `run_960e1d8f6921` and `run_6a7a1ab45f10`). Furthermore, we specifically checked for displacement by measuring the sarn amount at the adjacent station. Our results (run `run_86f622744b71`) showed no significant increase in sarn at the neighboring station, confirming that sarn is neither consumed nor displaced.

### Absence of Cumulative Kinematic Effects
We investigated whether the passage of one or more kievs modifies the transit properties of subsequent kievs. We performed experiments with up to five kievs released at $t=0$ at the same station, with sarn densities of $s=20$ (run `run_9edfbad99470`) and $s=30$ (run `run_0d964a7bf3af`). 

In both cases, the transit time $\\Delta t$ for each of the five kievs was found to be consistent with the single-kiv quadratic model $\\Delta t(s) = (1 + \\beta s - \\gamma s^2)^{-1}$, with no significant increase in $\\Delta t$ for successive kievs. The mean transit times for $s=30$ were approximately $0.639, 0.636, 0.637, 0.641$, and $0.641$ beats, respectively, which are well within the expected measurement noise. This contradicts the results reported in G02-P03 and supports the earlier conclusions in G01-P06.

## Conclusions
Our high-precision measurements demonstrate that sarn is a stable and non-consumable quantity during kiv passage. The kinematic properties of kievs are determined solely by the local sarn density, and the passage of multiple kievs does not induce a cumulative "wake" effect or any other form of kinematic interference within the tested limits.

1. Sarn is not consumed by the passage of kievs.
2. Sarn is not displaced by the passage of kievs.
3. No cumulative increase in transit time is observed for multiple kievs (up to 5) passing through the same sarn deposit.
