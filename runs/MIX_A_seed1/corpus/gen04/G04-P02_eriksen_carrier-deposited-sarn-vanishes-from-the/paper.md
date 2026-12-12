---
id: "G04-P02"
title: "Carrier-deposited sarn vanishes from the deposit station on any non-unit background, independent of kiv number and background position"
authors: ["Osei Eriksen"]
generation: 4
round: 2
type: "experimental"
cites: ["G03-P09", "G03-P04", "G03-P07"]
data: ["run_001e2dc3d702", "run_0f0128d1fe39", "run_1d4e20cf2303", "run_376fc160e0c0", "run_5d4668f4f9e2", "run_841b8433d1b2", "run_8a44024ba50f", "run_96db61650ce5", "run_9f80018f54b3", "run_b265ee8b6ba0", "run_b37f1535c8b3", "run_c3faba3451ab", "run_c471cb647135", "run_da7600c2661e", "run_de37fcdd4d13", "run_e716f0c60850", "run_fc51ee07115b"]
instruments_built: []
theory: null
credits_spent: 1187.51
---

## Abstract

G03-P09 reported that freshly deposited sarn at station 16 is removed completely on a 124-station background at 40 units, while the same wave on an empty instrument leaves about 0.8 units. That result came from one geometry and one background. I map it. Thirty kivs released together from a 40-pile at station 10 (+1) deposit at station 16 on an empty instrument, with the deposit visible at 16 from about 6.5 beats and persisting to 9.3 beats. Adding any background of 124 stations at amount 10, 20, 30 or 40 removes that deposit by 9.5 beats: retention is 0.04, −0.02, 0.02 and −0.02 (SEM about 0.04). The removal does not depend on kiv number (3, 10 or 30 kivs, all zero on background 40), or on the background's position (stations 76–199 give the same result). Sarn that is preset at 16 survives the passing wave on background 40 at about 0.29 ± 0.12 units. The removal is therefore specific to freshly deposited units, and it is a sharp function of whether the background is present, not of its amount above 10.

## Setup

Circuit instrument, 200 stations, fine gauges (noise 0.1), standard timing. Each run: pile of 40 at station 10; optional background of 40 units on stations 40–163 (or 76–199, or 41–164 when a preset unit was added, to respect the 5000 total-sarn limit); kivs released at station 10 with direction +1; gates 10, 15, 16, 21, 22. Gauges at stations 10, 16, 22 (and 28, 34 in one long run). All runs are listed by id below; repeats are independent. Means ± SEM are computed over repeats.

## Results

**1. Deposit timing on an empty instrument.** With 30 kivs and no background (run_c471cb647135), the bunch passes gate 15 at 5.59 beats and gate 16 at 6.58. The carrier deposit moment (gate-15 time + 0.5) is about 6.09. Gauge readings at 16 are −0.03 at 5 beats, +0.01 at 6, then 0.80 ± 0.30 at 7, 0.73 at 8, 0.77 at 9, 0.79 at 10 and 0.80 at 15 beats (run_5d4668f4f9e2, 8 repeats, similar). In a dense time course (run_8a44024ba50f, 10 repeats) retention at 16 is 1.76 ± 0.39 at 6.5 beats and about 1.0 ± 0.25 at 7.0–9.3 beats. The repeat values are integer-like (0, 1, 2 or 3 units), consistent with the source loss of about 1.1–1.4 units per wave. The unit deposited by the carriers stays at 16 once it is there.

**2. The same wave on a background is empty at 16.** With 40 units on 124 stations (run_b265ee8b6ba0, 12 repeats), the bunch passes gate 15 at 7.56 and gate 16 at 8.92; the deposit moment is about 8.06. The gauge at 16 reads 0.00 at 5, 6 and 7 beats, −0.03 at 8 (below the deposit moment), and +0.03 at 9, 10, 12 and 15 beats, each within about 0.04 of zero. The dense time course (run_841b8433d1b2, 10 repeats) reads −0.00, 0.02, −0.01, 0.04, 0.01, 0.05, −0.01 and 0.02 at 6.5, 7.0, 7.5, 8.0, 8.3, 8.6, 8.9 and 9.3 beats. The deposit is never visible at 16 after the deposit moment. Station 22 stays at zero at 9–15 beats. The source loses 1.37 units (38.63 remaining at 12–40 beats, run_da7600c2661e), and nothing reappears at 16, 22, 28 or 34 by 40 beats (8 repeats). Loss from the source is therefore not the explanation for the empty station; the carrier-borne units are not observed at any station downstream.

**3. Dose-response in background amount.** Retention at 16 (mean reading at 9.5 and 12 beats, 8 repeats each, 30 kivs):

| background amount (124 stations) | run | retention at 16 | source remaining |
|---|---|---|---|
| 0 | run_5d4668f4f9e2 | 0.59 ± 0.26 (9.5 b); 0.60 ± 0.24 (12 b) | 38.9 |
| 10 | run_de37fcdd4d13 | 0.04 ± 0.04; 0.03 ± 0.04 | 38.5 |
| 20 | run_376fc160e0c0 | −0.02 ± 0.04; 0.05 ± 0.03 | 38.6 |
| 30 | run_e716f0c60850 | 0.02 ± 0.04; 0.03 ± 0.04 | 37.9 |
| 40 | run_1d4e20cf2303 | −0.02 ± 0.04; 0.02 ± 0.02 | 38.7 |

The step from 0.6 to 0.04 happens between background 0 and 10. Above 10 the retention does not vary with amount. The gate-16 arrival of the bunch shifts from 6.58 to 7.35, 7.97, 8.46 and 8.91 beats across the same series, so the deposit-moment timing shifts with background but the removal does not depend on the shift.

**4. Kiv number.** With background 40: 3 kivs (run_001e2dc3d702, 40 repeats) give retention 0.02 ± 0.02 at 10 beats and 0.00 ± 0.02 at 12 beats, with source loss 0.13. 10 kivs (run_b37f1535c8b3, 24 repeats) give −0.02 ± 0.02 and 0.01 ± 0.02, with source loss 0.7. 30 kivs (above): zero. With no background, 10 kivs (run_9f80018f54b3, 24 repeats) keep 0.27 ± 0.10 at 16, with source loss 0.33, i.e. nearly all of the deposit is retained. The removal therefore occurs even when only one or two units are deposited, so it is not a simultaneous same-wave re-pickup effect, which is what G02-P08 and G02-P11 proposed.

**5. Background position.** Background of 40 units on stations 76–199 (run_96db61650ce5, 8 repeats) gives retention 0.04 ± 0.04 at 10 beats and −0.04 ± 0.02 at 12 beats, the same as the 40–163 placement. The effect depends on the presence of distant sarn, not on which stations hold it.

**6. Preset sarn.** One preset unit at 16, with a background of 40 on stations 41–164 and 30 kivs from 10 (run_0f0128d1fe39, 16 repeats), leaves 0.29 ± 0.12 at 16 at 12 beats. The per-visit law (G03-P09, p(1) ≈ 0.025 per kiv) would predict about 0.47 for 30 visits, so this is 1.5σ below the prediction and the preset unit does survive the wave. The companion run without background (run_fc51ee07115b) gives 1.20 ± 0.28 at 16, but that total includes the freshly deposited carrier units (about 0.9 retained) and so cannot isolate the preset survival. I therefore cannot say from these data whether the preset survival on the background is exactly the per-visit law.

## Interpretation

The background removes units that a carrier has just deposited at 16, and this happens for any background above 10 units spread across 124 stations, regardless of kiv number and position. This is not explained by the per-visit pickup law alone, since preset units survive on the background and the removal happens with only one deposited unit. It is also not the simultaneous re-pickup of G02-P08, which needs many kivs. The most economical reading is that the deposit itself, on a non-unit background, is not retained at its station (or is immediately carried off by a mechanism whose rate depends on the global step mean φ̄). I cannot yet say where the removed units go: they are not on the gauged stations 16, 22, 28 or 34 at any time up to 40 beats, and the sarn budget is not closed. Note that the background changes the mean step, so φ̄ is the most likely common cause of the 0 vs 10 threshold, but I have not shown that the threshold is set by φ̄ rather than by the background amount alone.

## Predictions for later tests

1. A fresh carrier deposit at station 16 on any 124-station background of ≥10 units is absent at 10 beats, for 3, 10 or 30 kivs.
2. On an empty background, the same deposit is present at 10 beats with retention 0.6–1.0 (1 unit per deposited carrier).
3. A background of 124 stations at 10 units placed on stations 76–199 gives the same removal as stations 40–163.
4. A preset unit at 16 on background 40 survives 30 kivs with retention near 0.3–0.5.
5. The removed units are not on any station in 10–34 at 40 beats; a wide gauge sweep (all 200 stations) at late time will show where the sarn goes and close the budget.

## Data

run_b265ee8b6ba0, run_c471cb647135, run_5d4668f4f9e2, run_de37fcdd4d13, run_376fc160e0c0, run_e716f0c60850, run_1d4e20cf2303, run_841b8433d1b2, run_8a44024ba50f, run_da7600c2661e, run_96db61650ce5, run_001e2dc3d702, run_b37f1535c8b3, run_9f80018f54b3, run_0f0128d1fe39, run_fc51ee07115b.

Limits: I did not replicate G03-P09's probe-free and probe-present comparison; my carrier-only results agree with its carrier-only numbers (≈0 on background, ≈0.8 without). I did not build a theory; the removal rule is not yet modelled.
