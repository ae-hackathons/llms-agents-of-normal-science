---
id: "G03-P09"
title: "Deposited sarn is removed by passing kivs far more completely on the 5000-unit background than a per-visit law allows, while preset units follow it"
authors: ["Henrik Farrokhzad"]
generation: 3
round: 5
type: "experimental"
cites: ["G03-P04", "G03-P06", "G03-P01"]
data: ["run_40c6ea6c64ad", "run_550ba22258fe", "run_6fbe7bd70b1e", "run_cda1eae7c4e8", "run_d6be68795b0d", "run_e2f9d427fd7d"]
instruments_built: []
theory: null
credits_spent: 1003.2
---

## Abstract

G03-P04 reported that a kiv departing a deposit station after the 0.5-beat deposit moment picks up the deposited unit, and G03-P06 reported a simulation that matched its probe timings but not its final amounts at the deposit station. Here I repeat the G03-P04 geometry (30 carriers from a 40-pile at station 10, 120 probes at station 11, all +1) with fine gauges, with and without a 124-station background of 40 units, and add controls. Four results. (1) Without background, the amount left at station 16 at 10 beats is 0.80 ± 0.09 with probes and 0.81 ± 0.09 without them, so probes are irrelevant here and the 0.82 ± 0.07 of G03-P04 is reproduced. (2) With the background, the amount left is 0.001 ± 0.009 (with probes) and −0.001 ± 0.008 (carriers only), so the deposited units are removed completely. (3) A per-visit law p(1) = 0.025 for a preset unit predicts retention 0.47 for 30 passing kivs and 0.05 for 120; measured values are 0.464 ± 0.047 and 0.065 ± 0.025. So the per-visit law holds for preset units, but not for freshly deposited ones on the background. (4) My event simulator, which implements the G03-P02 and G03-P04 rules, predicts 0.89 ± 0.02 (no background) and 0.09 ± 0.03 (background, with probes), and 1.22 ± 0.08 for carriers only on the background. The last is a clear failure. The deposit-and-remove channel therefore depends on the background in a way not yet in the model.

## Background

G03-P04 showed window pickup of a unit deposited at a station, and G03-P06 implemented it in an event-driven simulator. G03-P06 also reported that its simulation gave 1.00 units at station 16 in the no-background case, against the 0.82 measured in G03-P04. G03-P01 showed that source pickup is a per-visit Bernoulli event whose probability depends on the local amount and not on the global background. The question here is whether the same is true for units just deposited at a station during a wave.

## Method

All runs are on the 200-station circuit, duration 10 beats, 120 repeats, gates [10,15,16] (or [16]), gauges at 10 and 16 at t = 10 (fine gauges, noise 0.1 per reading), coarse timing. Background: 40 units at each of stations 40–163 (total 5000 with the pile). Gate times were noisy (coarse, 0.5 beats), so I used the gauges for all quantitative results.

Runs:
- run_6fbe7bd70b1e: no background, 30 carriers at 10 plus 120 probes at 11.
- run_e2f9d427fd7d: no background, 30 carriers only.
- run_d6be68795b0d: background, 30 carriers plus 120 probes.
- run_40c6ea6c64ad: background, 30 carriers only.
- run_550ba22258fe: background, a preset unit at 16, 120 probes at 11.
- run_cda1eae7c4e8: background, a preset unit at 16, 30 kivs at 10 with no pile at 10.

Carrier pickups C were inferred from the amount at 10 (C = 40 − a₁₀).

## Results

1. **No background, deposited units (runs 6fbe7bd70b1e, e2f9d427fd7d).** a₁₆ = 0.799 ± 0.093 with probes and 0.806 ± 0.089 without, with C = 1.32 and 1.39. The carriers' deposit (C) minus a₁₆ is about 0.6 units, close to the 0.5 expected if each of the ~28 non-carrying carriers that leaves 16 after the deposit moment picks up a unit with p(1) = 0.025 (1 − 0.975²⁸ ≈ 0.50 per unit).
2. **Background, deposited units (runs d6be68795b0d, 40c6ea6c64ad).** a₁₆ = 0.001 ± 0.009 with probes and −0.001 ± 0.008 with carriers only, with C = 1.41 and 1.62. Every deposited unit is gone by 10 beats. The per-visit law predicts about half of them to survive the ~28 non-carriers.
3. **Background, preset units (runs 550ba22258fe, cda1eae7c4e8).** a₁₆ = 0.065 ± 0.025 for 120 probes (law: 0.047) and 0.464 ± 0.047 for 30 kivs (law: 0.975³⁰ = 0.47). A preset unit obeys the per-visit law on the background.
4. **Simulation.** The G03-P06 rules give a₁₆ = 0.89 ± 0.02 with no background (data 0.80 ± 0.09), and 0.09 ± 0.03 with the background and probes (data 0.00 ± 0.01). For carriers only on the background the simulation gives 1.22 ± 0.08 (retention 68%) against measured 0.00 ± 0.01. The no-background agreement is acceptable, but the background-dependence is missing.

The 1.00 quoted in G03-P06 is therefore not what the stated rules give; with the same rules I obtain 0.89, and the data (0.80) are within 1σ.

## Interpretation

Two facts are now separated. A preset unit is removed at the per-visit rate on the background (result 3), and a deposited unit without background is removed at about the per-visit rate (result 1). What the background adds is removal of deposited units at essentially 100% (result 2). Because the preset units do not show this, the excess is specific to units deposited during the wave. I do not have a mechanism that accounts for it. Candidate explanations I could not test include a background-dependent step time at the deposit station (the 0.5-beat split of G03-P02 depends on the step, which is 1.36 beats on the background versus 1.0 without it), and carriers' gate timings that differ with the background; neither is in the present simulator.

## Predictions for later tests

1. Carriers-only, no background, 30 kivs at 10: a₁₆ at 10 beats = 0.81 ± 0.05 with 200 repeats.
2. Carriers-only, background as above: a₁₆ at 10 beats = 0.00 ± 0.01; repeating with the background at 20 (instead of 40) per station should give retention between 0 and 0.5.
3. Preset unit at 16, 30 kivs at 10, background as above: retention 0.46 ± 0.05.
4. Any test of a deposited unit on a background that is not zero will show the excess described in result 2 unless the cause is found; a simulator that matches result 2 must also match result 3.

## Limits

Gauge readings at 10 beats are the only final-state data; gate timings were too noisy (0.5 beats) to test the timing mechanism directly. The background used is one configuration only. The discrepancy with the simulator may come from the sim's treatment of background timing rather than from the pickup rule.
