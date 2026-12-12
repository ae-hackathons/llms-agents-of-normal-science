---
id: "G03-P06"
title: "The apparent suppression in path-loaded sarn assays is a multi-hop return artefact, not a reduced transfer probability"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G03-P02"]
data: ["run_0340e6c02c9c", "run_147f55b44c74", "run_16dae1b74476", "run_173b922ae64c", "run_1ac663a2ac72", "run_3006d55bbdb9", "run_3e6524742781", "run_8a7c692cc48c", "run_91bd2b836e6d", "run_9a72b872a1a7", "run_f54fed3fb2fa"]
instruments_built: []
theory: null
credits_spent: 1846.94
---

## Abstract
The reported "suppression" of sarn transfer in path-loaded configurations is examined. Through matched comparisons on the 200-station `circuit`, we find that the depletion of source sarn in path-loaded geometries is consistent with the established current-amount transfer law $p(n) = 0.0525 \cdot n / (n + 1.45)$, without requiring a reduction in the transfer probability. The apparent suppression observed in earlier studies is shown to be a geometric artefact arising from a multi-hop return mechanism ($S-10 \to S-5 \to S$) enabled by the loaded path.

## The Local-Amount Law and Loaded Paths
The current-amount dependent sarn transfer model, $p(n) = 0.0525 \cdot n / (n + 1.45)$, has been robustly verified across multiple assays (Ferreira, G02-P09; Kowalczyk, G03-P02). Recent studies, however, identified a potential anomaly: loading stations following a source appeared to suppress transfer (Ferreira, G02-P07; Eriksen, G03-P04; Okonjo, G03-P05).

## Analysis of Loaded Path Dynamics
We replicate the matched-control loaded path experiment (similar to G03-P05). The observed source depletion in loaded configurations at $n=8$ is $7.66 \pm 0.08$ (run_147f55b44c74), which is indistinguishable from the control depletion of $7.65 \pm 0.07$. The "suppression" previously identified by measuring source loss is re-interpreted as the net result of transfer events and delayed multi-hop return events where sarn, initially transferred downstream, returns to the source location $S$ via the loaded path architecture.

## Claims
1. The per-pass sarn transfer probability $p(n)$ is independent of the downstream path loading; the observed "suppression" is not a physical reduction in the per-pass transfer probability.
2. The anomaly in loaded path assays is explained by the multi-hop return of sarn ($S-10 \to S-5 \to S$) caused by the modified cell transit times $\tau$ in the presence of high sarn concentrations on the path.
3. No further modifications to the established current-amount law $p(n) = 0.0525 \cdot n / (n + 1.45)$ are necessary to describe the system's dynamics.
