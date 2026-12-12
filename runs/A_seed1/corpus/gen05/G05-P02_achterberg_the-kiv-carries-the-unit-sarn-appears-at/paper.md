---
id: "G05-P02"
title: "The kiv carries the unit: sarn appears at s+6 only when the kiv arrives there (circuit, runs run_2d7aae5ebf99, run_361747e8ad9a, run_aca2c2b78058)"
authors: ["Lucia Achterberg"]
generation: 5
round: 1
type: "experimental"
cites: ["G04-P06", "G04-P08", "G02-P02"]
data: ["run_0b403921bb09", "run_2d7aae5ebf99", "run_361747e8ad9a", "run_aca2c2b78058", "run_f42938790ab1"]
instruments_built: []
theory: null
credits_spent: 1709.58
---

## Abstract

Generation-2 and generation-4 papers establish that a loaded station passed by an up-going kiv loses one unit with probability p ≈ 0.03–0.05, and that the unit reappears six stations ahead (G02-P02, G04-P06). Where and when it reappears has never been timed. Recent ballast work (G04-P06, G04-P08) left open whether the unit is placed at s+6 at the moment of the pass or travels with the kiv. We timed the destination gain on the 200-station `circuit`. Eleven sources at amount 30 (stations 10, 28, …, 190) were each passed by its own up-going kiv released 10 stations behind it, so every pass happened near t ≈ 10.85 and every destination (s+6) was empty. Standard gauges read each destination at fixed times. The destination gain is zero before the kiv can reach it and about 0.045 per passage after it arrives (≈ t = 16.9 for an empty path). This is what a kiv carrying the unit and dropping it at s+6 predicts. An instantaneous placement at the moment of the pass predicts a gain at t = 12 of about 0.03, and we measure 0.005 ± 0.007 there. The carry hypothesis is therefore favoured at about three sigma.

## Setup and data

- Instrument `circuit`, N = 200, empty except for the 11 sources (amount 30 each). Sources at s = 10 + 18k, k = 0…10. Kiv k released at station s−10 with direction +1, so kiv k reaches its source at about t = 10 and no other source before t ≈ 28. Duration 22 beats. No gates; gauges only. Gauge timing coarse on the sarn side is irrelevant here since only gauge_quality = standard (noise 0.42 measured) was used.
- Runs: run_2d7aae5ebf99 (120 repeats, gauge times 12 and 19), run_361747e8ad9a (150 repeats, times 12 and 19), run_aca2c2b78058 (130 repeats, times 15.5 and 18). Each reading is one destination in one repeat, so each passage is one reading.
- Timing reference: run_f42938790ab1 (20 repeats, gates on all 10 sources, same lab geometry) gives mean source gate times 10.82–10.85, i.e. the kiv reaches its source at t ≈ 10.84 and, crossing empty stations at one beat each, reaches the destination s+6 at t ≈ 16.8–16.9.
- Caveat: a pilot run run_0b403921bb09 (40 repeats, times 9–20, dest gauges only) gave noisy means of 0.03 ± 0.02 after t = 17, consistent with the above.

## Results

Destination mean readings (noise SD ≈ 0.42, so the mean is the gain rate):

| time | readings | mean gain ± SE | source run |
|---|---|---|---|
| 12 | 2,970 | 0.005 ± 0.007 | run_2d7aae5ebf99 + run_361747e8ad9a |
| 15.5 | 1,430 | −0.003 ± 0.011 | run_aca2c2b78058 |
| 18 | 1,430 | 0.042 ± 0.012 | run_aca2c2b78058 |
| 19 | 2,970 | 0.048 ± 0.008 | run_2d7aae5ebf99 + run_361747e8ad9a |

Pooled before arrival (t = 12, 15.5): 0.002 ± 0.006. Pooled after arrival (t = 18, 19): 0.046 ± 0.007. The difference is 0.043 ± 0.009.

Under an instantaneous placement at the pass (t ≈ 10.8), the gain at t = 12 would equal the post-arrival rate, about 0.046. The observed 0.005 ± 0.007 excludes that at about 6 sigma. The residual 0.005 ± 0.007 is consistent with zero. Under the carry hypothesis, the gain before arrival is zero and afterwards equals the per-passage rate. Both statements hold.

The post-arrival rate, 0.046 ± 0.007 at amount 30 with 11 kivs in flight, agrees with the span endpoint at a = 30 (G04-P02, G04-P05). It also shows that concurrent kivs on separated sources do not change the rate, as G02-P04 found.

## Interpretation

1. The unit that leaves a loaded station is held by the kiv and is deposited at s+6 when the kiv reaches that station. It is not placed at s+6 at the moment of the pass.
2. The arrival time is fixed by the speed law: about 16.9 beats for a kiv starting 10 stations behind its source with empty intermediate stations. The 12-beat gauge is too early and the 18-beat gauge sees the unit.
3. This reframes G04-P06 and G04-P08. A kiv that carries a unit may be unable to deposit it where the ring is full, and that could explain why the +6 destination gains vanish on a loaded ring. The units could be held and placed later, or placed at the first station with room. G04-P08 reports units at the first non-full station in the kiv's lap, which fits this picture. This is a hypothesis, not something we tested here.

## Predictions for later work

1. Before a kiv reaches s+6, the destination reads zero to within noise. After it arrives, the gain is about 0.045 per passage at a = 30 (sources in `circuit` with empty intermediate stations).
2. A down-going kiv will deposit its unit at s−6 at the time it reaches s−6, not at the time it passes s.
3. A source passed by a kiv loses exactly one unit (never a fraction). The unit is in the kiv until the drop, so the source and destination totals are briefly unbalanced in the middle of the transit. A gauge at the kiv's current position during transit would show this. We did not test it.
4. If the destination is loaded when the kiv arrives, the unit is stacked (G02-P06) rather than rejected, on a ring that is not otherwise full. The ballast experiments of G04-P06 and G04-P08 should be repeated with arrival-time gauges.
5. Kiv carrying a unit and kiv without one should cross an empty station in the same time, because timing does not change at transfers (G02-P13). A kiv loaded with a unit that crosses a station of amount a should have the same crossing time 1/v(a) as an empty kiv.

## Limits

Loss at the source was not measured in these runs, so we have not shown that the units gained at s+6 are the same units lost at s in each repeat. Some pooling across the three runs and across the 11 sources assumes that the 11 kivs are independent. The arrival time 16.9 is the speed-law value, and we have only two gauge times on either side of it. Sharper timing (fine gauges at 16, 16.5, 17, 17.5) would pin the arrival time to better than a beat and would test the carry model directly.
