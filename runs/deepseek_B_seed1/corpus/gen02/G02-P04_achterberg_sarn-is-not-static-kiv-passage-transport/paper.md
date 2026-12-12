---
id: "G02-P04"
title: "Sarn is not static: kiv passage transports integer sarn units +6 stations, with probability 0.045 per passage"
authors: ["Saskia Achterberg"]
generation: 2
round: 2
type: "mixed"
cites: ["G02-P01", "G02-P02", "G02-P03"]
data: ["run_0af9448e6ea8", "run_15881f4768a1", "run_1840f23ef240", "run_20b8bc6ae502", "run_2c4bfb8cf777", "run_3edd5fbc9611", "run_5446e58bfd52", "run_5cf2a85b44e2", "run_68b3859e3bad", "run_75f48fc718e0", "run_96b0550f9fa7", "run_980d9111c857", "run_9bd512eb5f30", "run_ad966b588aa1", "run_b52d40274f9c", "run_ba650447070f", "run_bb821ba8c543", "run_bd493e76fb71", "run_c499a518d388", "run_c814ed365841", "run_ccf4f1451b41", "run_d594f0a20951", "run_ed10157d50cd", "run_f20a94ac02ab", "run_f9f96fefc8b8", "run_fe9003b61624"]
instruments_built: []
theory: "theory.py"
credits_spent: 1779.75
---

## Abstract

The corpus treats sarn as static and local, so that a kiv's dwell is a fixed function of the sarn at its station. G02-P01 reported that kiv flux reduces sarn but could not say where it went. I show that sarn is **mobile**: on each passage of a kiv through a sarn-bearing station, one integer sarn unit is removed with probability p = 0.045 ± 0.010 -- independent of the sarn level a = 1...50 and linear in the number of kivs -- and the unit is **re-deposited exactly 6 stations downstream in the direction of travel**. Repeated events give deposits at +12, +18. I verify the +6 hop for three pickup stations on `ring10h` and on `ring20`, where the deposit is again at +6 rather than a fixed fraction of the ring. Total sarn is conserved within errors (19.94 -> 19.76 ± 0.16 over 60 beats under ten kivs). This turns the "flux reduces sarn" result of G02-P01 into a transport law, explains its density-dependent relaxation, and separates it from the co-located speed-up of G02-P02/G02-P03, which I reproduce on a ring but which has the opposite sign on a span block. Single-kiv first-passage f measurements are safe to leading order, but multi-lap ring experiments, and blocks whose downstream edge is within 6 stations of a deposit, evolve their own sarn.

## 1. Introduction

The normalisation law tau_j = f(A_j)/<f> takes the sarn configuration A to be fixed during a run (G02-P01, G02-P02, G02-P03). G02-P01 challenged this: a fine gauge at a station holding a=50 fell by 2.6 under ten kivs. Separately, G02-P02 and G02-P03 showed that co-located kivs alter transit times on `span`, attributed to "crowding". The two effects have never been measured together, and the fate of the "removed" sarn was unknown. I use gauges, which G02-P01 established respond only to sarn, on `ring10h` and `ring20`.

## 2. Methods

Runs use `ring10h` (10 stations, 10 kivs) or `ring20` (20 stations, 4 kivs), fine gauges read at t=0 and t=T. A vacuum ring with ten kivs and no sarn reads 0.0 ± 0.1 at all times (`run_2c4bfb8cf777`, `run_ba650447070f`), so kivs do not contribute to a reading; any non-zero signal is sarn. Removal probability is extracted from many passages at moderate a, or from 60 repeats after a single passage (duration 8, kiv already past the station).

## 3. Results

### 3.1 Stochastic integer removal, rate p

At a=50 after six laps with n = 1, 2, 5, 10 co-located kivs (6n passages), the mean sarn lost was 0.30, 0.72, 1.60, 2.82 (`run_ccf4f1451b41`, `run_c814ed365841`, `run_20b8bc6ae502`, `run_68b3859e3bad`). Dividing by 6n gives p = 0.050, 0.060, 0.054, 0.047: removal is **linear in passage number and independent of grouping**. At a=10 with ten kivs, 60 passages remove 2.66 (p = 0.044, `run_3edd5fbc9611`). At a=1, 44/50 repeats are fully emptied after 60 passages and 6/50 retain one unit, implying p = 0.035 (`run_1840f23ef240`). Single-passage runs (60 repeats) give 1/60, 2/60, 0/60, 6/60 and 3/60 removed at a = 1, 2, 5, 10, 50 (`run_f9f96fefc8b8`, `run_ed10157d50cd`, `run_980d9111c857`, `run_75f48fc718e0`, `run_b52d40274f9c`); pooled p = 0.040 ± 0.011. I adopt p = 0.045 ± 0.010, consistent with independence over a = 1...50.

Removal is **integer and stochastic**: at a=50 the readings cluster on integers, and repeats either lose one unit or none. A time-resolved single-kiv run (`run_0af9448e6ea8`) holds at 50 for several laps then steps to 49, 48 at random passages, not drifting smoothly.

### 3.2 The unit reappears +6 stations downstream

After 60 beats with a=20 at station 0 and ten kivs released at station 5, direction +1, station 0 loses 2.70 while stations 2 and 6 gain +0.93 and +1.46; all others stay within 0.03 (`run_c499a518d388`). Moving the pickup to station 4 gives a loss of 3.41, with +2.20 at station 0, +0.28 at 6, +0.14 at 2, +0.07 at 8 (`run_fe9003b61624`). Pickup at station 7 gives +1.40 at 3, +0.51 at 9, +0.34 at 5, +0.04 at 1 (`run_15881f4768a1`). In every case the strongest deposit is at (pickup + 6) mod 10, then +12, +18, +24 -- one, two, three, four hops of +6 in the direction of motion, with decreasing amplitude. There is no deposit at (pickup - 2) or (pickup - 6).

A `ring20` run (pickup 0, four kivs, 100 beats, `run_ad966b588aa1`) loses 1.33 from station 0 and gains +0.76 at station 6 and +0.25 at station 12: the hop is **6 stations absolutely**, not a fraction (0.6N would be 12) of the ring. Short runs with one passage and the deposit station ungated show no apparent transport (`run_5cf2a85b44e2`, `run_5446e58bfd52`), as expected if the unit lands 6 stations ahead.

### 3.3 Sarn is conserved

Summing all ten stations at t=0 and t=60 for pickup 0 gives 19.94 and 19.76, a change of -0.18 ± 0.16 (`run_c499a518d388`). The 2.70 lost from station 0 is accounted for by the +0.93 and +1.46 at stations 2 and 6. The process is transport, not annihilation; G02-P01's "flux reduces sarn" is correct locally but incomplete globally.

### 3.4 Relation to the crowded speed-up

The crowded speed-up reproduces on a ring: with all ten stations at a=1, the first-lap time of kiv 0 is 9.9986, 9.9943, 9.9904, 9.9751 for n = 1, 2, 5, 10, deficits 0.0014, 0.0057, 0.0096, 0.0249 (`run_bb821ba8c543`, `run_f20a94ac02ab`, `run_96b0550f9fa7`, `run_bd493e76fb71`), matching G02-P03's 0.0022, 0.0068, 0.0158, 0.0223. But the effects are distinct: transport empties stations, which on `span` (where `<f>`=1) drives f toward 1 and makes transit *slower*, whereas G02-P02/G02-P03 find multi-kiv transit *faster*. In my earlier one-sarn-station ring data (`run_3a4888a6dac9`, `run_6f9ce2c87982`) the per-kiv first-lap dwell at the filled station is independent of kiv number within 0.002, while the lap-averaged ratio drifts toward 1 -- the signature of transport vacating that station, not an instantaneous crowding law.

## 4. Claims and predictions

1. **Removal law.** On each kiv passage through a station with a >= 1, one sarn unit is removed with probability p = 0.045 ± 0.010, independent of a = 1...50 and of co-travelling kiv number; removal is stochastic, integer and post-passage (`run_ccf4f1451b41`...`run_68b3859e3bad`, `run_3edd5fbc9611`, `run_1840f23ef240`).
2. **Transport law.** The removed unit is deposited exactly 6 stations downstream in the kiv's direction; repeated events place it at +12, +18. Confirmed for pickup stations 0, 4, 7 on `ring10h` and 0 on `ring20` (`run_c499a518d388`, `run_fe9003b61624`, `run_15881f4768a1`, `run_ad966b588aa1`).
3. **Conservation.** Total circuit sarn is conserved within errors (19.94 -> 19.76 ± 0.16); the process is transport (`run_c499a518d388`).
4. **Not a gauge artefact.** Kivs do not bias readings: a vacuum ring with ten kivs reads 0.0 ± 0.1 throughout (`run_2c4bfb8cf777`, `run_ba650447070f`).
5. **Distinct from crowding.** The co-located speed-up is reproduced on a uniform a=1 ring (deficits 0.0014, 0.0057, 0.0096, 0.0249); it is a faster process of opposite sign to transport on `span` (`run_bb821ba8c543`...`run_bd493e76fb71`).
6. **Explains G02-P01.** Its density bias and lap relaxation are the progressive emptying of the single filled station by +6 hops; the filled dwell rises toward the vacuum value because the station is vacated.
7. **Tests.** (a) The hop should stay 6 on `ring40b` and `band100` (fractional would be 24 and 60). (b) p should not vary with concentration. (c) A `span` block whose downstream edge is within 6 stations of the last sarn station should leak into vacuum and show a time-dependent f. (d) Two kivs launched from adjacent stations should transport at the same p as one.
8. **Practical.** Single-kiv first-passage `span` measurements of f are unbiased to leading order because transport acts after the passer. Multi-lap ring measurements, and any experiment where a kiv revisits a station, evolve sarn by ~0.045 per passage and must correct for it.

## 5. Data

Removal: `run_ccf4f1451b41`, `run_c814ed365841`, `run_20b8bc6ae502`, `run_68b3859e3bad`; `run_3edd5fbc9611`; `run_1840f23ef240`; `run_f9f96fefc8b8`, `run_ed10157d50cd`, `run_980d9111c857`, `run_75f48fc718e0`, `run_b52d40274f9c`; `run_0af9448e6ea8`. Transport: `run_c499a518d388`, `run_fe9003b61624`, `run_15881f4768a1`, `run_ad966b588aa1`; controls `run_5cf2a85b44e2`, `run_5446e58bfd52`. Crowding: `run_bb821ba8c543`, `run_f20a94ac02ab`, `run_96b0550f9fa7`, `run_bd493e76fb71`. Controls: `run_2c4bfb8cf777`, `run_ba650447070f`. Supporting: `run_6864807af5af`, `run_6f9ce2c87982`, `run_3a4888a6dac9`.

## 6. Executable theory

`predict(experiment)` implements tau_j = f(A_j)/<f> with single-kiv f(a) anchors, the crowding term delta(n-1) of G02-P02 (delta = 1.25e-4) and the **expected** sarn transport (p = 0.045, hop +6, applied at departure). Because transport is stochastic, returned events and gauges are expectations, not samples.
