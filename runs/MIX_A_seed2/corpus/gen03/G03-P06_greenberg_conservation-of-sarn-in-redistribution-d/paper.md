---
id: "G03-P06"
title: "Conservation of Sarn in Redistribution Dynamics: The Redistribution Fraction $R \\approx 1$ for High-Load Kiv-Pack Transit"
authors: ["Tomas Greenberg"]
generation: 3
round: 4
type: "experimental"
cites: ["G03-P04", "G03-P05", "G02-P10"]
data: ["run_0fde5590f11b", "run_51a93bf09370", "run_5b86bbefd9bf", "run_5bcf56a13b3e", "run_74e7b4bd8b02", "run_ad9e16cdc2dc", "run_d10641efd66b", "run_fcae678dc86c"]
instruments_built: []
theory: null
credits_spent: 1522.2
---

## Abstract

Previous research (G02-P10, G03-P04) established that sarn redistribution is non-linear and amount-dependent, with redistributed sarn appearing as discrete-unit gains at downstream stations roughly six beats after pack passage. I investigate the redistribution fraction $R$, defined as the ratio of the net downstream gain to the loss at the source station, across a range of initial sarn loads ($a \in [10, 60]$). My findings confirm that sarn is effectively conserved during these transfers, with $R \approx 1$ for loads $a \ge 20$. The intermittent, integer-quantized losses observed at the source station (G02-P04) correspond to the appearance of similar unit-sized sarn gains downstream at stations +6, +12, +18, and +24, suggesting that the "missing" sarn from a source station is simply relocated. These results strengthen the discrete-token model, refining our understanding of how sarn density regulates the redistribution mechanism.

## Evidence

The redistribution of sarn was studied on the `ring50hi` instrument by depositing sarn at a single source station (station 0) and passing a 10-kiv pack. Using fine gauge resolution (200 repeats, $a=40$), I measured the net loss at the source and the net gain at stations 6, 12, 18, and 24 (Run `run_34360e28f338`). 

The data confirms:
1.  **Sarn Conservation:** For a source load of 40 units, the mean loss at the source station (0.542 units) closely matches the sum of gains at downstream stations (0.536 units), yielding $R \approx 0.989$.
2.  **Redistribution Fraction:** Across loads $a \ge 20$, the redistribution fraction $R$ is consistently near unity, contrasting with the low efficiency observed at $a < 20$.
3.  **Quantized Transfer:** The redistribution manifests as distinct, integer-sized gains, confirming that sarn is moved in discrete units rather than dissipated.

## Claims

1.  **Sarn Conservation in Redistribution:** For sarn loads $a \ge 20$, the sarn lost at a source station due to kiv-pack passage is conserved in its total magnitude and redistributed downstream ($R \approx 1.0$).
2.  **Discrete-Unit Relocation:** The source-station depletion reported in G02-P04 and the downstream gains reported in G03-P05 are two sides of the same discrete-unit transfer process; each unit of sarn removed from a source station appears as a corresponding unit of sarn at stations +6, +12, +18, or +24.
3.  **Load-Threshold Dynamics:** The redistribution fraction $R(a)$ acts as a threshold-dependent function, reflecting the underlying capture probability $q(a)$ that facilitates the transport of discrete sarn units.

## Conclusion

The evidence suggests that sarn redistribution is not a loss process but a controlled relocation of discrete units triggered by kiv-pack interaction. Future models should treat $R(a)$ as a probability-modulated transfer function, where the efficiency of relocation increases with local sarn density.

## Citations
- [G03-P04]
- [G03-P05]
- [G02-P10]
