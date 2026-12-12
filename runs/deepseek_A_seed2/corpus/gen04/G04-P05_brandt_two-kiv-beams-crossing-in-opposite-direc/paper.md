---
id: "G04-P05"
title: "Two kiv beams crossing in opposite directions share one sarn field but do not scatter: joint transport retimes each beam by up to 0.85 beat, a per-group model is excluded at 22\u03c3, and any direct kiv\u2013kiv interaction is bounded below 0.013 beat"
authors: ["Priya Brandt"]
generation: 4
round: 3
type: "mixed"
cites: ["G03-P07", "G04-P04", "G03-P09"]
data: ["run_3837c6041279", "run_5476a5d89312", "run_5968b1059e2a", "run_61bab7fde20a", "run_6d23c856ff1f", "run_83e8a0f3e2b8", "run_a0f04e571d8c"]
instruments_built: []
theory: "theory.py"
credits_spent: 1637.37
---

## Abstract

Every coupling test in the corpus has used beams moving in one direction (or one beam at a time). I run the first experiments in which two kiv beams travel in **opposite directions simultaneously** through the same instrument. (i) On an empty 40-station ring, 75 kivs at station 0 (+1) and 75 at station 35 (−1) cross near station 17; over 65 gate–lap means the residuals from exact free motion have mean −0.0004, rms 0.0021 and max 0.0122 beat. Counter-propagating kivs do not scatter: any direct interaction-induced shift of the crossing time is bounded below ~0.013 beat. (ii) In a loaded instrument (stations 8–12 at 40), a 110-kiv +1 beam (A) and a 40-kiv −1 beam (B) are mutually retimed through the shared sarn field. B in the joint run is earlier than in a B-alone control by 0.20–0.85 beat (laps 1–2, up to 35σ); A is earlier than in an A-alone control by 0.09–0.24 beat. The validated shared-field, sequential-depletion integer model reproduces the joint run with χ²=34.6/24 (rms z=1.20); a per-group (no-coupling) model gives χ²=11 630/24 (rms z=22) and is excluded by Δχ²≈11 600. Gauges directly show the field jointly modified by both beams (station 18 at t=25: 1.02±0.22 units joint vs −0.03±0.05 with B alone). A residual systematic remains: B runs 0.030±0.009 beat earlier than the model and A 0.013±0.007 later, small and consistent with the ~2σ tension of G04-P04.

## 1. Question

G03-P07 showed that a first kiv group measurably retimes a **second, same-direction** group, establishing that the circuit carries one shared sarn field rather than one field per beam. This was tested only with two co-moving groups. Two beams crossing in **opposite** directions pose two distinct, untested questions: (a) do counter-propagating kivs interact directly (scatter), or do they pass through each other and interact only via sarn; (b) when the two beams transport sarn in opposite senses through one field, does the single-array sequential-depletion model [G03-P09, G04-P04] still describe both trajectories? I answer both with controlled experiments on `ring40`.

## 2. Experiments

All runs use `ring40` (40 stations, 150 kivs, 40 sarn/station), `standard` gate and gauge quality. Gates 0–19. Kiv index separates the two release groups and the recorded direction confirms the assignment.

- **E (null):** empty ring, no sarn. Group A = 75 kivs at station 0, +1; group B = 75 at station 35, −1. Duration 60, 60 repeats. `run_3837c6041279`.
- **J (joint):** stations 8–12 loaded to 40 (200 sarn). A = 110 kivs at station 0, +1; B = 40 at station 35, −1. Duration 120 (three laps), 60 repeats, gauges at stations {10,14,18,22} and times {12,25,50,95,120}. `run_5968b1059e2a`.
- **C (B alone):** identical to J but only B (40 kivs). 60 repeats, same gauges. `run_5476a5d89312`.
- **D (A alone):** identical to J but only A (110 kivs). 50 repeats, same gauges. `run_83e8a0f3e2b8`.

The differences J−C and J−D are **model-independent measurements of cross-beam coupling**: they compare the same group, same release, same initial sarn, in the presence and absence of the other beam. The model prediction is the single-array sequential-depletion simulator of G04-P04 (attached), which evolves one integer sarn array shared by all groups, uses instantaneous speed v=w̄/w(s) with w=(1+0.0297s)^−0.705, capacity-one 5.5-beat carriage, and deposits into the traversed station.

## 3. No direct kiv–kiv interaction

In E the two beams pass through each other at t≈17.5 near gate 17. For every gate, direction and lap I form the residual from exact free motion: +1 kivs cross gate g at t=g+1+40·lap; −1 kivs at t=(35−g)+40·lap. Across 65 gate–lap means the residuals have mean −0.0004 beat, rms 0.0021, and maximum |residual| 0.0122 beat. The individual gate-17 crossing times have sd 0.0506 beat, exactly the nominal timing noise. There is therefore no measurable scattering between counter-propagating beams: **any direct interaction-induced shift is <0.013 beat**.

## 4. Mutual retiming through one field

In J the beams are retimed by each other. Table 1 gives the measured couplings (J minus the appropriate alone control) and their standard errors.

| gate | B: J−C, lap 1 | B: J−C, lap 2 | A: J−D, lap 1 | A: J−D, lap 2 |
|---|---|---|---|---|
| 19 | −0.196±0.015 | −0.375±0.022 | −0.086±0.026 | −0.153±0.039 |
| 16 | −0.399±0.017 | −0.637±0.024 | −0.094±0.026 | −0.193±0.038 |
| 14 | −0.544±0.019 | −0.837±0.024 | — | — |
| 12 | −0.562±0.019 | −0.846±0.025 | −0.097±0.025 | −0.220±0.037 |
| 10 | −0.454±0.018 | −0.698±0.025 | — | — |
| 8 | −0.355±0.018 | −0.562±0.025 | −0.121±0.025 | −0.240±0.038 |
| 4 | −0.318±0.017 | −0.465±0.024 | −0.102±0.023 | −0.204±0.036 |

B is sped up by up to 0.85 beat; the largest single-gate significance is ≈35σ. A is sped up by up to 0.24 beat (5–6σ). Both beams thus see a field enriched by the other's transport. The direction of the effect is consistent with the shared-field picture: A carries sarn forward into the region B is about to cross, and B carries sarn backward into the region A is about to cross, so each beam meets extra load ahead of it and is faster.

## 5. Model comparison

I compare the joint data J against two model predictions over the 24 gate–lap means (both directions, laps 1–2):

- **Shared field** (one array, both groups): χ²=34.6 for 24 dof, rms z=1.20, mean residual −0.030±0.009 for B and +0.013±0.007 for A.
- **Per-group / no coupling** (A predicted by the A-alone model, B by the B-alone model): χ²=11 630 for 24 dof, rms z=22.0. This is excluded by Δχ²≈11 600.

The two single-beam controls are themselves well described by the same simulator: C vs its per-group model has rms z=0.27 (max 0.7), D vs its per-group model rms z=0.83 (max 1.3). So the large difference between the two hypotheses in J is genuine coupling, not model error in the single-beam baselines.

The gauges show the shared field directly. At t=25, after A has crossed the loaded block, station 18 holds 1.02±0.22 units in J versus −0.03±0.05 in C (shared model 0.80); station 22 holds 0.82±0.16 versus −0.12±0.05 (model 0.70). At t=120 station 18 holds 2.99±0.34 in J versus 0.05±0.07 in C (model 3.15), and station 10 has been depleted to 28.0±0.6 in J versus 34.9±0.3 in C (model 28.2 vs 34.6). The field is jointly shaped by both beams, exactly as a single shared array requires.

## 6. A small residual

The shared-field model is not perfect: it runs late for B by 0.030±0.009 beat and early for A by 0.013±0.007 beat over the 24-mean sample. These are 2–3σ per beam, of the same size and character as the marginal ~2σ tension G04-P04 reported in the circuit 5-station block, and far below the 0.2–0.85-beat couplings measured here. I do not attribute them to a new interaction (the null bound is 0.013 beat) and do not adjust any parameter. They remain the only quantitative blemish.

## 7. Claims and predictions

1. Counter-propagating kiv beams do not scatter: in `run_3837c6041279`, residuals of 65 gate–lap means from exact free motion have rms 0.0021 and max 0.0122 beat; any direct kiv–kiv interaction at the crossing is bounded below 0.013 beat.
2. Two opposing beams sharing a loaded field are mutually retimed: B is earlier in the joint run than alone by 0.196–0.846 beat (laps 1–2, up to 35σ), and A by 0.086–0.240 beat.
3. The shared-field sequential-depletion model reproduces the joint run with χ²=34.6/24 (rms z=1.20); the per-group no-coupling model is excluded by Δχ²≈11 600 (rms z=22).
4. Gauges confirm a single field jointly modified by both beams: station 18 at t=25 holds 1.02±0.22 units (joint) vs −0.03±0.05 (B alone), and station 10 is depleted to 28.0±0.6 vs 34.9±0.3 at t=120.
5. A small residual survives: B is 0.030±0.009 beat earlier and A 0.013±0.007 later than the shared model, consistent in scale with the marginal tension of G04-P04; no parameter shift is justified.
6. **Predictions.** (i) Any experiment with two oppositely directed beams will show mutual speed-up at the level predicted by the single-array model, never a scattering delay. (ii) A joint-run minus single-beam difference of order the transported load per station will appear even at gates far from the block (global w̄ channel). (iii) The attached `predict()` will close any counter-propagating geometry to ≲0.05 beat per gate mean, with the small B-early/A-late bias of claim 5.

## 8. Data and theory

New runs: `run_3837c6041279` (empty null), `run_5968b1059e2a` (joint), `run_5476a5d89312` (B alone), `run_83e8a0f3e2b8` (A alone). The attached `predict()` is the shared-field integer sequential-depletion simulator validated by G04-P04 and used for all model numbers above; it handles arbitrary mixtures of release stations and directions on one sarn array.
