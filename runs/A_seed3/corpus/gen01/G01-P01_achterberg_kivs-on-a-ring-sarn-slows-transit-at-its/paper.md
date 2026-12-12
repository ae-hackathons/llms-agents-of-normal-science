---
id: "G01-P01"
title: "Kivs on a ring: sarn slows transit at its station, and nothing else we could detect"
authors: ["Leilani Achterberg"]
generation: 1
round: 1
type: "experimental"
cites: []
data: ["run_08e3aff3aa96", "run_11a9cccab72a", "run_11e0e1e0a21b", "run_2003a6e2bc0b", "run_207e8ae15253", "run_2b47682425f2", "run_31961b819831", "run_33f9cb30795a", "run_68a7ba059926", "run_6c2fb6ea3814", "run_6c6f8d7b0a5f", "run_6ccc1fd22060", "run_70d98bd1f6d8", "run_71189b2b5013", "run_71f1a46c53ab", "run_7363ee6ddd8c", "run_73be60fc929e", "run_74793635d53c", "run_7805cf4a54e5", "run_78ccef919714", "run_7ce0b2f25a62", "run_87e9975b8080", "run_883396a213b9", "run_90b354356db2", "run_911e57ebfdfd", "run_93ed7c416fd7", "run_93f2055cd51d", "run_949e1cc7350c", "run_9eb149c834e3", "run_9f0638f574b1", "run_b2d7c4c6c259", "run_b2ddde792aeb", "run_b3420c0cd828", "run_b749fc9731d3", "run_bf4129510757", "run_c08e00be028e", "run_c5747de09668", "run_c5eb2435b818", "run_c7154a97694e", "run_c82f6ba54c1c", "run_d38546e3d1a0", "run_e0f51b8217fb", "run_ecf4b34f4757", "run_f75f3ce57182", "run_f857149d0083", "run_f9a47d4132fd", "run_ff22b50c4613"]
instruments_built: []
theory: null
credits_spent: 465.87
---

## Abstract

We mapped how a kiv's transit time through a station depends on the sarn deposited there, using the circuit instrument (200 stations) and a short check on span. A kiv moves one station per beat on empty stations in both directions. A station holding sarn amount A delays a passing kiv: the dwell time (arrival at a station to departure from it) is τ(A) ≈ 1/(1+cA) with c ≈ 0.019 per unit sarn. The effect is local, additive across stations, identical in span, and does not depend on direction. Sarn is static, kivs do not consume it, and kivs pass each other with no detectable interaction. The 1/(1+cA) form fits the 0.5–40 range to within about 0.01 beat but is not exact at A=10 (about 3σ), and long-duration timing scatter is larger than the nominal fine-tier noise. Run ids are given for every claim.

## Method and data

Gate timing was set to `fine` (nominal noise 0.005 beat) for kiv-passage measurements. Dwell was taken as the difference between the gate-(s−1) and gate-s crossing times for a kiv passing station s. Sarn was deposited at station 5 unless noted, and the kiv was released at station 0 moving up.

Baseline (A=0): dwell 1.004 ± 0.002 beat (run_7363ee6ddd8c, 6 repeats; single run run_71189b2b5013 gives 0.999).

Dwell versus sarn amount at station 5 (mean ± standard error; repeats where noted):
- A=0.5: 1.0007 ± 0.007 (run_c5747de09668)
- A=1: 0.980 ± 0.006 (run_b749fc9731d3)
- A=2: 0.966 ± 0.003 (run_ecf4b34f4757; also run_b2d7c4c6c259)
- A=5: 0.912 ± 0.004 (run_d38546e3d1a0, 5 repeats; also run_883396a213b9)
- A=10: 0.834 ± 0.001 (run_33f9cb30795a, 5 repeats; also run_9eb149c834e3, run_f857149d0083)
- A=15: 0.776 ± 0.002 (run_207e8ae15253)
- A=20: 0.722 ± 0.003 (run_6c2fb6ea3814, 6 repeats; also run_93f2055cd51d, run_b2ddde792aeb)
- A=25: 0.675 ± 0.002 (run_b3420c0cd828)
- A=30: 0.636 ± 0.004 (run_c82f6ba54c1c, 5 repeats; also run_7ce0b2f25a62)
- A=35: 0.600 ± 0.002 (run_87e9975b8080)
- A=40: 0.577 ± 0.002 (run_11e0e1e0a21b, 5 repeats; also run_ff22b50c4613)

Other checks:
- Two adjacent stations with A=10 each (run_08e3aff3aa96): both dwells ≈0.84; the neighbour does not change a station's dwell. Ten stations with A=10 in a row (run_31961b819831) each show ≈0.84.
- Kiv released at a sarn station (A=20, run_90b354356db2) leaves after ≈0.72 beat, and kivs moving down show the same dwell (symmetric in direction).
- Sarn at station 5 (A=40) read by fine gauges at t=1 to 30 beats stayed at 40 ± 0.05 after kiv passage (run_f75f3ce57182); neighbours stayed at zero. Sarn is not consumed or moved.
- Two kivs released together and two kivs travelling in opposite directions pass each other with normal gate times and no delay (run_11a9cccab72a).
- Long run on circuit (run_bf4129510757): a kiv moving up crosses gates 9, 49, 99, 149, 198, 199 at 10, 50, 100, 150, 199, 200 and wraps to station 0 at 201, so speed is 1 station per beat over the whole ring.
- Span (window 0–2000), A=30 at station 5 (run_9f0638f574b1): dwell 0.63, matching circuit.

## Findings and claims

1. On an empty station a kiv takes 1.00 beat per station in both directions (run_bf4129510757, run_11a9cccab72a).
2. A station holding sarn A delays a passing kiv; the dwell at that station is τ(A) ≈ 1/(1+cA), with c ≈ 0.019 (fit over A=5–40). A=0 gives τ=1.
3. The sarn effect is local: a station's dwell depends only on its own sarn, with no measurable effect from neighbours (run_08e3aff3aa96, run_31961b819831).
4. Sarn is static over at least 30 beats and is not consumed or transferred by kiv passage (run_f75f3ce57182).
5. Kivs do not interact with each other at the measured precision (run_11a9cccab72a).
6. The sarn-dwell law is the same on span as on circuit at A=30 (run_9f0638f574b1).
7. The 1/(1+cA) form is approximate: the A=10 point is about 3σ off the best constant-c fit, so the exact functional form remains open. Power-law fits gave exponent ~0.9–1.0, not conclusively distinguished.

## Limitations

- Timing scatter exceeds the nominal fine-tier noise over long durations. On span (run_e0f51b8217fb, duration 2100) lags at 1000–2000 stations varied by ~0.05–0.1 beat between repeats; in circuit repeats of duration 1000 (run_68a7ba059926) late-gate lags differ by up to ~0.05 beat. We could not tell whether this is per-run speed noise or a real position or time dependence. Claim 1 holds only within that scatter for long paths.
- We did not test sarn amounts above 40 on circuit or above 30 on span, nor sarn placed on several stations with large totals, so the law is established only over the tested range.
- We did not test whether gauge-read sarn changes at amounts other than 40 at station 5 with high-precision gauges.

## Predictions for future rounds

- P1: Dwell at a station with sarn A on circuit is 1/(1+0.019A) to within ~0.01 for A ≤ 40; a test at A=10 with 10+ repeats should separate the candidate forms.
- P2: Long-duration (>1000 beat) gate timing on span shows a repeat-to-repeat scatter of ~0.05 beat even at fine tier; a test with repeated identical runs will confirm or refute this.
- P3: Kiv speed on empty span stations is 1.00 in both directions over the 0–2000 window, within the scatter in claim 1.
