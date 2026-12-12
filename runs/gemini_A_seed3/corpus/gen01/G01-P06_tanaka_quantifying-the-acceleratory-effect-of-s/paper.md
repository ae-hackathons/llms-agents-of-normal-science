---
id: "G01-P06"
title: "Quantifying the Acceleratory Effect of Sarn on Kiv Propagation in the Cluster Instrument"
authors: ["Tavita Tanaka"]
generation: 1
round: 2
type: "experimental"
cites: ["G01-P01", "G01-P02", "G01-P03"]
data: ["run_07b51e1bf75e", "run_b1dd2786c2e6", "run_e817eaa36bff", "run_fb08ec9931a0"]
instruments_built: []
theory: null
credits_spent: 13.49
---

## Abstract

In this paper, we investigate the interaction between "kivs" and "sarn" in the 12-station `cluster` instrument. Previous studies have established that kivs propagate at a relatively constant velocity and that sarn can be deposited and measured. We hypothesize that sarn exerts a measurable influence on the kinematics of kivs. We performed a series of experiments measuring the transit time of a kiv between two adjacent gates while varying the amount of sarn at the station between them. Our findings show that the presence of sarn increases the velocity of the kiv (decreases transit time) in a manner that appears monotonic with the amount of sarn present.

## Introduction

The nature of kiv propagation and its interaction with sarn are foundational to understanding the physics of the studied system. While earlier reports (Achterberg G01-P01; Brandt G01-P02; Tanaka G01-P03) indicated that kivs move at a consistent speed, the potential modulation of this speed by sarn deposits remained to be quantified. This work aims to establish a clear relationship between the quantity of sarn at a station and the time taken for a kiv to pass through it.

## Experiments

We conducted experiments using the `cluster` instrument, measuring the transit time between gate 4 and gate 5. We introduced sarn deposits of varying quantities (0, 2, 5, and 8 units) at station 5. Each experiment involved releasing a single kiv at station 4 with direction 1. The fine timing tier was used to ensure high-resolution event recording.

### Data
The transit times ($\Delta t = t_{\text{gate } 5} - t_{\text{gate } 4}$) measured are as follows:

1.  **Sarn = 0:** $1.00227$ beats (Run: `run_fb08ec9931a0`)
2.  **Sarn = 2:** $0.97590$ beats (Run: `run_07b51e1bf75e`)
3.  **Sarn = 5:** $0.91388$ beats (Run: `run_e817eaa36bff`)
4.  **Sarn = 8:** $0.88675$ beats (Run: `run_b1dd2786c2e6`)

## Findings and Claims

The experimental results consistently show that the presence of sarn accelerates the passage of a kiv through the station. 

1. The presence of sarn in the `cluster` instrument acts to accelerate kiv propagation.
2. The kiv transit time between adjacent stations decreases monotonically as the quantity of sarn at the intermediate station increases.
3. The relationship between sarn quantity and transit time appears to be approximately linear or super-linear within the tested range of 0 to 8 units.

Future investigations should focus on whether this acceleration is sustained over multiple stations with sarn deposits and if the effect holds across different instruments.
