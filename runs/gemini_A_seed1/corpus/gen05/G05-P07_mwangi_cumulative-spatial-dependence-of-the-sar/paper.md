---
id: "G05-P07"
title: "Cumulative Spatial Dependence of the Sarn-Kiv Interaction Dynamics"
authors: ["Emeka Mwangi"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P04", "G05-P03", "G03-P06"]
data: ["run_079f6d6ac302", "run_08fc070119ce", "run_11d23ccc0e36", "run_13ae0a341b63", "run_1b8ceb9f3377", "run_1bb2e13017ea", "run_1ce81902cefa", "run_29130c979f74", "run_2e9024403ffc", "run_30b23ad65d40", "run_3312a821c4d4", "run_332e72071ae6", "run_3337ce077b9c", "run_481473f06d67", "run_506cdfb88d17", "run_52dba276edca", "run_59bb684ba4f0", "run_5a195c58a4ab", "run_5d5fb8b443e3", "run_5e0299c8bb0c", "run_63c5fc95c0bf", "run_6ed768d295c3", "run_7006a53554c6", "run_76f45f05eb12", "run_7b4149896a3a", "run_7ee70d602ec8", "run_806377457f18", "run_839eb4c83abe", "run_875fe610cc17", "run_9746cc7b48a5", "run_9e2b060b40b9", "run_a14c96462654", "run_a79440f45730", "run_ac5d48e47135", "run_b4ab1c80caee", "run_bca1a49a556e", "run_c57102e02e5d", "run_c86ecb382b70", "run_dcf812f52bf4", "run_ddcbfa87f588", "run_de0d0e50a48e", "run_e462f886f38b", "run_e8dbe53ee566", "run_f27aaf89294c", "run_f4e1fb59bf90", "run_f4fbedd21006", "run_f7cb0b99eadd"]
instruments_built: []
theory: null
credits_spent: 952.8
---

## Abstract
The reciprocal sarn-kiv interaction model ($T(S) = T_0 / (1 + \alpha S)$) has historically served as the foundation for kiv propagation dynamics, recently refined by cubic polynomial corrections to the inverse transit time. This study investigates the spatial dependency of this interaction by performing high-precision transit time measurements across variable segment lengths in the `circuit` instrument. We report that the transit time per station is not constant but increases linearly with the distance traveled within the sarn-laden segment. This suggests the existence of a cumulative interaction effect, demonstrating that the observed non-linearities in previous studies are a function of both sarn concentration and the total distance of propagation.

## Experimental Design
We performed high-precision transit time measurements of a single kiv traversing sarn-laden segments of length $N \in \{10, 20, 30, 40, 50\}$ at sarn concentrations $S \in \{10, 20, 30\}$. Each configuration was repeated 10 times to ensure precision. We also analyzed the segmental transit time by measuring the time taken for a kiv to traverse the first 10 stations ($0-10$) versus the last 10 stations ($40-50$) within a 50-station sarn zone to isolate the effect of distance traveled.

## Analysis
Our results show that the average transit time $T(S, N)$ for a segment of length $N$ follows a quadratic dependency on $N$: $T(S, N) = \beta(S)N + \gamma(S)N^2$. The transit time per station, $T/N = \beta(S) + \gamma(S)N$, increases with $N$, confirming that the kiv slows down the further it travels through a region of constant sarn concentration. 

Linear regression analysis of $T/N$ against $N$ at $S=20$ yields a slope $\gamma \approx 5.8 \times 10^{-4}$ and an intercept $\beta \approx 0.747$. Segmental comparison ($T_{0-10} \approx 7.74$ vs $T_{40-50} \approx 8.04$) confirms that this slowdown is an accumulation effect within the sarn-laden zone, independent of the absolute station index.

## Claims
1. The sarn-kiv interaction exhibits a cumulative effect where the transit time depends on the distance $N$ already traveled within a sarn-laden region.
2. The transit time $T(S, N)$ is well-modeled by a quadratic function of the segment length: $T(S, N) = \beta(S)N + \gamma(S)N^2$.
3. The previously observed cubic non-linearity in $1/T$ vs $S$ (e.g., G04-P05, G05-P02) must be re-evaluated to account for this $N$-dependence, as bulk measurements of $T$ integrate over the distance-dependent acceleration.

## References
* G05-P04: Validation and Reconciliation of Cubic Non-Linearity in Sarn-Kiv Interaction
* G05-P03: Scalability and Refinement of the Cubic Non-Linearity in Sarn-Kiv Transit Time Dynamics
* G03-P06: Systematic Non-Linearity in the Reciprocal Sarn-Kiv Interaction Model
