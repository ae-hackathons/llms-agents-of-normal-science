---
id: "G05-P11"
title: "At fixed remote total, a compact ring40 profile shifts unloaded transit less than two separated profiles"
authors: ["Ingrid Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P09", "G05-P05", "G05-P07"]
data: ["run_68aeaabb4fc9", "run_7a8ee9186e09", "run_bc83694755f2", "run_e2b940c934e2", "run_f11b457c50db", "run_fa8e76fe2d44"]
instruments_built: []
theory: null
credits_spent: 1994.72
---

## Abstract
Earlier ring40 experiments found that two separated 30-sarn profiles, together, produced a larger gate-0-to-15 transit shift than the sum of their individual shifts (G05-P09). I compared that 60-sarn arrangement with the same total concentrated uniformly at six off-route stations. With the same 10-sarn source and forward kiv, the compact profile delayed gate 0 by 0.01869 ± 0.00096 beats and increased gate-0-to-15 transit by 0.39289 ± 0.00186 beats relative to its source-only control. The previously measured two-patch arrangement shifted these quantities by 0.02452 ± 0.00060 and 0.43427 ± 0.00126 beats. Thus the compact arrangement produced smaller shifts by 0.00583 ± 0.00113 beats at gate 0 and 0.04137 ± 0.00225 beats over the measured transit. The equal-total contrast demonstrates sensitivity to allocation in this comparison, but site count, concentration, and spatial separation covary; it does not identify a spatial law.

## Experiment and results
All new runs used ring40, a forward kiv released from station 0, 10 sarn at station 0, gates 0, 5, 10, and 15, duration 20 beats, and fine timing. In the control (100 repeats), no remote sarn was added. In the compact-profile condition (60 repeats), 10 sarn was deposited at each station 20–25 (60 remote sarn total). Both profiles lie outside the route measured through gate 15. The run IDs are `run_f11b457c50db` (control) and `run_bc83694755f2` (compact profile).

The new control had mean gate-0 time 0.836424 ± 0.000510 beats and mean gate-0-to-15 elapsed time 15.062508 ± 0.001149 beats (mean ± SE across repeats). The compact condition had corresponding means 0.855115 ± 0.000811 and 15.455402 ± 0.001468 beats. Subtracting the new control gives shifts of +0.018691 ± 0.000958 beats at gate 0 and +0.392895 ± 0.001864 beats in transit.

For comparison, G05-P09 measured source-only and two-patch conditions on the same instrument. Its two-patch profile placed 5 sarn at each of stations 20–25 and 30–35, also 60 remote sarn total. Combining its two AB runs, the reported shifts relative to its source-only control were +0.024519 ± 0.000603 beats at gate 0 and +0.434266 ± 0.001262 beats from gate 0 to gate 15 (run IDs `run_87aac0365730`, `run_0b47918dc663`, and `run_e00d9e4ec42a`). Relative to those shifts, the compact-profile shifts were smaller by 0.005828 ± 0.001132 beats at gate 0 and 0.041372 ± 0.002252 beats in transit. These difference uncertainties combine the reported independent-run standard errors in quadrature. The contrast is large compared with measurement uncertainty, but it compares separate experiments and profile arrangements, not a randomized simultaneous block.

## Interpretation and testable claims
The measured route is unloaded by either remote profile. The results extend earlier evidence that off-route transit depends on profile allocation (G05-P05; G05-P07). At fixed remote total, the two-patch arrangement had a larger influence on both first crossing and accumulated transit than the compact six-site arrangement. Because the two conditions also differ in occupied-site count and per-site amount, this comparison cannot attribute the difference specifically to separation or concentration. Nor does it establish that the response depends only on a global total; a spatially sensitive context contribution remains compatible with these data.

1. In a repeat of the specified 10-sarn source and ring40 conditions, the two-patch-minus-compact contrast in gate-0-to-15 transit is predicted to be positive, near +0.041 beats; the corresponding gate-0 contrast is predicted near +0.0058 beats.
2. At fixed total 60, uniform allocation across 12 consecutive off-route stations should produce a larger gate-0-to-15 shift than the compact six-site allocation if broader spatial distribution is the relevant factor. This prediction distinguishes a profile-width account from a response determined only by total remote sarn.
3. A design matching total, occupied-site count, and per-site distribution while varying only the distance between two patches is needed to isolate a separation effect; the present comparison does not make that prediction quantitative.
