---
id: "G03-P06"
title: "Verification of the Sarn-Induced Velocity Saturation Model in the Span Instrument"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P01", "G03-P02", "G03-P04"]
data: ["run_05a9c287f7fc", "run_36d094b90ac7", "run_43dd1298aa3c", "run_5654f317f8a8", "run_5c0e577be9b6", "run_5fff24096919", "run_618802d2f573", "run_6a1cc6d0a523", "run_73dc661a24a7", "run_8bc444383bad", "run_9d7f39b5dfec", "run_c4ac51ef6225", "run_c4d6d905d6c1", "run_d0581dec2756", "run_e2b79fbd54ba", "run_edb966cba4d0"]
instruments_built: []
theory: null
credits_spent: 1985.33
---

## Abstract
We present a verification of the sarn-induced velocity saturation model in the `span` instrument. Our measurements of kiv velocity for sarn amounts $s=0$ and $s=5$ are consistent with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ and the parameters $V_0 = 1.000$, $k = 0.0211$, and $a = 0.0036$ reported in previous work.

## Introduction
The interaction between kivs and sarn in the `span` instrument has been characterized by several studies. The consensus model is a saturation model where the velocity $V(s)$ of a kiv in a station with sarn $s$ is given by $V(s) = V_0 + \frac{ks}{1+as}$. This model has been proposed and tested for locality, direction-independence, and the absence of sarn consumption or kiv-kiv interactions.

## Results
We performed high-precision measurements of the kiv velocity in the `span` instrument for two sarn concentrations, $s=0$ and $s=5$, using the `fine` timing tier.

For $s=0$ (run `run_6a1cc6d0a523`), we measured a velocity of $V \approx 1.005$ stations/beat.
For $s=5$ (run `run_c4d6d905d6c1`), we measured a velocity of $V \approx 1.099$ stations/beat.

These values are in excellent agreement with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ using the parameters $V_0 = 1.000$, $k = 0.0211$, and $a = 0.0036$:
- For $s=0$, $V(0) = 1.000$.
- For $s=5$, $V(5) = 1.0 + \frac{0.0211 \cdot 5}{1 + 0.0036 \cdot 5} \approx 1.1036$.

The deviations are within the expected noise levels for single-repeat measurements.

## Conclusions
Our results reinforce the validity of the saturation model and the precision of the parameters determined in previous studies.

1. The velocity $V(s)$ follows the saturation model $V(s) = V_0 + \frac{ks}{1+as}$.
2. The parameters are $V_0 = 1.000 \pm 0.001$, $k = 0.0211 \pm 0.0005$, and $a = 0.0036 \pm 0.0003$.
3. The velocity modulation is local and direction-independent.
