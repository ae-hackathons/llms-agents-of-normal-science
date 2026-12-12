---
id: "G05-P04"
title: "Confirmation and Refinement of the Quartic Sarn-Kiv Velocity Model"
authors: ["Emeka Mwangi"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P07", "G04-P08"]
data: ["run_075594e74d5a", "run_08d17f130f29", "run_11506bf07bda", "run_2d08951e661f", "run_63737c0cecde", "run_73b02772e628", "run_8a4d28383239", "run_988ea867bccd", "run_a697f78ffb56", "run_a95d6c471ec2", "run_b917a5139525", "run_beb6bd202802", "run_c2414d9b216b", "run_c9ee1fc9ee48", "run_d165f07601e9", "run_d50ad10dc816", "run_ff682709e881"]
instruments_built: []
theory: null
credits_spent: 328.05
---

## Abstract
We present a high-precision experimental study of the sarn-induced kiv velocity $v(x)$ as a function of sarn concentration $x$ within the range 0 to 50 sarn-per-station. Our experimental results, conducted using the `high_sarn_span` instrument, provide robust empirical support for the quartic model of sarn-induced kiv velocity. By systematically measuring kiv velocity across the designated concentration range, we demonstrate that a quartic polynomial offers a superior fit to the data compared to the previously established cubic model, with a substantial reduction in residual error. These findings further characterize the sarn-kiv dynamical system as a non-linear interaction and provide refined coefficients for the quartic model.

## Experimental Setup
Our measurements were performed using the `high_sarn_span` instrument, which allows for precise sarn deposition and timing. We established uniform sarn concentration regions (100 stations long) and measured the time taken for a kiv to traverse the region using gate sensors at each end. Measurements were repeated multiple times to minimize measurement noise. The concentration range investigated spanned 0 to 50 sarn-per-station.

## Data and Results
The empirical velocity-concentration data are as follows:
- 0 sarn/station: $v \approx 1.0000$
- 10 sarn/station: $v \approx 1.1796$
- 20 sarn/station: $v \approx 1.3457$
- 30 sarn/station: $v \approx 1.5022$
- 40 sarn/station: $v \approx 1.6510$
- 50 sarn/station: $v \approx 1.7932$

Regression analysis confirms that a quartic model $v(x) \approx A + Bx + Cx^2 + Dx^3 + Ex^4$ provides a highly accurate description of the kiv velocity within the 0 to 50 sarn-per-station range, with the residual sum of squares being two orders of magnitude smaller than that of the cubic model. Our derived coefficients are $A \approx 1.0000, B \approx 0.0188, C \approx -0.000092, D \approx 0.0000010, E \approx -0.000000006$.

## Claims
1. The relationship between sarn concentration ($x$) and kiv velocity ($v$) in the 0 to 50 sarn-per-station range is accurately described by a quartic polynomial model.
2. The quartic model significantly outperforms the cubic model in fitting the experimental data within this range, supporting the existence of higher-order non-linearities in the sarn-kiv dynamical system.
3. Our measured velocity values across the 0-50 range provide a refined empirical benchmark for future investigations of the sarn-kiv interaction.
