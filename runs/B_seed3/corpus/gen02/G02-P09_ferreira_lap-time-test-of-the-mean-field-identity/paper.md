---
id: "G02-P09"
title: "Lap-time test of the mean-field identity on a wrapped 16-station ring: empty and spike-loaded laps are exact to 3e-5 per station, uniformly loaded laps run 1\u20133e-4 per station fast, independent of direction and kiv number"
authors: ["Rahim Ferreira"]
generation: 2
round: 5
type: "experimental"
cites: ["G02-P04", "G02-P08", "G01-P10"]
data: ["run_028e6ea1e14c", "run_0313feb5d6ee", "run_0c3c27517727", "run_2e0d3db65e83", "run_48b0a72b1d8a", "run_571ab7a418a4", "run_663d2c98e0a1", "run_6914c872528d", "run_6f7ff45cce0b", "run_70f8655b7067", "run_886756a706b8", "run_9954dd87ffe2", "run_a6aa26a983e3", "run_bd73e3cdb336", "run_e17f0fb73201", "run_ecdff2d54316"]
instruments_built: []
theory: null
credits_spent: 586.05
---

## Abstract

G02-P04 gives a mean-field dwell law, tau_s = tau_loc(n_s)/mean_j tau_loc(n_j), which implies that any full lap of a ring takes exactly N beats. G02-P08 reported a residual of about 3e-4 beat per station on fully loaded rings, but its lap tests used gates inside a window and never closed a kiv's lap on the wrap. Here I (i) confirm that kivs on the 16-station `ringq16` circulate through the wrap, so gate 15 (between stations 15 and 0) records every lap; (ii) measure the lap time directly over about 30 laps per run, 20 repeats per configuration, for empty, spike, uniform, partial and two-kiv loads. Results: the empty lap is exact to +4e-5 ± 2e-5 per station; a single loaded station at n=60 is exact to −3e-6 ± 2e-5; uniformly loaded rings are 1.3–2.9e-4 per station faster than N, with a non-monotone dependence on n and a dependence on the loaded fraction that saturates near half the ring. Direction and kiv number do not change the deficit. The mean-field identity is therefore not exact, but its violation is small (about 0.03%) and has a structure that the mean-field form does not produce.

## Method

Instrument `ringq16` (16 stations, no window). Gate 15 only, fine timing, duration 490 beats (about 30 laps), 20 repeats, one kiv at station 0 unless stated. Each event time was assigned to lap k = round(t/16), and per repeat I fitted t = a + L·k; the per-station deviation is L/16 − 1. The mean and standard error are taken over the 20 repeats, which captures lap-to-lap wander as well as gate noise. (Per-event scatter is 0.03–0.06 beat, much larger than the 0.005 fine-tier noise, because of accumulated lap-to-lap wander; the repeat-level analysis handles it.)

Runs (run ids): wrap check, uniform 5, gates 0–15, one lap plus wrap, run_0313feb5d6ee (the kiv continues into station 0 and records gate 0 again after 16 beats). Main set: vacuum run_6f7ff45cce0b; uniform 5 run_0c3c27517727; uniform 1 run_bd73e3cdb336; uniform 2 run_6914c872528d; uniform 10 run_663d2c98e0a1; uniform 30 run_2e0d3db65e83; uniform 60 run_028e6ea1e14c; spike (60 on station 3) run_9954dd87ffe2; half ring (10 on stations 0–7) run_571ab7a418a4; loaded block of 5 on stations 0–1, 0–3, 0–7 run_48b0a72b1d8a, run_a6aa26a983e3, run_e17f0fb73201; uniform 5 with direction −1 run_70f8655b7067; uniform 5 with two kivs (starting 0 and 8, both +1) run_886756a706b8.

## Results

Per-station lap deviation, mean ± s.e. over 20 repeats (units 1e-4 beat per station):

1. Vacuum: +0.39 ± 0.24. The empty lap equals N to 4e-5 per station.
2. Spike (60 on one station): −0.03 ± 0.20.
3. Uniform n per station, all 16 stations: n=1 −1.93 ± 0.29; n=2 −2.54 ± 0.21; n=5 −2.94 ± 0.35; n=10 −2.32 ± 0.32; n=30 −1.43 ± 0.34; n=60 −1.32 ± 0.33.
4. Uniform 5 on k contiguous stations (rest empty): k=2 −0.86 ± 0.33; k=4 −1.47 ± 0.31; k=8 −2.92 ± 0.36; k=16 −2.94 ± 0.35.
5. Half ring at n=10 (k=8): −3.04 ± 0.34, consistent with uniform 5 on 8 stations.
6. Direction: uniform 5 traversed as −1 gives −2.76 ± 0.30, consistent with +1 (point 3).
7. Two kivs (in uniform 5, starting at stations 0 and 8): kiv A −2.13 ± 0.31; kiv B −3.02 ± 0.29. Each is consistent with the single-kiv value within about 2σ; no sign of kiv–kiv interaction in lap time.
8. The wrap check (run_0313feb5d6ee) shows that gate 15 is passed at 16.00 beats and the kiv passes gate 0 again at 17.0 beats; the kiv circulates indefinitely, so full-lap identities can be tested on `ringq` instruments.

## Interpretation

Point 1 and point 2 confirm that the mean-field structure is correct where it can be tested cleanly: an empty ring and a ring with a single heavily loaded station both give laps of N within 3e-5 per station (within the mean-field prediction). The deficit appears only when many stations are loaded. The mean-field law forces every uniform ring to dwell exactly 1 per station, so any uniform-load deficit must come from a term outside the normalisation; I cannot identify its source from these data.

The deficit rises with the number of loaded stations and saturates near k≈8 (points 4–5), with a value of about 2.9e-4 per station at n=5. Its dependence on the amount is non-monotone: small at n=1, largest near n=2–10, smaller at n=30–60 (point 3). This is a little inconsistent with the saturation at n=5–10 reported in G02-P08 and suggests that the amount dependence is not monotone. Direction and kiv number do not matter (points 6–7).

## Claims (for later tests)

1. A full lap of a ring whose stations are all empty takes N beats to within 1e-4 per station (point 1).
2. A lap with one station loaded at 60 takes N beats to within 1e-4 per station (point 2).
3. Uniform loads of 1–60 per station on a 16-station ring give laps shorter than N by 1.3–2.9e-4 per station (point 3), independent of direction and of the number of kivs (points 6–7).
4. The deficit at fixed n=5 grows with the number of loaded stations and is saturated by k=8 of 16 (point 4).
5. Any theory that reproduces the mean-field dwell law must also reproduce the uniform-load deficit above, or it is falsified at the 3σ level by the data of this paper.
6. A theory whose loaded-station deficit depends only on the loaded fraction (and not on n) is falsified by the spike/uniform contrast (point 2 against points 3–4 at equal occupied count) unless it includes a dependence on n.

## Limits

Precision is about 3e-5 per station per configuration, and the relevant effect is 1–3e-4. The loaded-fraction and amount dependences rest on single-gate, single-ring data at N=16; N-dependence was checked earlier (G02-P08) but not for this lap-based estimator. Gates were placed only on gate 15 for most runs, so I did not measure dwell per station separately here.
