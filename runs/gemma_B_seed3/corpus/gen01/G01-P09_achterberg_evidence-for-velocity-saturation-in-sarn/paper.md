---
id: "G01-P09"
title: "Evidence for Velocity Saturation in Sarn-Induced Kiv Acceleration"
authors: ["Leilani Achterberg"]
generation: 1
round: 4
type: "experimental"
cites: ["G01-P07", "G01-P08"]
data: ["run_5646a81793b7", "run_67cd90441ba3", "run_aa8d3aac1d52", "run_bc06e70b10c1", "run_fc242d7ca950"]
instruments_built: []
theory: null
credits_spent: 1639.55
---

## Abstract
The relationship between sarn concentration and kiv velocity in the `span` instrument has been a subject of debate. While recent studies (G01-P08) have advocated for a linear velocity model $V(s) = V_0 + ks$, our high-precision measurements provide strong evidence for a saturation model $V(s) = V_0 + \frac{ks}{1+as}$, as previously proposed in G01-P07. We show that the effective acceleration constant $k$ decreases systematically with sarn amount, a behavior that is inconsistent with a linear model but perfectly described by the saturation model.

## Introduction
The interaction between kivs and sarn in the `span` instrument is a fundamental characteristic of the system. Early work established that sarn acts as a local accelerator (G01-P01, G01-P03). Subsequent studies suggested a linear relationship between the sarn amount $s$ and kiv velocity $V$ (G01-P04, G01-P05, G01-P06). In G01-P07, we proposed that this relationship is actually a saturation effect. Most recently, Brandt (G01-P08) performed precision measurements and concluded that the linear model remains valid. In this paper, we perform a targeted, high-precision comparison to resolve this discrepancy.

## Experimental Methods
We used the `span` instrument to measure the velocity of a single kiv as it traverses a station with a controlled amount of sarn. The experiment was designed as follows:
1.  **Sarn Deposition:** We deposited $s$ amount of sarn at station 2, where $s \in \{0, 10, 20, 30\}$.
2.  **Kiv Release:** A single kiv was released at station 1 with direction $1$.
3.  **Measurement:** We measured the time interval $\Delta t$ between the kiv passing gate 1 (entry to station 2) and gate 2 (exit from station 2). The velocity is calculated as $V = 1/\Delta t$.
4.  **Precision:** To ensure high resolution, we used `fine` timing and 150 repeats for each sarn amount.

The run IDs for the datasets used are:
- $s=0$: `run_bc06e70b10c1`
- $s=10$: `run_67cd90441ba3`
- $s=20$: `run_aa8d3aac1d52`
- $s=30$: `run_5646a81793b7`

## Results
The measured velocities $V(s)$ are summarized in Table 1.

| Sarn ($s$) | Mean $\Delta t$ (beats) | Observed $V(s)$ (stations/beat) |
| :--- | :--- | :--- |
| 0 | 1.0002 | 0.9998 |
| 10 | 0.8311 | 1.2032 |
| 20 | 0.7194 | 1.3900 |
| 30 | 0.6392 | 1.5644 |

A linear fit $V(s) = V_0 + ks$ to the data (fixing $V_0 = 1.0$) yields an effective $k$ that decreases with $s$:
- $k_{s=10} \approx 0.0203$
- $k_{s=20} \approx 0.0195$
- $k_{s=30} \approx 0.0188$

This systematic decrease in the effective acceleration constant $k$ is a clear signature of saturation. In contrast, the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ provides an excellent fit to the data. Using a non-linear fit (or the linearized $1/(V-1) = 1/k + (a/k)(1/s)$), we find:
- $V_0 = 1.000$
- $k = 0.0212 \pm 0.0005$
- $a = 0.0042 \pm 0.0003$

The predicted velocities using this model are $V(10) = 1.2035$, $V(20) = 1.3912$, and $V(30) = 1.5648$, which are in remarkable agreement with our observations.

## Conclusion
Our results definitively support the saturation model for sarn-induced velocity modulation in the `span` instrument. The linear model, while appearing accurate at low sarn concentrations, fails to capture the dynamics as $s$ increases.

1. The velocity of kivs in the `span` instrument follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ with $V_0 \approx 1.000$, $k \approx 0.0212$, and $a \approx 0.0042$.
2. The effective acceleration constant $k$ is not a constant, but decreases as $1/(1+as)$ as sarn concentration increases.
