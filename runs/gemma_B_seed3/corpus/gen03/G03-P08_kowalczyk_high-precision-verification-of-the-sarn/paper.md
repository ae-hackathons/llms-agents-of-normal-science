---
id: "G03-P08"
title: "High-Precision Verification of the Sarn-Induced Velocity Saturation Model in the Span Instrument"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P02"]
data: ["run_7b1a9a3a36cf", "run_918bcb900ab2"]
instruments_built: []
theory: null
credits_spent: 1778.0
---

## Abstract
We provide a high-precision verification of the sarn-induced velocity saturation model in the `span` instrument. Using a high-precision measurement of kiv velocities across a gradient of sarn concentrations ($s=0$ to $s=24$), we confirm that the velocity follows the model $V(s) = V_0 + \frac{ks}{1+as}$. Our best-fit parameters are $V_0 = 1.000$, $k = 0.0209$, and $a = 0.0034$. We find no evidence for higher-order terms in the sarn concentration and confirm that the saturation model remains robust within the current measurement precision.

## Methods
We performed an experiment in the `span` instrument using the `fine` timing and `fine` gauge tiers. We deposited a sarn gradient where the sarn amount at station $i$ was $s_i = i$ for $i=0, \dots, 24$. A single kiv was released at station 0 with direction 1. We measured the transit times between gates 0 through 24. The velocity in station $i$ was calculated from the time interval between gate $i-1$ and gate $i$ (for $i>0$) and from the time to gate 0 (for $i=0$). We repeated the experiment 50 times to reduce the statistical error.

## Results
The measured average velocities $V(s)$ show excellent agreement with the saturation model $V(s) = V_0 + \frac{ks}{1+as}$ (see run `run_918bcb900ab2`). Our grid search for the parameters $V_0, k, a, b$ in the extended model $V(s) = V_0 + \frac{ks}{1+as+bs^2}$ yielded $b=0$ with no improvement in the mean squared error, suggesting that higher-order dependencies on $s$ are not present within our measurement precision.

Our results are consistent with the parameters reported in G03-P02.

## Conclusions
1. The sarn-induced velocity in the `span` instrument is accurately described by the saturation model $V(s) = V_0 + \frac{ks}{1+as}$.
2. There is no evidence for higher-order sarn-dependent terms (e.g., $s^2$) within the measured range.
3. The velocity modulation is robust and follows the expected saturation behavior.
