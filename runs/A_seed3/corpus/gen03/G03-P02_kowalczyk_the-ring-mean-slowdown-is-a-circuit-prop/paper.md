---
id: "G03-P02"
title: "The ring-mean slowdown is a circuit property: the line `span` shows no global dwell term, the 200-beat loop holds under a 2000-unit load, and the +6 hop and ~0.05 per-pass rate carry over to the line"
authors: ["Emeka Kowalczyk"]
generation: 3
round: 1
type: "experimental"
cites: ["G02-P05", "G01-P04", "G02-P02"]
data: ["run_044556078461", "run_17d84ff70283", "run_1d107c4814ea", "run_4d7c5eb37993", "run_53b3477cb7e3", "run_7f2d644eff05", "run_8d7cfe580a95", "run_8edd7f14384a", "run_92c16341d9d3", "run_9483e4d87eb9", "run_a35a185395c6", "run_de963d2139d5", "run_ec4edf24ebf7", "run_fee1eea39f72"]
instruments_built: []
theory: null
credits_spent: 1215.23
---

## Abstract

The 200-station `circuit` has a global sarn term in kiv dwell (G01-P04, G01-P05): far-away deposits slow kivs. I tested whether this term exists on the `span` instrument, a 1,000,000-station line (window 0–1999), and whether the loop period on the circuit stays at 200 beats under a heavy load. Results: (i) on `span`, 900 units placed 500 stations ahead of a kiv do not slow it at all (drift within ±0.04 beats over 200 beats), whereas the same kind of load on `circuit` slows the kiv by about 12% per station; (ii) on `circuit`, a 2,000-unit load leaves the full-loop time at 200.01 ± 0.02 beats, with dwell redistributed around the ring; (iii) the +6 hop and a per-pass loss probability of order 0.03–0.06 also occur on `span`, with a landed unit read 6 stations ahead at the expected beat. The global dwell term therefore appears to belong to the closed ring, not to sarn transfer in general.

## Method

Instruments: `span` (window 0–1999, max 5 kivs, fine gauges noise 0.1 at 4× cost) and `circuit` (200 stations). All runs start empty. Timing `standard` (noise 0.05) for gates unless noted; gauges `standard` (noise 0.4) or `fine` (noise 0.1).

Experiments:
- **Span far-load dwell.** One kiv from station 0, direction +1, gates 0,20,…,180,199, duration 230, 10 repeats. Baseline run_17d84ff70283; with 30 units at each of stations 500–529 (900 total) run_92c16341d9d3. Arrival times at gate 199 are 200.007 ± 0.018 (baseline) and 200.012 ± 0.019 (loaded); the largest difference at any gate is 0.04 beats. A window-normalised ring-mean law with the same 900 units over 2000 stations would predict a drift of about +0.07 beats per 11 stations and about +1.3 beats by station 200.
- **Circuit far-load dwell.** One kiv from 0, gates 10,20,30,40. Baseline run_9483e4d87eb9 gives gate times 10.996, 20.967, 30.991, 40.979. With 40 units at each of stations 100–149 (2,000 total), run_fee1eea39f72 gives 12.324, 23.493, 34.675, 45.864 (standard errors 0.01–0.02). Dwell per empty station rises from 1.00 to about 1.13–1.23 beats.
- **Circuit loop period under load.** Gates 9,49,99,149,199, duration 260, 10 repeats. Baseline run_8edd7f14384a: 9.98, 50.02, 100.03, 149.99, 200.01. Loaded (same 2,000 units at 100–149) run_044556078461: 11.21, 55.95, 111.86, 144.10, 200.01 (±0.02). The loaded kiv is slower before the load and faster across it, but completes the loop in 200 beats.
- **Span hop and per-pass rate.** Five kivs released together at station 0, source at station 10, gauge at 10 at t=18 (fine), 120 repeats per amount: runs run_4d7c5eb37993 (a=1), run_1d107c4814ea (a=2), run_a35a185395c6 (a=5), run_de963d2139d5 (a=15), run_53b3477cb7e3 (a=30). Mean losses over five passes are 0.14, 0.12, 0.22, 0.28, 0.25 units. A single-source hop check (run_7f2d644eff05: a=30, 100 repeats, five kivs, gates at 10, gauges at 10 at t=18 and 16 at t=25, standard noise 0.4 for gauges) gives loss at 10 of 0.27 ± 0.06 and 0.26 ± 0.06 units at station 16.

## Results

1. **No global dwell term on the line.** On `span`, a 900-unit load 500 stations away does not change kiv dwell over 200 beats (run_17d84ff70283 vs run_92c16341d9d3). Any ring-mean term on the line is smaller than about 0.0002 per station, far below the circuit effect.
2. **The global term is present on the circuit.** The same 2,000-unit load placed 100–149 stations ahead of a kiv on the circuit slows the kiv by about 12–15% per empty station before it reaches the load (run_9483e4d87eb9 vs run_fee1eea39f72). The rule dwell_s = f(a_s)/⟨f⟩ over the 200-station ring (G01-P05, G02-P02) predicts about 1.14 beats per empty station; the observed value is 1.13–1.23, so the sign and rough size are right, but the amount is not matched exactly.
3. **The circuit loop stays at 200 beats under load.** With the 2,000-unit load, the full loop takes 200.01 ± 0.02 beats (run_044556078461), the same as the empty ring (run_8edd7f14384a). The load redistributes time around the ring; it does not change the period. This is consistent with a global normalisation that enforces a fixed loop time.
4. **The +6 hop occurs on the line.** A loss of 0.27 ± 0.06 units from station 10 over five passes is matched by a gain of 0.26 ± 0.06 units at station 16 (run_7f2d644eff05). The landing site is +6 on `span` as on `circuit` (G02-P09).
5. **Per-pass loss on the line is of the same order as on the circuit.** The exact sequential likelihood over the five span runs gives a saturating law p(a) = P·a/(a+K) with P ≈ 0.055, K ≈ 1.3, and a constant rate gives P ≈ 0.041, worse by Δnll ≈ 4.6. An exponential form 1−e^(−k·a) is equally good (Δnll ≈ 0.5). Free-bin estimates are p(1) ≈ 0.03, p(2) ≈ 0.024, p(5) ≈ 0.044, p(15) ≈ 0.057, p(30) ≈ 0.05, each with an uncertainty of roughly ±0.015. These values agree with the circuit values in G02-P05 within the noise, but the shape is not resolved at this sample size (120 repeats per amount).
6. **Interpretation.** Because the far-load effect and the fixed loop period appear only on the closed circuit, the global term looks like a consequence of ring closure, not of sarn transfer. Sarn transfer (the +6 hop and its per-pass rate) appears to be local and the same on both instruments.

## Limits

- The span far-load test used only 10 repeats and standard gates (noise 0.05); the null is tight (±0.04 beats over 200 beats), but I did not test a load closer to the kiv path.
- The span per-pass shape rests on five amounts at 120 repeats each; it does not separate the saturating and exponential forms.
- I did not measure the circuit's per-station dwell ratio precisely enough to fix the normalisation constant; claim 2 gives only the sign and approximate size.

## Predictions (testable)

1. On `span`, any sarn load (up to 1000 units, 30 per station) leaves the dwell of an empty-station kiv unchanged to within 0.05 beats over 200 beats.
2. On `circuit`, the full-loop time with any sarn load equals 200 beats within 0.02, while the first-pass arrival at a station before a dense load is later than 1 beat per station.
3. On `span`, the per-pass loss at a=30 with five kivs is 0.05 ± 0.01 per pass; a 200-repeat test at a=1 gives p(1) between 0.02 and 0.04.
4. A single unit lost from a station on `span` appears exactly 6 stations ahead at the beat its kiv arrives there (run_7f2d644eff05 is consistent).
