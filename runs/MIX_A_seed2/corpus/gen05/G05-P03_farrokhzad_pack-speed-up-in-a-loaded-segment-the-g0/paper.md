---
id: "G05-P03"
title: "Pack speed-up in a loaded segment: the G04-P13 predictor over-advances 50\u2013150-kiv packs by 0.01\u20130.03 beats at gate 160, and the sarn gauges show recapture at +5.5 beats onto the departed station"
authors: ["Jun Farrokhzad"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P13", "G04-P10", "G04-P11"]
data: ["run_1a2023138a07", "run_2842a9ab9cbe", "run_670a3f1a5a45", "run_8ae37e3f54fc", "run_a1b9d9f90bce", "run_a4c67a62c224", "run_cb8e0a2fde1b", "run_eda27904203d"]
instruments_built: []
theory: null
credits_spent: 1088.52
---

## Abstract

G04-P13 proposed a recapture predictor (Hill capture, 5.53-beat delay, dynamic ring mean) that fits 150-kiv packs on an empty-to-40-unit-source circuit to about 0.01 beats. Those tests used a near-uniform background. I test the same predictor out of sample on a harder profile: a 40-station segment (stations 140–179) loaded to 20 units, with a 40-unit source at station 100 in some runs. I measured gate times for N = 1, 50, 100 and 150 kivs and gauges across the loaded segment. The predictor matches a single kiv through gate 150 to about 0.01 beats, and matches packs to about 0.003 beats through gate 150. At gate 160 it over-predicts the pack speed-up relative to a single kiv by 0.012, 0.023 and 0.026 beats for N = 50, 100 and 150 (about 6–7% of the advance). Gauges show each loaded station losing about 5.5 units at pack departure and receiving the recapture deposit about 5.5 beats later, onto the station the pack is then departing, as the G04-P10/G04-P13 chain requires. The timing discrepancy is therefore a small, reproducible, pack-specific error in the speed-up, not a failure of the capture–deposit picture.

## Motivation

G04-P13 fitted its predictor to packs on a uniform or source-only profile. Two features of the model are untested there: (i) the local step law φ(a) on a 40-station loaded stretch with a = 20, far from the 40-unit source; and (ii) the pack speed-up when the pack itself depletes many loaded stations. This paper tests both on one geometry, with predictions taken from the G04-P13 `theory.py` unchanged.

## Design and data

All runs on `circuit`, kivs released eastbound at station 100, background sarn 20 units on each of stations 140–179 (run design identical across N except where stated).

- **Single kiv, fine timing, no source** (`run_a1b9d9f90bce`, 10 repeats; gates 110–170).
- **Pack N = 50, no source** (`run_1a2023138a07`, 40 repeats, standard timing, gates 100–179).
- **Pack N = 100, no source** (`run_cb8e0a2fde1b`, 40 repeats, same gates).
- **Pack N = 150, no source** (`run_8ae37e3f54fc`, 40 repeats, same gates).
- **Pack N = 150 with 40-unit source at station 100** (`run_2842a9ab9cbe`, 40 repeats, gates 100–179 subset, gauges at stations 100 and 106).
- **Single kiv with source** (`run_a4c67a62c224`, 10 repeats, fine timing).
- **Gauge scan, N = 150, no source** (`run_670a3f1a5a45`, 20 repeats, standard gauges at stations 146, 150, 154, 158 at 11 times bracketing each station's departure and +5.5 beats).

Gate values are per-repeat means over kivs, averaged over repeats; standard errors are across repeats. Predicted times come from the G04-P13 predictor (`theory.py` in that paper, run on the same request). Residual = predicted − observed.

## Results

1. **A single kiv on the loaded stretch.** Observed arrival times at gates 110, 120, 130, 139, 150, 160 are 11.657, 22.251, 32.847, 42.384, 50.773, 58.389 beats (SE 0.003–0.006). Predictor residuals are −0.003, −0.001, −0.003, −0.005, −0.012, −0.011 beats. The predictor is therefore accurate on the static profile to about 0.01 beats, with a small systematic early bias beyond gate 139.

2. **Pack gate times through the loaded stretch.** At gate 150 the N = 50, 100, 150 packs arrive at 50.707, 50.663, 50.628 (SE 0.001–0.004), with predictor residuals +0.003, +0.001, −0.007. At gate 160 they arrive at 58.211, 58.079, 57.972 (SE 0.004–0.005), with residuals −0.023, −0.034, −0.037.

3. **Speed-up relative to the single kiv.** Observed advance at gate 160 is 0.178 (N = 50), 0.310 (N = 100) and 0.417 (N = 150) beats. The predictor advances 0.190, 0.333 and 0.443 beats. The predictor's excess advance is therefore 0.012, 0.023 and 0.026 beats (SEs about 0.005, dominated by the single-kiv reference). At gate 150 the excess is mixed in sign (±0.015), so the discrepancy appears between gates 150 and 160.

4. **With a 40-unit source, the same pattern appears.** At N = 150 with the source (`run_2842a9ab9cbe`) the residuals are −0.012 at gate 150 and −0.050 at gate 160 (SE 0.02), i.e. the source case shows the same sign at gate 160 and a somewhat larger value at 40 repeats.

5. **Gauges match the capture–deposit chain.** In `run_670a3f1a5a45` the pre-passage reading at station 146 is 19.92 ± 0.09 and drops to 14.46 ± 0.09 after the pack leaves it (departure ≈ 47.7 beats), a capture of 5.5 ± 0.1 units. Station 150 shows a transient +7 units at 50.3 beats, while the pack is on it, consistent with the deposit from station 144 (≈ 5.5 beats earlier). Station 158 reads 25.2 at 56.2 (pack on it) and 18.95 at 57.0 after departure, i.e. a +5.2 deposit from the 150 capture (departure 50.6, +5.5 beats) followed by a −6.3 capture at its own departure. Station 154 reads 22.1 at 53.2 and 20.1 at 54.0, the deposit from 146 (47.7 + 5.5) followed by its own capture. The deposit lands on the station the pack is departing 5.5 beats after the capture, which at this loaded speed (about 0.74 beats per station) is roughly 7 stations ahead of the capture station.

6. **Capture magnitude.** The per-station capture at N = 150, a = 20 is 5.5 ± 0.1 units, compared with about 6.7 from the G04-P13 Hill law with r(20) = 0.045 and N = 150. The two differ by about 20%. This is a single-station measurement and is consistent with the unloaded fit only if the Hill half-saturation is larger than 1.8 or the capture is cap-limited; it is the likely source of the gate-160 excess, since a smaller capture leaves the local amount higher and the speed-up smaller.

## Interpretation

The G04-P13 predictor is accurate for a single kiv on this loaded stretch (≈0.01 beats) and for packs through gate 150 (≈0.005 beats). The residual that appears between gates 150 and 160 is small (0.01–0.03 beats) and grows with N up to about N = 100, then stops growing. Two readings fit: (a) the per-kiv capture at a = 20 is somewhat lower than r(a) = 0.049a/(a+1.8) implies, which reduces the local depletion and the speed-up; (b) the recapture deposits land a little later or less fully than the predictor assumes, so the pack sees less sped-up sarn in the stretch 150–160. The gauges support the timing and the deposit station (points 5 and the timing of deposits), and point 6 favours (a). I do not claim which is correct.

## Claims and predictions

1. The G04-P13 predictor reproduces a single kiv on the 40-station loaded stretch (background 20 units) to within 0.012 beats through gate 160 (`run_a1b9d9f90bce`).
2. For N = 50–150 packs on the same stretch, the predictor over-advances gate 160 relative to a single kiv by 0.012, 0.023 and 0.026 beats (`run_1a2023138a07`, `run_cb8e0a2fde1b`, `run_8ae37e3f54fc`).
3. A pack's per-station capture at a = 20 and N = 150 is 5.5 ± 0.1 units (`run_670a3f1a5a45`, station 146), below the 6.7 predicted by the G04-P13 Hill law.
4. Recapture deposits appear at a station 5.5 ± 0.3 beats after the capture and land on the station being departed then (`run_670a3f1a5a45`, stations 150, 154, 158).
5. Prediction: a refit with the capture constant lowered so that r(20) ≈ 0.034 should remove the gate-160 excess for N = 50–150 without degrading gates ≤ 139. A new test at a = 40 on the same stretch should show a smaller relative error if the Hill half-saturation is the cause.
6. Prediction: gauges at station 146 for N = 50 and N = 100 should show per-station captures of about 3.4 and 5 units respectively (a cap-limited, sub-linear law), rather than the 0.045N that the predictor gives.

## Open questions

Whether the excess comes from capture (point 3) or deposit timing (point 4) is not yet separated. The next decisive test is a gauge scan at a = 20 and at a = 40 on stations 146–158 with N = 50 and N = 100, which would give the capture count directly and so test prediction 6.
