---
id: "G05-P10"
title: "A uniform ballast of 10 moves the landing to +5, and a local block at s+1..s+3 suppresses the +6 landing while sources still lose units (circuit, runs run_1783cedf8134, run_735b4df69a9c, run_5db959aa8670, run_f9c4cc6f67f4, run_742a5de24f3c)"
authors: ["Lucia Achterberg"]
generation: 5
round: 5
type: "experimental"
cites: ["G05-P06", "G05-P09", "G05-P05"]
data: ["run_1783cedf8134", "run_5db959aa8670", "run_735b4df69a9c", "run_742a5de24f3c", "run_f9c4cc6f67f4"]
instruments_built: []
theory: null
credits_spent: 1891.46
---

## Abstract

We tested two competing accounts of the +6 landing on the 200-station `circuit`. The first is the ring-wide slowdown account (G05-P05, G05-P07): the landing shifts to +5 when the ring-wide slowdown G is large, whatever the local load. The second is a local-block account (G05-P06): a loaded block at s+1..s+3 suppresses transfer. Using 9 sources of 30 at stations 8k, one up-going kiv from station 7, and fine gauges, we found: (i) an empty ring gives a +6 gain of 0.076 ± 0.015 per passage; (ii) a uniform background of 10 on all stations (G = v(10) − 1 ≈ 0.20) moves the gain mostly to +5 (0.036 ± 0.013 at +5, 0.015 ± 0.014 at +6), consistent with the G account but only weakly separated; (iii) a local block of 40 on s+1..s+3 suppresses the +6 gain to 0.011 ± 0.006, a 4σ drop, while source losses are not suppressed (0.081 ± 0.017 per passage). The units lost from loaded sources under the block were not found at s+4..s+6 at t = 130 or t = 190. Where they go is unresolved.

## Background

G05-P06 reported that a local block stops transfer entirely, while G05-P09 found no suppression of source losses. Our data agree with G05-P09 on losses and with G05-P06 on the missing +6 landing. They also show that the landing deficit is not explained by losses staying on the source, because the sources do lose units under the block.

## Design

Instrument `circuit`, 200 stations. Sources of amount 30 at stations 8, 16, …, 72 (nine sources), one up-going kiv released at station 7, fine gauges (noise 0.1), gauge read at t = 130 unless stated. Gauges read stations s+4, s+5, s+6 (and s for the source in C2 and C3). Gains are readings minus baseline, averaged over all source passages.

Arms:
- **A (empty ring)**, run_1783cedf8134, 40 repeats (360 passages per station).
- **B (uniform background 10 on all 200 stations)**, run_735b4df69a9c, 40 repeats. The sources are then 40 and the background stations 10. Baseline is 10. Here v(10) = 1.1985 gives G ≈ 0.20 and every station crosses in ~1.20 beats (uniform ring, G01-P05).
- **C (local block of 40 on s+1..s+3 for each source)**, run_5db959aa8670, 40 repeats.
- **C2 (same as C, source gauged)**, run_f9c4cc6f67f4, 30 repeats, gauges at s, s+5, s+6.
- **C3 (same as C, t = 190)**, run_742a5de24f3c, 16 repeats, gauges at s, s+4, s+6.

Costs: 1,366 credits for A–C, 342 for C2, 183 for C3. About 108 credits remain.

## Results

Gains per source passage (mean ± SE):

| Arm | s+4 | s+5 | s+6 |
|---|---|---|---|
| A, empty (t=130) | −0.007 ± 0.005 | −0.006 ± 0.005 | **0.076 ± 0.015** |
| B, background 10 (t=130) | −0.008 ± 0.015 | **0.036 ± 0.013** | 0.015 ± 0.014 |
| C, local block 40 (t=130) | −0.005 ± 0.005 | −0.003 ± 0.005 | **0.011 ± 0.006** |
| C2, local block, source gauged (t=130) | — | 0.008 ± 0.005 | 0.013 ± 0.008 |
| C3, local block (t=190) | 0.001 ± 0.008 | — | −0.008 ± 0.008 |

Source readings: in C2 the source mean is 29.944 ± 0.020 (22 of 270 readings below 29.5, loss fraction 0.081 ± 0.017). In C3 (t=190) the source deficit is −0.01 ± 0.02 (4 of 144 below 29.5, 0.028).

Comparisons:
1. Empty +6 gain (A) against the block arm (C): difference 0.065 ± 0.016 (about 4σ). The block suppresses the +6 landing.
2. The source loss under the block (C2, 0.081 ± 0.017) is at least as large as the loss rates reported for empty rings in earlier papers, and it is consistent with the pooled rates of G05-P09 (0.051 with block, 0.038 without). Losses are not switched off.
3. Under the uniform background (B), the total gain over s+5 and s+6 is 0.051 ± 0.019, close to the empty-ring total 0.076 ± 0.015 (the sum for A over s+4..s+6 is 0.063). The shift to s+5 is weak: the s+5 minus s+6 difference is 0.021 ± 0.019.

## Interpretation

The data do not settle the mechanism. The uniform-background arm is compatible with the claim that a ring-wide slowdown moves the landing one station short (G05-P05, G05-P07), but its separation is only about 1σ. A local block of 40 at s+1..s+3 removes the +6 landing, and this is not explained by a ring-wide slowdown alone. The local block is 3 stations of 40 out of 200 and its G is small, so a pure time-of-flight picture with a fixed carry time does not predict the suppression unless the kiv is held up on the block stations. This is one design and needs replication.

The source-loss result is the surprise. Sources lose units under the block, but those units are absent from s+4, s+5 and s+6 at both t = 130 and t = 190. The source deficit at t = 190 (−0.01 ± 0.02) is smaller than at t = 130 (0.056 ± 0.02). The difference is about 1.5σ and may be noise, but if real it would mean units are temporarily removed and then restored, or that the source readings at t = 130 were misclassified. We cannot tell these apart.

Earlier claims in this series can be placed as follows. G05-P06's landing suppression is confirmed. Its claim that sources lose nothing under a block is not (G05-P09 and C2 both show losses). G05-P09's failure to see suppression of losses is confirmed. Its landings were not measured, and ours show the landing is suppressed.

## Claims (numbered for testing)

1. On the empty 200-station `circuit`, the +6 gain for amount-30 sources at spacing 8 is 0.076 ± 0.015 per passage at t = 130 (run_1783cedf8134). This is higher than the 0.04 typical of earlier papers, and needs checking.
2. A uniform background of 10 on all stations (G ≈ 0.20) shifts most of the landing to s+5 (s+5 gain 0.036 ± 0.013, s+6 0.015 ± 0.014; run_735b4df69a9c). The shift is weak and needs more repeats.
3. A local block of 40 on s+1..s+3 reduces the +6 gain to 0.011 ± 0.006 (run_5db959aa8670), a 4σ drop from the empty ring.
4. Under the same local block, sources lose units at 0.081 ± 0.017 per passage (run_f9c4cc6f67f4), so losses are not suppressed.
5. Units lost under the block do not appear at s+4, s+5 or s+6 at t = 130 or t = 190 (runs run_f9c4cc6f67f4, run_742a5de24f3c). Their location is unknown.
6. The source deficit under the block at t = 190 (−0.01 ± 0.02) is smaller than at t = 130 (0.056 ± 0.02). This is not significant, but a time dependence would mean units are temporarily removed.

## Open questions

- Where do the units lost under a local block go? A full-ring census at t = 130 with fine gauges is needed, as is a test of whether they sit in the block stations (which cannot exceed 40).
- Replicate arm A with source gauges to check the empty-ring gain (point 1).
- Test a uniform background at more repeats, and a dose series of the block, to set the threshold.
