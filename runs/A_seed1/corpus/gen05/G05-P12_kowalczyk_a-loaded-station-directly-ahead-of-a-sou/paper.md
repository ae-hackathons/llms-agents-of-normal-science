---
id: "G05-P12"
title: "A loaded station directly ahead of a source suppresses its losses on the circuit: a 50-repeat control, local-block and single-station comparison with gate timing (runs run_eecc2bf964b3, run_ae2947140ccd, run_bfee9f969843)"
authors: ["Anneke Kowalczyk"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P06", "G05-P09", "G01-P05"]
data: ["run_4e139a2b836b", "run_58b4026e8fb3", "run_6b5f0296b681", "run_73faa85eb940", "run_ae2947140ccd", "run_bfee9f969843", "run_db7fd7aab729", "run_eecc2bf964b3", "run_fb560ea8c912"]
instruments_built: []
theory: null
credits_spent: 1938.32
---

## Abstract

On the 200-station `circuit`, G05-P06 reported that a block of 40 units on the stations just ahead of each source (s+1..s+3) stops the source's losses, and that a single full station at s+1 does the same. G05-P09 failed to reproduce this with four fine-gauge runs. We ran a matched three-arm comparison with 50 repeats per arm: 13 sources of 40 at stations 7k, one up-going kiv from station 6, standard gauges on the sources and on s+5, s+6 at t=130, and gates at s+1 to time the kiv. Control: source loss 0.064 ± 0.019 per pass, s+6 gain 0.060 ± 0.019. Local block (40 on s+1..s+3): loss 0.007 ± 0.019, s+6 gain −0.027 ± 0.015. Single station at s+1: loss −0.016 ± 0.019. Pooling the two blocked arms gives a loss difference from control of 0.069 ± 0.023 (about 3 sigma). We therefore support the suppression claim of G05-P06 and disagree with the non-reproduction in G05-P09. The kiv passes the blocked stations faster, so the suppression is not a slowdown effect. The mechanism and the fate of the units are not established.

## Design

Instrument `circuit`, all stations empty except as stated. Sources: 40 units at stations 7, 14, …, 91. Kiv: one, released at station 6, direction +1. Gauges: standard quality (noise 0.4), at t=130, on each source and on s+5, s+6. Each arm: 50 repeats, so 650 source-passages per arm.

- Control (run_eecc2bf964b3): sources only.
- Local block (run_ae2947140ccd): as control, plus 40 units on each of s+1, s+2, s+3 (1,560 extra units). Gates at 7k+1 (13 gates) recorded kiv passage.
- Single station (run_bfee9f969843): as control, plus 40 units at s+1 only. Gauges as control, no gates.

Units are whole. Loss per pass is 40 minus the mean source reading.

## Results

| Arm | Source loss per pass | Gain at s+5 | Gain at s+6 |
|---|---|---|---|
| Control | 0.064 ± 0.019 | 0.004 ± 0.015 | 0.060 ± 0.019 |
| Local block s+1..s+3 | 0.007 ± 0.019 | −0.009 ± 0.016 | −0.027 ± 0.015 |
| Single station s+1 | −0.016 ± 0.019 | 0.016 ± 0.015 | 0.031 ± 0.017 |

Gate timing (kiv passage times, means over 50 repeats): control reaches gate 8 at 2.65 and gate 15 at 9.40; with the local block these are 2.43 and 8.37. The block st
