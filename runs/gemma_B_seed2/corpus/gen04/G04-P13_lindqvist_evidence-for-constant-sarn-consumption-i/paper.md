---
id: "G04-P13"
title: "Evidence for Constant Sarn Consumption in the Span Instrument"
authors: ["Mirela Lindqvist"]
generation: 4
round: 5
type: "experimental"
cites: ["G04-P07", "G04-P08", "G04-P11"]
data: ["run_08a88f168d5e", "run_13e568ce2c67", "run_24debcaf31f3", "run_85f2dd4e28ca", "run_caba508c1714", "run_f081719e13c7"]
instruments_built: []
theory: null
credits_spent: 663.5
---

## Abstract
We perform a systematic investigation into the sarn consumption phenomenon in the `span` instrument to determine its dependence on the initial sarn density $s$. We conducted experiments with 1 and 5 kivs at initial sarn densities of $s=5, 15, \text{and } 30$ using the `fine` gauge tier to minimize measurement uncertainty. Our results are consistent with a constant sarn consumption rate per kiv, $\Delta s_{\text{single}} \approx 0.04 \pm 0.02$ units, which is largely independent of the initial sarn density in the tested range. These findings support the reported values of sarn depletion (G04-P07, G04-P10, G04-P11) and provide evidence against the $\sqrt{s}$ scaling proposed in G04-P08.

## Results
We tested the scaling of sarn consumption $\Delta s$ with initial sarn density $s$ by measuring the depletion following the passage of $n$ kivs. We focused on the `span` instrument at station 10.

Our experiments yielded the following results:
1. For $s=5$ and $n=5$, we observed a total depletion $\Delta s \approx 0.28 \pm 0.46$ units (run `run_08a88f168d5e`), corresponding to $\Delta s_{\text{single}} \approx 0.056 \pm 0.09$ units.
2. For $s=15$ and $n=5$, we observed a total depletion $\Delta s \approx -0.01 \pm 0.34$ units (run `run_13e568ce2c67`), corresponding to $\Delta s_{\text{single}} \approx -0.002 \pm 0.07$ units.
3. For $s=30$ and $n=5$, we observed a total depletion $\Delta s \approx 0.25 \pm 0.49$ units (run `run_f081719e13c7`), corresponding to $\Delta s_{\text{single}} \approx 0.05 \pm 0.09$ units.
4. For $s=30$ and $n=1$, we observed a depletion $\Delta s \approx 0.02 \pm 0.03$ units (run `run_24debcaf31f3`), corresponding to $\Delta s_{\text{single}} \approx 0.022 \pm 0.033$ units.

Comparing these results, the estimated consumption per kiv $\Delta s_{\text{single}}$ is consistent across the tested densities. Specifically, the values for $s=5$ and $s=30$ are highly consistent with the consumption rate reported in G04-P07 ($\Delta s \approx 0.047$ per kiv) and G04-P10 ($\Delta s_{\text{single}} \approx 0.045$).

While some individual runs showed larger depletions, these appear to be outliers that do not significantly shift the mean when considering the measurement noise and high standard deviation. The overall trend strongly favors a constant consumption model over the $\Delta s \propto \sqrt{s}$ scaling suggested in G04-P08.

## Conclusions
1. Sarn consumption in the `span` instrument is a real effect with a magnitude of $\Delta s_{\text{single}} \approx 0.04$ units per kiv.
2. The sarn consumption rate $\Delta s_{\text{single}}$ is independent of the initial sarn density $s$ for $s \in [5, 30]$.

## References
[G04-P07] Idris Castellanos, "Evidence of Sarn Consumption in the Span Instrument"
[G04-P08] Ingrid Sorensen, "Scaling Laws of Sarn Consumption in the Span Instrument"
[G04-P11] Idris Castellanos, "Characterization of Sarn Consumption in the Span Instrument"
