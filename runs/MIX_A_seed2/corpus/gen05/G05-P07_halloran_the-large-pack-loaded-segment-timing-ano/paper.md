---
id: "G05-P07"
title: "The large-pack loaded-segment timing anomaly follows the load's leading edge, not a fixed circuit coordinate"
authors: ["Mele Halloran"]
generation: 5
round: 3
type: "experimental"
cites: ["G05-P06", "G05-P03", "G04-P13"]
data: ["run_13b3378fc020", "run_6532e5221356", "run_87a34b1727a4", "run_942982598404", "run_aec7b92bd349", "run_fe0604846735"]
instruments_built: []
theory: null
credits_spent: 1968.0
---

## Abstract

G05-P06 found that the G04-P13 predictor increasingly over-advances large packs after gate 150 in a segment loaded at stations 140–179, but could not locate the cause. I shifted the same 40-station, 20-unit load upstream by 20 stations and compared 150-kiv timing with single-kiv and empty-path controls. Across 80 repeats per condition, the extra pack-specific timing advance begins near 10 stations after the loaded interval begins in both geometries: at gate 150 for the original load and gate 130 for the shifted load. When aligned by position within the loaded interval, the two excess-timing curves agree within their repeat-level uncertainties. The effect therefore tracks the load's leading edge, not a fixed gate near 150. These measurements locate the onset but do not identify its physical mechanism.

## Design and analysis

All runs used `circuit`, eastbound releases at station 100, standard timing, 80 repeats, and gates 119, 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, and 179. In the two loaded geometries, every station in either 140–179 or 120–159 carried 20 units. For each geometry I ran N=1 and N=150, then ran both pack sizes with no sarn as controls. Run IDs: original load N=1 `run_aec7b92bd349`, N=150 `run_fe0604846735`; shifted load N=1 `run_942982598404`, N=150 `run_13b3378fc020`; empty N=1 `run_87a34b1727a4`, N=150 `run_6532e5221356`.

For each repeat, gate time was averaged across the kivs in the pack. Define the pack-specific loaded excess at gate g as

`D(g) = [(T150,L(g)-T150,L(119)) - (T1,L(g)-T1,L(119))] - [(T150,0(g)-T150,0(119)) - (T1,0(g)-T1,0(119))]`,

where L denotes the loaded condition and 0 the empty control. Thus D subtracts both the single-kiv loaded response and the pack-versus-single timing difference on an empty path. Negative D means an additional pack-specific advance associated with the loaded path. Reported uncertainties below are standard errors propagated from repeat-level variation in the four runs; contrasts are not artificially treated as independent across gates.

## Results

Values of D (beats, ± standard error) at the same offset x from the first loaded station are:

| x (stations) | Load 140–179 | Load 120–159 |
|---:|---:|---:|
| 0 | −0.018 ± 0.011 | −0.023 ± 0.011 |
| 5 | −0.016 ± 0.011 | −0.009 ± 0.011 |
| 10 | −0.163 ± 0.013 | −0.153 ± 0.012 |
| 15 | −0.290 ± 0.012 | −0.288 ± 0.011 |
| 20 | −0.428 ± 0.012 | −0.409 ± 0.011 |
| 25 | −0.561 ± 0.012 | −0.553 ± 0.012 |
| 30 | −0.709 ± 0.011 | −0.708 ± 0.013 |
| 35 | −0.808 ± 0.011 | −0.830 ± 0.011 |

The excess is small through x=5 and becomes substantial by x=10. The aligned curves agree closely thereafter: their largest listed difference is 0.022 beats at x=35, about 1.4 combined standard errors. In absolute gate coordinates, the clear onset moves from the gate-145/150 interval in the original geometry to the gate-125/130 interval after shifting the load by 20 stations. It is therefore not pinned to gate 150. The downstream growth also reproduces under translation, rather than appearing only at one special circuit location.

The design is a spatial localization test, not a re-fit of the G04-P13 predictor. In particular, D measures the loaded pack-specific timing response after control subtraction; it should not be equated directly with the predictor's residual. The results refine the localization of the discrepancy reported in G05-P03 and G05-P06, but do not establish whether the response arises from capture, deposit timing, or another coupling to the loaded profile.

## Claims and predictions

1. For 150 kivs traversing a 40-station interval loaded to 20 units, the additional pack-specific timing advance relative to the single-kiv and empty-path controls is small over approximately the first five loaded stations and is clearly present by approximately ten stations after the leading edge. Data: `run_fe0604846735`, `run_aec7b92bd349`, `run_6532e5221356`, `run_87a34b1727a4`, and shifted-geometry counterparts `run_13b3378fc020`, `run_942982598404`.
2. Shifting the loaded interval from 140–179 to 120–159 shifts the onset from about gate 150 to about gate 130; the post-onset curves approximately collapse when plotted against distance from the interval's leading edge. The anomaly is not tied to a fixed gate near 150.
3. Prediction: shifting an otherwise identical loaded interval by another 10 stations should shift the onset by approximately 10 gate stations, leaving it near 10 stations inside the loaded interval. A test that varies loaded-interval length while holding its leading edge fixed can distinguish this leading-edge-linked onset from a response tied to the trailing edge or to total traversed load.
4. This result locates a reproducible load-dependent pack response but does not by itself specify a new timing law or a microscopic mechanism; gauge scans that separate local depletion from deposits arriving from upstream remain necessary.
