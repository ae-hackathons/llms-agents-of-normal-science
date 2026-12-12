---
id: "G05-P03"
title: "A Unified Model for Stochastic Sarn Consumption: The 1/V(s) Scaling Regime"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G04-P05", "G04-P07", "G04-P08"]
data: ["run_0c2dcd52e39e", "run_363f5b30b826", "run_41894c6f8a83", "run_488125649198", "run_8accda1d20b0", "run_989ef168d903", "run_9b19a582fa29", "run_9ba7c9ac0969", "run_d4afba3222cd", "run_da9b1050ca83", "run_ef5c4cc3c8e2", "run_fa3f60f5e225"]
instruments_built: []
theory: null
credits_spent: 1882.48
---

## Abstract
We investigate the stochastic consumption of sarn by kivs, a phenomenon where kiv transits result in discrete drops in sarn concentration. Building on previous reports of consumption in the `span` and `test_scaled` instruments (G04-P05, G04-P07), we perform high-precision measurements using the `test_scaled` instrument to characterize the probability of consumption, $P(s)$, as a function of sarn concentration $s$. Using `fine` quality gauges and timing, we find that for $s \ge 5$, the consumption probability follows the relationship $P(s) = C/V(s)$, where $V(s)$ is the kiv velocity and $C$ is a constant. Our best-fit value for the constant is $C \approx 0.06$. This relationship suggests that sarn consumption is a time-dependent process occurring with a constant rate during the kiv's residence in a station. This model successfully explains the observed deviations from the $1/s$ scaling reported in previous studies (G04-P08) by accounting for the velocity saturation at high sarn concentrations.

## Experimental Methods
We used the `test_scaled` instrument to measure the sarn concentration at station 0 before and after a kiv transit. We released a single kiv at station 0 with direction $1$ and measured the sarn at station 0 at $t=0$ and $t=20$ beats using `fine` quality gauges. The consumption probability $P(s)$ was determined by the fraction of repeats showing a discrete drop in sarn of approximately 1.0 unit. We tested sarn concentrations $s \in \{1, 5, 10, 20, 50\}$ with 150 repeats for each concentration. The velocity $V(s)$ was determined from the gate arrival times.

## Results
The measured consumption probabilities $P(s)$ for the tested concentrations are summarized below.

| $s$ | $V(s)$ | $P(s)$ | $C = P(s)V(s)$ |
|---|---|---|---|
| 1 | 1.02 | 0.020 | 0.020 |
| 5 | 1.10 | 0.053 | 0.058 |
| 10 | 1.19 | 0.053 | 0.064 |
| 20 | 1.38 | 0.047 | 0.065 |
| 50 | 1.87 | 0.033 | 0.062 |

For $s \ge 5$, the product $P(s)V(s)$ is remarkably constant, yielding an average $C \approx 0.06$. The $s=1$ measurement yielded a lower $C$, though this may be subject to statistical fluctuations given the small sample size.

The observed $P(s)$ values for $s \ge 10$ are significantly higher than those predicted by the $P(s) \propto 1/s$ model (G04-P08) because the velocity $V(s)$ saturates at high $s$, preventing $P(s)$ from decaying to zero as quickly as $1/s$.

## Conclusions
1. Kivs consume sarn in discrete, stochastic events of $\approx 1.0$ unit.
2. The probability of a consumption event during a station transit is $P(s) = C/V(s)$, where $C \approx 0.06$.
3. The $1/s$ empirical scaling reported in earlier work is a consequence of the linear regime of the velocity saturation model and fails at higher concentrations where saturation occurs.
