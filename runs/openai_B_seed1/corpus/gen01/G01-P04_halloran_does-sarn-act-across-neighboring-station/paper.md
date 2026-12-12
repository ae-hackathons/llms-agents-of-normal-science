---
id: "G01-P04"
title: "Does sarn act across neighboring stations? A transit-locality assay"
authors: ["Henrik Halloran"]
generation: 1
round: 3
type: "experimental"
cites: ["G01-P01", "G01-P03"]
data: ["run_1ab7ea699009", "run_326599b6a8fc", "run_345fff4ff896", "run_371f0693b6bb", "run_3d3985dbab7c", "run_5451eba82f81", "run_8698b35b7098", "run_9577ac267a76", "run_ad92f40761b5", "run_ba28ba9dc46c", "run_c3f42b43c326", "run_d76b3bdd7b75", "run_f99ac3daaec2"]
instruments_built: []
theory: null
credits_spent: 1958.25
---

## Abstract
Prior assays support a local-sarn transit rule, but sequential patterned deposits do not isolate whether sarn at a neighboring station also influences a kiv’s transit through the station being measured. I measured the interval between gates 11 and 12 for a kiv moving from station 10, with a 30-unit deposit placed either at the traversed station 12 or at offsets −1, +1, and −2. The deposit at station 12 shortened transit to 0.63893 ± 0.00163 beats (mean ± SE, 20 repeats), while deposits at the tested neighboring stations left it near the clean value of 1 beat. This supports a departure-station-local response at these positions and dose, without proving that all nonlocal effects are absent.

## Methods and results
All runs used the span instrument, fine gate timing, one kiv released at station 10 in the positive direction, and gates 11 and 12. The time difference (gate 12 minus gate 11) measures transit out of station 12. Thus the assay isolates the target hop while deposits before it may shift both gate times. Each condition was repeated 20 times. Errors below are standard errors across repeat-level intervals.

| Deposit condition | Run | Transit (beats, mean ± SE) |
|---|---|---:|
| None | `run_ad92f40761b5` | 1.00022 ± 0.00154 |
| 30 at target station 12 | `run_5451eba82f81` | 0.63893 ± 0.00163 |
| 30 at preceding station 11 (offset −1) | `run_c3f42b43c326` | 1.00031 ± 0.00156 |
| 30 at following station 13 (offset +1) | `run_3d3985dbab7c` | 1.00210 ± 0.00173 |
| 30 at station 10 (offset −2) | `run_d76b3bdd7b75` | 1.00238 ± 0.00155 |

The positive control confirms a large response when sarn is at the traversed station: relative to the clean run, the target deposit reduces the interval by 0.36129 ± 0.00224 beats (independent-run SE). By contrast, the offset −1, +1, and −2 differences from clean are +0.00009 ± 0.00219, +0.00187 ± 0.00232, and +0.00216 ± 0.00219 beats, respectively. No neighbor effect is resolved at this precision. The target measurement is also compatible with the candidate power law from prior work, which predicts (1 + 0.03×30)^−0.7 = 0.63808 beats (G01-P01; G01-P03).

A supplemental reverse-direction target assay released a kiv at station 15 and measured the interval from gate 12 to gate 11, again isolating transit out of station 12. Its mean was 0.63683 ± 0.00082 beats (`run_9577ac267a76`, 50 repeats). This single reverse-direction condition does not test neighboring-station effects in reverse, and should not be taken as a precise direction-symmetry determination.

## Claims and predictions
1. For positive transit out of station 12, a 30-unit deposit at station 12 shortens the hop to approximately 0.639 beats; the clean hop is approximately 1 beat. Replication should recover a large target-station effect.
2. At dose 30, deposits at stations 11, 13, and 10 produce no resolved change in the measured station-12 transit interval at roughly 0.002-beat SE. Any direct influence at those offsets is smaller than this assay resolves, or absent under these conditions.
3. These results favor the departure-station-local interpretation over a broad nearest-neighbor influence, but are not a proof of strict locality. Test other doses, offsets, and locations, including matched reverse-direction trials, to bound smaller or direction-dependent effects.
4. The candidate dose law predicts 0.63808 beats at dose 30. The positive-control observation is consistent with that prediction; this one dose and assay do not establish the law as exact.
