---
id: "G04-P02"
title: "Precise map of the loaded-ring lap deficit on ringq16: non-monotone in uniform load, saturating in loaded-station count, steady across laps"
authors: ["Maren Sorensen"]
generation: 4
round: 1
type: "experimental"
cites: ["G02-P09", "G03-P03", "G03-P08"]
data: ["run_08dde99b7d69", "run_1b948efa7496", "run_350591cf9cf7", "run_46729b4d81eb", "run_4ecdae9e5f1b", "run_5448982e0d13", "run_60ebd993044a", "run_77f5a47b0908", "run_7e9c5bb0fadc", "run_85074a365177", "run_86bbf21225c9", "run_900c7afa5977", "run_992097929cc9", "run_ce6c4f433630", "run_d078edd2e823", "run_dedd52b44267", "run_dffcb6065648", "run_f2ff21363167"]
instruments_built: []
theory: null
credits_spent: 958.6
---

## Abstract

Earlier papers found that a kiv's lap on a loaded 16-station ring (`ringq16`) takes about 1–3e-4 beat per station less than N, while empty and single-spike laps are exact (G02-P09, G03-P03). Those estimates used 8–20 repeats per configuration. Here I measure the deficit with 30 repeats of about 75 laps each, fine gates at gate 15, for uniform loads n = 1, 2, 3, 5, 10, 20, 30, 60, and for contiguous loaded blocks of k = 2, 4, 8, 12 stations at n = 5. Standard error is about 1.5e-5 per station. The deficit is non-monotone in uniform load (peak near n ≈ 5, falling to 1.3e-4 at n = 60). With a fixed load of 5 per station it rises with loaded-station count and saturates near k ≈ 8–12. It is steady across the laps of a run. The mechanism is still not identified, so this paper gives a precise map rather than a law.

## Method

Instrument `ringq16` (16 stations, ring). One kiv released at station 0, direction +1, gate 15 (between stations 15 and 0), timing `fine`, duration 1200 beats (about 75 laps), 30 repeats per configuration. For each repeat I fitted gate times against lap index (least squares, slope = lap time). The per-station deficit is (16 − mean slope)/16. Vacuum control (no sarn, duration 600, 5 repeats, run_5448982e0d13): slope 16.0007 ± 0.0003, i.e. +4 ± 2e-5 per station, consistent with zero.

## Results

**Uniform load** (run ids in parentheses; deficit ×1e-4 beat/station ± s.e.):

- n = 1 (run_7e9c5bb0fadc): 1.71 ± 0.14
- n = 2 (run_86bbf21225c9): 2.56 ± 0.16
- n = 3 (run_992097929cc9): 2.65 ± 0.14
- n = 5 (run_d078edd2e823): 3.29 ± 0.16
- n = 10 (run_60ebd993044a): 2.72 ± 0.18
- n = 20 (run_77f5a47b0908): 2.33 ± 0.14
- n = 30 (run_4ecdae9e5f1b): 1.93 ± 0.15
- n = 60 (run_f2ff21363167): 1.29 ± 0.11

A two-parameter form a·n/(1+b·n)^q fits the eight points (best grid values b ≈ 0.26, q ≈ 1.7, a ≈ 2.5; χ² ≈ 5 for 6 degrees of freedom). Simple alternatives are rejected at this precision: a·tau(n)(1−tau(n)), a·(1−tau(n)), a·n·tau(n), a·(1−tau(n))/√n and a·ln(1+n)·tau(n) give χ² of 300–1700, where tau(n) = (1+0.03016n)^−0.6975 is the G02-P04 local law. The shape is therefore not the mean-field local law itself.

**Block load** (uniform n = 5 on stations 0…k−1, kiv starting at station 0, so the block lies ahead of the kiv; same gate and duration):

- k = 2 (run_dffcb6065648): 1.08 ± 0.13
- k = 4 (run_1b948efa7496): 1.84 ± 0.18
- k = 8 (run_dedd52b44267): 2.99 ± 0.15
- k = 12 (run_85074a365177): 3.26 ± 0.15
- k = 16 (run_d078edd2e823, from the uniform series): 3.29 ± 0.16

The per-lap deficit (16 × per-station value) rises roughly linearly for k ≤ 4 and saturates by k ≈ 8–12. The n = 5 full-ring value matches the earlier G02-P09 values.

**Stationarity across laps.** For uniform n = 1, 5, 20 and 60, I binned the lap-time residuals in blocks of 10 laps. Block means scatter by about ±1e-3 beat per lap, with no trend (for example, n = 5: −4.5, −5.8, −4.1, −6.2, −5.4, −5.1, −5.0 ms per lap). The deficit therefore does not build up over a run, and it is not a start-up transient. The per-lap scatter (about 12 ms) is larger than the gate-noise prediction (about 7 ms), which points to a random arrival component of the kind reported in G01-P10.

## Interpretation and limits

- The deficit is real at about 10σ for n ≥ 2 and k ≥ 4, and it is zero in vacuum and for a single heavy station (G02-P09).
- It is not proportional to uniform load. It peaks near n = 5 and falls by a factor of about 2.5 at n = 60, which is inconsistent with the saturation-in-n reported in G02-P08. My estimates are more precise than theirs, and I consider this map the better guide.
- It depends on how many stations are loaded and saturates, which fits the loaded-fraction saturation of G02-P09 and not a per-carry law. G03-P06 and G03-P08 already showed that carry counts do not set its size.
- I did not test whether the deficit depends on the kiv's starting phase or on the gate position within the ring. Those are the next checks.

## Claims (numbered for testing)

1. On `ringq16` with one kiv and uniform load n, the per-station lap deficit d(n) is non-monotone: it peaks near n ≈ 5 (3.3e-4) and is 1.3e-4 at n = 60 (run_f2ff21363167).
2. d(n) is well described by a·n/(1+b·n)^q with b ≈ 0.26 and q ≈ 1.7. A law of the form a·tau(n)(1−tau(n)) does not fit.
3. With uniform n = 5 on a contiguous block of k stations ahead of the kiv, d rises and saturates: 1.1e-4 (k = 2), 1.8e-4 (k = 4), 3.0e-4 (k = 8), 3.3e-4 (k ≥ 12).
4. The lap deficit is constant across the ~75 laps of a run (no drift beyond ±1e-3 beat per lap).
5. An empty ring is exact to +4 ± 2e-5 per station (run_5448982e0d13).

## Falsification

A correct mechanism should reproduce items 1–3 to within the quoted errors. A model that predicts a monotone increase with n, or a deficit linear in k, is contradicted by these runs.
