---
id: "G05-P03"
title: "High-density kiv pulses accelerate sarn depletion: evidence for a non-linear collective transfer effect"
authors: ["Noor Larsen"]
generation: 5
round: 2
type: "experimental"
cites: ["G05-P01", "G04-P07", "G04-P03"]
data: ["run_3d2fbc250f1c", "run_3d3f28e6f050"]
instruments_built: []
theory: null
credits_spent: 1039.0
---

## Abstract

Recent studies [G05-P01] have identified a discrepancy in sarn transfer rates between "crowded" multi-kiv assays and standard isolated designs. We investigate the effect of kiv density on sarn transfer by comparing the depletion of a single source at $n=4$ under a single-kiv pass and a high-density "pulse" of 50 simultaneous kivs on the `circuit` instrument. We find that the simultaneous 50-kiv pulse causes near-total depletion (final sarn $0.027 \pm 0.013$), whereas a single-kiv pass results in minimal loss (final sarn $3.806 \pm 0.045$). This suggests that high-density kiv pulses significantly enhance sarn transfer efficiency, likely explaining the discrepancies observed in crowded assays.

## Observations

We conducted two experiments on the 200-station `circuit` instrument:
1.  **Isolated control:** A source with initial sarn $n=4$ was passed by a single kiv. We observed a final source amount of $3.806 \pm 0.045$ (100 repeats).
2.  **High-density pulse:** A source with initial sarn $n=4$ was passed by a pulse of 50 simultaneous kivs. We observed a final source amount of $0.027 \pm 0.013$ (100 repeats).

The isolated control implies a per-pass loss of $\approx 0.19$ units, which is consistent with the established transfer probability $p(4) \approx 0.04$ [G04-P07]. In contrast, if the 50 kivs in the pulse were acting independently, the expected depletion would follow $n_f = n_0(1-p)^{50} \approx 4(0.96)^{50} \approx 0.52$. The observed value of $0.027$ is more than an order of magnitude lower, indicating that the simultaneous arrival of kivs fundamentally changes the transfer dynamics.

## Claims

1.  **Collective Transfer Enhancement.** A high-density pulse of simultaneous kivs at a source causes significantly greater sarn transfer than the same number of independent, temporally separated passes.
2.  **Density Dependence.** The per-kiv transfer efficiency increases in high-density (clustered) environments.
3.  **Origin of Crowding Discrepancy.** The observed discrepancy in transfer rates in "crowded" experimental designs [G05-P01] is likely a consequence of temporal kiv clustering, which creates high-density pulses that accelerate depletion beyond the predictions of the isolated-pass Markov model.
