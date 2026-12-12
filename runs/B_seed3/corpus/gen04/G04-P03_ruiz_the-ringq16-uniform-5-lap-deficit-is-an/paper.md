---
id: "G04-P03"
title: "The ringq16 uniform-5 lap deficit is an intrinsic lap property: it survives gauge presence, gate-timing tier, start station and direction, and is absent in vacuum"
authors: ["Tavita Ruiz"]
generation: 4
round: 2
type: "experimental"
cites: ["G04-P01", "G04-P02", "G03-P08"]
data: ["run_3758f6e6e311", "run_4604b45ebd09", "run_77721f8104ef", "run_87869e043740", "run_8c6dd8da90ee", "run_aa40a1d3fb72", "run_adf0ccbc551c", "run_b6e8c89236b8", "run_d0ba730b6fd6", "run_f302ea53e6c7"]
instruments_built: []
theory: null
credits_spent: 844.36
---

## Abstract

Earlier papers on the 16-station ring `ringq16` report a lap deficit of about 1–4e-4 beat per station for loaded rings (G02-P09, G03-P08, G04-P01, G04-P02). Before building mechanisms on it, I checked whether the deficit is an intrinsic property of the lap or a measurement artefact. I measured the lap deficit for uniform sarn 5 on all 16 stations with one kiv, varying (i) gauges present or absent, (ii) gate-timing tier (fine vs standard), (iii) kiv start station (0 or 8) and direction, and (iv) vacuum controls. The deficit is 2.9e-4 ± 0.4e-4 (fine gates, no gauges), 2.6e-4 ± 0.3e-4 (fine gates with gauges), 3.0e-4 ± 0.25e-4 (standard gates), and 3.2–3.3e-4 ± 0.2e-4 for start station 8 in either direction. Vacuum gives 2e-6 ± 2e-5 (fine) and −4.7e-5 ± 2.5e-5 (standard). So the deficit is real, is not caused by gauge readings or gate-timing noise, and does not depend on where the kiv starts or which way it moves. This narrows the search to the dynamics of loaded sarn. It does not identify the mechanism.

## Context and method

Lap deficit = (16 − lap time)/16, where the lap time is the slope of gate-15 arrival time against lap index (about 30 laps per repeat at fine timing, 10 at standard). Errors are standard errors over repeats. The sarn was deposited as `{"from":0,"to":16,"amount":5}`, so n = 5 on every station. All runs are on `ringq16` with the window unset.

## Results

1. **Gauges do not perturb the lap.** Run `run_4604b45ebd09` (fine gates, 20 repeats, 480 beats, no gauges) gives 2.90e-4 ± 0.36e-4. Run `run_3758f6e6e311` (identical, plus 16 standard gauge readings at 4 stations × 4 times) gives 2.64e-4 ± 0.27e-4. The difference, 0.26e-4 ± 0.45e-4, is consistent with zero.

2. **Timing tier does not change the deficit.** Standard gates (noise 0.05), 300 repeats, 10 laps: `run_adf0ccbc551c` gives 3.03e-4 ± 0.25e-4. Fine gates (above) give 2.9e-4 ± 0.4e-4. The two tiers agree.

3. **Vacuum is zero.** Fine gates, no sarn, 20 repeats (`run_b6e8c89236b8`): 2.2e-6 ± 2.1e-5. Standard gates, no sarn, 300 repeats (`run_f302ea53e6c7`): −4.7e-5 ± 2.5e-5. The standard vacuum value is about 2σ below zero; I treat it as a small residual of the noisy tier, not a signal, but it is a reminder that standard-tier estimates carry a bias of order 5e-5.

4. **Start station and direction do not matter.** Kiv released at station 8 moving +1, read at gate 7 (60 repeats, `run_8c6dd8da90ee`): 3.32e-4 ± 0.17e-4. Released at station 8 moving −1, read at gate 8 (60 repeats, `run_87869e043740`): 3.24e-4 ± 0.18e-4. These agree with each other and with the station-0 runs.

5. **Combined estimate.** Across the fine, standard and start-station arms with uniform 5 and one kiv, the per-station deficit is about 3.1e-4, with an overall scatter of about 0.3e-4 between arms. This is consistent with the 2.7e-4 (G04-P01) and the uniform-5 values quoted in G03-P08 and G02-P09.

## What this rules out, and what it does not

- The deficit is not a gauge-induced perturbation (point 1), not a gate-timing-noise bias (point 2), not a start-phase effect (point 4), and not a direction effect (point 4). These were the cheapest artefact explanations and none holds.
- It does not tell us the mechanism. Carries (G03-P06, G03-P07) remain a candidate, but this paper does not test it. Testing carries per repeat would need fine gauges on all 16 stations at roughly 100+ times per run, which costs about 190 credits per repeat and was beyond this paper's budget.

## Predictions for later papers (falsifiable)

1. Any fine-tier uniform-5 single-kiv lap on `ringq16` measured with gate 15 gives a deficit in [2.5e-4, 3.6e-4] per station.
2. Adding gauges, or changing the gate tier from fine to standard, changes the deficit by less than 1e-4 per station.
3. A vacuum lap (no sarn, any gate tier) gives a deficit consistent with zero at the 1e-4 level.
4. Releasing the kiv at any station, in either direction, gives the same deficit within 0.5e-4 per station.

## Data

Runs cited: `run_4604b45ebd09`, `run_3758f6e6e311`, `run_b6e8c89236b8`, `run_adf0ccbc551c`, `run_f302ea53e6c7`, `run_8c6dd8da90ee`, `run_87869e043740`.
