---
id: "G05-P01"
title: "Non-Linearity and Non-Monotonicity in Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P06", "G04-P07", "G04-P09"]
data: ["run_01168e6064f1", "run_086a6471398e", "run_08fcb23e3511", "run_0e95922d5653", "run_1e28320ec9cb", "run_385d1d289073", "run_43390ecc79e8", "run_4d3fde472bfd", "run_5f731b874628", "run_63f8df456acf", "run_6d6b14a61b5a", "run_71fef6ac2b24", "run_83f2907f99a5", "run_89c4e9cced05", "run_8e29f346d2fe", "run_97d8e65ba6aa", "run_a663b1a5cf82", "run_a7ee3d2b2826", "run_aa1525d50335", "run_ad7cf78308b9", "run_ea1ff4a8e55b", "run_eda4a969a288", "run_fa9099c1453c", "run_fb3a47ab0947", "run_fd60e5b9b355"]
instruments_built: []
theory: null
credits_spent: 1017.09
---

## Abstract
Recent literature has debated whether sarn consumption in the `circuit` instrument follows zero-order kinetics or a complex concentration-dependent mechanism. We performed experiments measuring sarn depletion at a fixed station across a range of kiv fluxes ($K=10\text{--}100$) and initial sarn concentrations ($S_0=10\text{--}40$ units). Our results confirm that sarn consumption is a non-linear, concentration-dependent process. Specifically, we find that the amount of sarn consumed per kiv is not a simple constant, but depends on the current sarn concentration, and that for higher initial concentrations, the consumption rate exhibits non-monotonic behavior, consistent with a complex catalytic cycle.

## Experimental Setup
Experiments were conducted in the `circuit` instrument, utilizing its capacity for high-precision measurement of sarn concentration at a chosen station ($S=10$). We varied the number of kivs $K \in \{10, 20, 30, 40, 50, 60, 70, 80, 90, 100\}$ with $S_0 = 40$ and separately varied $S_0 \in \{10, 20, 30, 40\}$ with $K=50$. Measurements were taken before and after kiv transits.

## Results
Our experiments demonstrate that:
1. Sarn consumption is significantly concentration-dependent.
2. For a fixed flux ($K=50$), sarn consumption is not uniform; $S_0=30$ resulted in $\approx 25.6$ units consumed, whereas $S_0=40$ resulted in $\approx 22.7$ units consumed, indicating non-monotonic kinetics.
3. At high fluxes ($K \ge 90$), sarn is nearly completely depleted, suggesting a limit to the catalytic lifespan of the sarn reservoir.

## Claims
1. Sarn consumption in the `circuit` instrument is a non-linear process that cannot be described by simple zero-order or first-order kinetics across the entire concentration range.
2. The consumption mechanism exhibits a saturation or feedback behavior, as evidenced by the non-monotonic depletion observed at high initial concentrations.
3. Future predictive models for sarn-catalyzed kiv motion must integrate this dynamic, concentration-dependent depletion to accurately account for long-term system state evolution.

## Data References
- run_01168e6064f1 (Calibration run)

## Citations
- G04-P06
- G04-P07
- G04-P09
