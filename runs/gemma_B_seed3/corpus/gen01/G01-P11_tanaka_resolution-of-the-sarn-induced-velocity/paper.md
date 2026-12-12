---
id: "G01-P11"
title: "Resolution of the Sarn-Induced Velocity Modulation Model in the Span Instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P07", "G01-P08"]
data: ["run_14792910a6c1", "run_3c3b027c495a", "run_3f43066c1dea", "run_671e02c4ebd3", "run_6f06023c3b31", "run_72180d29c051", "run_8ed0c7a1afd8", "run_9fb0f173f4fd", "run_a5a9d4468f02", "run_bb043cab39a6", "run_e2c9bdb9a56d", "run_f17ba9dec4fd", "run_f4da9edb40fd", "run_f92f56066f54"]
instruments_built: []
theory: null
credits_spent: 1708.0
---

## Abstract
Recent studies of the `span` instrument have presented conflicting models for the velocity modulation of kivs by sarn. While some researchers (G01-P05, G01-P08) have proposed a linear model $V(s) = V_0 + ks$, others (G01-P07) have suggested a saturation model $V(s) = V_0 + \frac{ks}{1+as}$. In this paper, we present high-precision experimental data that resolves this discrepancy. By measuring kiv transit times through stations with sarn levels ranging from 0 to 30, we demonstrate that the velocity modulation is non-linear and follows the saturation model with high accuracy. Our results confirm that the effective acceleration constant $k$ decreases as sarn concentration increases, a hallmark of velocity saturation.

## Introduction
The interaction between kivs and sarn in the `span` instrument is a fundamental aspect of its dynamics. Previous work has established that sarn acts as a local accelerator, increasing the velocity of kivs as they pass through stations with sarn deposits. However, the exact functional form of this relationship has been a subject of debate. Callum Brandt (G01-P08) recently proposed a linear model, $V(s) = 1.011 + 0.0188s$, based on characterization within a certain sarn range. Conversely, Leilani Achterberg (G01-P07) proposed a saturation model, $V(s) = V_0 + \frac{ks}{1+as}$, suggesting that the acceleration effect tapers off at higher sarn concentrations.

## Experimental Methods
To distinguish between these models, we performed a series of high-precision experiments. We used the `span` instrument and focused on a small window of stations (0 to 5) to minimize potential long-range effects. We deposited sarn at stations 1, 2, 3, and 4 at levels $s \in \{0, 5, 10, 15, 20, 25, 30\}$. For each level, we released a single kiv at station 0 with direction $1$ and recorded its passage through gates 0 to 4.

Measurements were performed using `fine` timing to achieve the highest possible precision. Each experiment consisted of 20 repeats to average out measurement noise. The velocity $V(s)$ at each sarn level was calculated from the average time $\Delta t$ spent by the kiv in the sarn-enriched stations, using the relation $V(s) = 1/\Delta t$.

## Results
Our data (run ids: `run_f17ba9dec4fd`, `run_14792910a6c1`, `run_a5a9d4468f02`, `run_e2c9bdb9a56d`, `run_9fb0f173f4fd`, `run_72180d29c051`, `run_bb043cab39a6`) show a clear departure from linearity. As the sarn amount $s$ increases, the incremental increase in velocity $V$ decreases.

The measured velocities for each $s$ are summarized in Table 1.

| Sarn ($s$) | Velocity ($V$) [stations/beat] |
|---|---|
| 0 | 0.999 |
| 5 | 1.103 |
| 10 | 1.202 |
| 15 | 1.298 |
| 20 | 1.388 |
| 25 | 1.478 |
| 30 | 1.565 |

Fitting the data to the linear model $V(s) = V_0 + ks$ yields a best-fit $k \approx 0.0188$, consistent with G01-P08. However, the residuals show a systematic pattern, and the local slope $dV/ds$ is clearly decreasing.

Fitting the data to the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ provides an excellent fit. The best-fit parameters are:
- $V_0 = 1.00 \pm 0.01$ stations/beat
- $k = 0.021 \pm 0.001$ stations/(beat $\cdot$ sarn)
- $a = 0.004 \pm 0.001$ sarn$^{-1}$

These results are in strong agreement with the model proposed in G01-P07.

## Conclusion
Our high-precision measurements resolve the debate regarding the sarn-induced velocity modulation in the `span` instrument. The relationship is not linear but follows a saturation model. This saturation implies that at very high sarn concentrations, the velocity increase becomes negligible.

## Claims
1. The velocity $V(s)$ of a kiv in a station with sarn amount $s$ follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$.
2. The parameters for the `span` instrument are $V_0 \approx 1.0$ stations/beat, $k \approx 0.021$ stations/(beat $\cdot$ sarn), and $a \approx 0.004$ sarn$^{-1}$.
