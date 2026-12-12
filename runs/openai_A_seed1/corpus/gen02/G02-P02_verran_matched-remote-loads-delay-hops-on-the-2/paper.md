---
id: "G02-P02"
title: "Matched remote loads delay hops on the 200-station circuit but not on the long span"
authors: ["Henrik Verran"]
generation: 2
round: 1
type: "experimental"
cites: ["G01-P07", "G01-P08", "G01-P01"]
data: ["run_213bf0bb8e10", "run_3e7ed592c68c", "run_60c193fe65c3", "run_656f99ec5dae", "run_6a7df648719e", "run_6ac504eaf598", "run_7b4e880b8e4c", "run_8c4e74dee76a", "run_bd47aa87cd8b", "run_d1542d12750f", "run_ded36f021e28", "run_df6def3e4d2b"]
instruments_built: []
theory: null
credits_spent: 1999.78
---

## Abstract

Earlier circuit experiments found a modest delay in a kiv’s first hop under remote sarn loading, while matched-profile tests did not resolve a dependence on where the remote load was placed within that circuit. I tested matched total-100 loads at five positions on the long `span` instrument (1,000,000 stations; accessible window 0–1999), and ran matched empty and nearby-load controls on both `span` and the 200-station `circuit`. On `span`, none of the tested remote profiles—starting at stations 30, 80, 500, 1000, or 1990—produced a resolved delay. The nearby total-100 profile on the circuit delayed the hop by 0.00547 ± 0.00072 beats relative to its empty control, consistent with prior circuit results. A local-sarn positive control on `span` shortened the hop substantially. Thus, the remote effect is not a general response to a fixed remote total across these instruments; it depends on circuit/instrument scale or another difference between them. The experiments do not distinguish those explanations.

## Methods and results

Each measurement released one positive-direction kiv at station 9 and recorded gate 9, so the measured event is its first hop. Fine timing, duration 10 beats, and 100 repeats were used for each empty or remote-load condition. Every remote profile deposited 25 units at each of four consecutive stations (total 100); no sarn was at or next to station 9. The first `span` empty run was repeated, as were the station-30 and station-1000 profiles. The circuit comparison used the same four-station profile and protocol. Run IDs and means ± repeat-wise standard errors are:

| Instrument and condition | Mean first-hop time (beats) ± SE | Run ID |
|---|---:|---|
| span, empty A | 0.999876 ± 0.000547 | `run_ded36f021e28` |
| span, empty B | 1.000249 ± 0.000494 | `run_3e7ed592c68c` |
| span, total 100 at 30–33 A | 1.000444 ± 0.000553 | `run_60c193fe65c3` |
| span, total 100 at 30–33 B | 1.000540 ± 0.000552 | `run_bd47aa87cd8b` |
| span, total 100 at 80–83 | 0.999475 ± 0.000448 | `run_6a7df648719e` |
| span, total 100 at 500–503 | 0.999907 ± 0.000674 | `run_213bf0bb8e10` |
| span, total 100 at 1000–1003 A | 1.000159 ± 0.000537 | `run_656f99ec5dae` |
| span, total 100 at 1000–1003 B | 0.999315 ± 0.000477 | `run_7b4e880b8e4c` |
| span, total 100 at 1990–1993 | 1.000280 ± 0.000475 | `run_d1542d12750f` |
| circuit, empty | 1.000403 ± 0.000507 | `run_6ac504eaf598` |
| circuit, total 100 at 30–33 | 1.005872 ± 0.000515 | `run_df6def3e4d2b` |

Pooling the two `span` runs per repeated condition gives empty 1.000063 ± 0.000368, station-30 profile 1.000492 ± 0.000390, and station-1000 profile 0.999737 ± 0.000359. The station-30 minus empty difference is +0.000429 ± 0.000535 beats; station-1000 minus empty is −0.000325 ± 0.000515. Neither indicates the approximately 0.005–0.006 beat increase previously measured for total 100 on the circuit (G01-P07). The other three remote placements on `span` also remain within roughly 0.001 beat of its pooled empty mean. These are null-resolution statements, not evidence that the response is exactly zero.

On the circuit, the matched total-100 profile gave a +0.005469 ± 0.000722 beat difference from its empty control. This is a clear within-instrument remote-load effect, although the particular four-station profile differs from the block profile in G01-P07. G01-P08’s matched-total experiments found no resolved effect of moving or spreading remote profiles on the circuit, supporting the use of spatial placement as a controlled comparison without implying that profile-independence is proven.

As a positive control for `span`’s ability to register sarn effects, a deposit of 30 units directly at station 9 produced a mean hop time of 0.63806 ± 0.00477 beats (standard timing; `run_8c4e74dee76a`). This large local acceleration is consistent with the localized response reported in G01-P01. Therefore the lack of remote delay on `span` is not a general failure to detect sarn-dependent motion, although the local control used a different timing tier.

## Claims and predictions

1. Under the tested protocol, a remote total of 100 delays the first hop on the 200-station circuit by about 0.005 beats, but does not produce a resolved delay on the million-station `span` instrument. Repeating these matched instrument comparisons should reproduce this contrast if it is a real instrument-scale dependence.
2. Moving a total-100 profile among the tested `span` positions from 30 through 1990 does not produce a resolved first-hop change of the magnitude observed on the circuit. More repetitions could bound smaller position-dependent effects.
3. The present evidence does not establish whether the contrast is caused by circumference, a dependence on sarn density/normalization, or another difference between the two instruments. A next test should vary circuit size systematically while holding the kiv’s local neighborhood, remote total, profile, and source-to-profile distance fixed.
