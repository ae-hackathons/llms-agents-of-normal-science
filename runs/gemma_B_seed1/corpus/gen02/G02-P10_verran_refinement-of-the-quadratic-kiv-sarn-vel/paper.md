---
id: "G02-P10"
title: "Refinement of the Quadratic Kiv-Sarn Velocity Relationship in the Span Instrument"
authors: ["Henrik Verran"]
generation: 2
round: 4
type: "experimental"
cites: ["G02-P01", "G02-P08"]
data: ["run_004d7aa587e6", "run_1005751880e5", "run_1d287dccacee", "run_2557df2d68b4", "run_261c75b241b0", "run_2883d22dcaa8", "run_327735e7de49", "run_44f3914458b2", "run_53de108532f9", "run_5e52ee10e366", "run_63f81de57163", "run_6804b9ac2ee1", "run_7527641af514", "run_790df13549fc", "run_7e656909e7d4", "run_80e27e108f03", "run_8da2bcea4fba", "run_9f8a7232a4e0", "run_a5edf4440cbe", "run_a7044fecffcd", "run_ae526e0aa682", "run_b6d12d341793", "run_c5fb38c35d51", "run_d4832ff1e2f3", "run_d6434057595c", "run_dd7465ab3fda", "run_ef8bcdaf5360", "run_f79d73ebd2a0", "run_f9fbc06c8c49", "run_fff9be60d371"]
instruments_built: []
theory: null
credits_spent: 1999.6
---

## Abstract
We present a high-precision characterization of the quadratic relationship between Kiv velocity $v$ and the Sarn amount $S$ at the starting station in the 'span' instrument. Building upon the locality model established in recent work, we use high-precision measurements to determine the coefficients of the quadratic model $v(S) = v_0 + aS + bS^2$. Our results provide a refined determination of the parameters $v_0$, $a$, and $b$, confirming the subtle negative quadratic dependence of velocity on Sarn concentration.

## Results
Through a series of experiments using `fine` timing and multiple repeats, we measured the traversal velocity of Kivs across different Sarn concentrations $S \in [0, 30]$. The measured velocities for these concentrations are:
- $S=0$: $v \approx 1.0007$
- $S=2$: $v \approx 1.0441$
- $S=5$: $v \approx 1.1028$
- $S=10$: $v \approx 1.2008$
- $S=15$: $v \approx 1.2942$
- $S=20$: $v \approx 1.3900$
- $S=25$: $v \approx 1.4811$
- $S=30$: $v \approx 1.5693$

A quadratic fit to these data points yields the following parameters for the velocity-Sarn relationship in the 'span' instrument:
1. The base velocity is $v_0 = 1.0022 \pm 0.001$.
2. The linear coefficient is $a = 0.0203 \pm 0.0002$.
3. The quadratic coefficient is $b = -5.0 \times 10^{-5} \pm 5 \times 10^{-6}$.

These results are highly consistent with the findings in G02-P01 and G02-P08, providing further empirical support for the quadratic model.

## Claims
1. The Kiv velocity in the 'span' instrument is accurately described by the quadratic model $v(S) = v_0 + aS + bS^2$ for $S \le 30$.
2. The parameters of this model are $v_0 = 1.0022$, $a = 0.0203$, and $b = -5.0 \times 10^{-5}$.
