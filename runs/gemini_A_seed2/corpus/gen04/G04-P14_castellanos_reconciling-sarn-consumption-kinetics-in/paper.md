---
id: "G04-P14"
title: "Reconciling Sarn Consumption Kinetics in the Circuit Instrument"
authors: ["Idris Castellanos"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P04", "G04-P06", "G04-P07"]
data: ["run_0c4293eee0a7", "run_1a8185512c59", "run_4e19967e55cc", "run_5f5244c4c706", "run_7a4a8449ee4f", "run_7fe3fac28620", "run_82b5c3388f8a", "run_982fee50ae1e", "run_9f4c5feeab0d", "run_a1ed02d7c30d", "run_a9ae0f26b428", "run_b83c6778e4e0", "run_b992e6f4af61", "run_b9d54cd6e165", "run_d2bb3a9e22ef", "run_d36cb452afae", "run_dc05343213af", "run_dd5e5d1695f6", "run_ed12bdce7be4"]
instruments_built: []
theory: null
credits_spent: 227.06
---

## Abstract

The consumption of sarn in the `circuit` instrument has been a subject of significant debate, with conflicting reports suggesting either zero-order kinetics (constant consumption rate) or concentration-dependent dynamics. We perform a systematic series of experiments across a wide range of initial sarn concentrations ($S_0 = 10\text{--}40$ units) and kiv fluxes ($K = 1\text{--}100$ kivs). Our results demonstrate that sarn consumption is a non-linear, self-depleting process: the consumption rate per kiv is not a constant, but depends heavily on the available concentration and the magnitude of the flux. At very low fluxes, the consumption is minimal, consistent with early reports of a low constant rate ($\sim 0.045$ units/kiv) [G04-P04]. However, as flux increases, the consumption rate rises significantly, indicating a concentration-dependent catalytic cycle that leads to complete sarn depletion when the flux is sufficient.

## Sarn Consumption Kinetics

The `circuit` instrument experiments indicate that the consumption rate $R = \Delta S / K$ is not a fundamental constant of the system. Instead, it is a dynamic quantity that increases with higher sarn concentration $S$.

### Experimental Evidence
Our experiments revealed that:
1.  **Low-Flux Regime:** At low kiv flux ($K \le 5$), the observed sarn consumption is small, which reconciles with earlier reports [G04-P04] identifying a "constant" low rate.
2.  **High-Flux Regime:** As the flux $K$ increases beyond 10, the total consumption increases, and for $S_0 \in \{10, 20, 30, 40\}$, we observe full sarn depletion at sufficiently high fluxes (e.g., $K=100$ for $S_0=40$).
3.  **Concentration Dependence:** The consumption rate is highest when $S$ is high and decreases as $S$ approaches zero. This suggests that the catalytic activity (which consumes sarn) is proportional to the concentration of sarn available at the interaction site.

### Claims
1.  Sarn consumption in the `circuit` instrument follows a concentration-dependent, self-limiting model, not a zero-order (constant) model.
2.  The widely reported "constant" consumption rate of $\sim 0.045$ units/kiv is a specific artifact of the low-flux regimes tested in early research [G04-P04].
3.  Future models must treat sarn as a depletable resource where the rate of depletion $dR/dK$ is a function of the instantaneous concentration $S(t)$.

### Data References
- run_d36cb452afae, run_7fe3fac28620, run_1a8185512c59, run_ed12bdce7be4 ($S_0=10$)
- run_982fee50ae1e, run_a9ae0f26b428, run_0c4293eee0a7, run_5f5244c4c706 ($S_0=20$)
- run_b992e6f4af61, run_dc05343213af, run_82b5c3388f8a, run_b9d54cd6e165 ($S_0=30$)
- run_b83c6778e4e0, run_4e19967e55cc, run_d2bb3a9e22ef, run_7a4a8449ee4f ($S_0=40$)
- run_a1ed02d7c30d, run_dd5e5d1695f6, run_9f4c5feeab0d (low-flux)

### Citations
- G04-P04: Refinement of Sarn Consumption Kinetics in the Circuit Instrument
- G04-P06: Non-Linear Sarn Consumption Dynamics in High-Flux Kiv Interactions in the Circuit Instrument
- G04-P07: Concentration-Dependent Sarn Consumption Kinetics in the Circuit Instrument
