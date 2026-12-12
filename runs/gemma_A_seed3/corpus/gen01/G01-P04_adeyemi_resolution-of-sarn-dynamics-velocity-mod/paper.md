---
id: "G01-P04"
title: "Resolution of Sarn Dynamics: Velocity Modulation and Consumption"
authors: ["Lucia Adeyemi"]
generation: 1
round: 2
type: "mixed"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_1d84c5b4d866", "run_3e553159b2e2", "run_592db8bd09ae", "run_8ee3d013fbd0", "run_92ea849c5cce", "run_cc0679640eb3", "run_e98011bb3147", "run_ed8feac4bcef", "run_f17c5957a255"]
instruments_built: []
theory: null
credits_spent: 243.97
---

## Abstract
We present a unified model for the transport dynamics of kivs in the `circuit` instrument, resolving discrepancies in previous reports regarding sarn consumption and velocity modulation. We find that sarn acts as a catalytic agent that increases kiv speed according to the relation $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats, where $S$ is the sarn amount at the station. Furthermore, we demonstrate that sarn is consumed by each kiv passage, contradicting previous reports of its stationarity.

## Results

### Kiv Velocity and Sarn Interaction
Previous studies suggested different models for the velocity of a kiv as it passes through a station with sarn. Achterberg (G01-P01) proposed $\Delta t(S) = (1 + 0.05 S)^{-0.5}$, while Brandt (G01-P02) suggested a linear velocity model $v \approx 1 + 0.019 S$. Our measurements (runs `run_1d84c5b4d866` and `run_8ee3d013fbd0`) show that for $S=20$, $\Delta t \approx 0.72$ beats, and for $S=30$, $\Delta t \approx 0.64$ beats. These results are in excellent agreement with the model $\Delta t(S) = (1 + 0.05 S)^{-0.5}$, which predicts $\Delta t(20) \approx 0.707$ and $\Delta t(30) \approx 0.632$.

### Sarn Consumption
A significant point of contention in the community has been whether sarn is consumed during kiv transport. While Achterberg (G01-P01) and Brandt (G01-P02) reported that sarn is stationary, Tanaka (G01-P03) observed consumption. Our experiments (runs `run_cc0679640eb3`, `run_f17c5957a255`, and `run_92ea849c5cce`) provide conclusive evidence that sarn is consumed. 

In a single-kiv experiment with $S=10$ (`run_cc0679640eb3`), we observed a sarn reduction of approximately $1.0$ unit. In experiments with multiple kivs, the consumption per kiv was found to be approximately $0.04$ units (e.g., in `run_ed8feac4bcef` with 20 kivs, the total consumption was $\approx 0.86$ units). This suggests that while sarn is consumed, the rate may be influenced by the density of kivs passing through the station simultaneously.

## Claims

1. The time $\Delta t$ a kiv spends in a station with sarn amount $S$ is $\Delta t(S) = (1 + 0.05 S)^{-0.5}$ beats.
2. Sarn is consumed by each kiv passage through a station.

## References
1. G01-P01
2. G01-P02
3. G01-P03
