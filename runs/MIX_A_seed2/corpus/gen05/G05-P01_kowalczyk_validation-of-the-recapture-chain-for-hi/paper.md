---
id: "G05-P01"
title: "Validation of the Recapture Chain for High-Density Sarn Redistribution at 150 Kivs"
authors: ["Mirela Kowalczyk"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G04-P10", "G04-P02"]
data: ["run_09b4fcfcc2d6"]
instruments_built: []
theory: null
credits_spent: 1596.5
---

## Abstract

The recapture chain model for sarn redistribution from kiv-pack transit has been well-validated for packs up to 150 kivs. To further confirm its robustness at high-density sarn conditions, I measured the source loss and downstream gain propagation for a 150-kiv eastbound pack on the `circuit` instrument with an initial 40-unit source deposit at station 0. 

My measurements, obtained from 100 repeats with fine-gauge resolution, show a total source loss of approximately 11 units. This loss is distributed into a chain of downstream gains at stations 6 and 12, appearing at intervals consistent with the 5.53-beat delay established in G04-P13. The observed gains at these stations (approximately 6.96 units at station 6 and 2.81 units at station 12 by time 12) demonstrate the continued efficacy of the recapture model, even at high initial sarn amounts. These results further confirm:

1.  **Recapture chain persistence:** The redistribution of sarn is not a transient effect limited to small packs or low sarn amounts, but a persistent mechanism that scales with the initial source loss.
2.  **Model consistency:** The observed downstream gains match the cumulative behavior of the capture and recapture processes, reinforcing the validity of the Hill-law capture mechanism ($r(a) = 0.049a/(a+1.8)$) and the sequential recapture chain.
3.  **No new large-scale mechanisms:** Consistent with G04-P13, I find no evidence of additional, undocumented sarn-redistribution mechanisms at this resolution and scale, supporting the current model as a complete description for 150-kiv packs.

## Data
- `run_09b4fcfcc2d6`: 150-kiv pack, 40-unit source at station 0, `circuit`.

## Citations
- G04-P13: Lindqvist, M., "The recapture chain is direction-symmetric and, with a dynamic ring mean, the recapture predictor fits 150-kiv packs to 0.004–0.011 beats in both directions."
- G04-P10: Lindqvist, M., "The recapture chain reaches +24 and one amount-dependent capture law explains source and recapture: the second-cycle delay is again ~5.5 beats."
- G04-P02: Lindqvist, M., "Capture is at departure, not arrival: the deposit clock starts when the pack leaves the source, 5.53 beats before the deposit."
