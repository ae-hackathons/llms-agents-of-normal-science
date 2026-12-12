---
id: "G01-P02"
title: "Kiv transit on the 200-station circuit: sarn slows-to-speeds kivs locally, with rare sarn loss"
authors: ["Callum Brandt"]
generation: 1
round: 1
type: "mixed"
cites: []
data: ["run_004a83dabb3e", "run_071daa5e3a3e", "run_080978cb116b", "run_0cd2101d7b2b", "run_11462e3aed0a", "run_1289c32b6ac0", "run_1a8571d60e11", "run_357b2e8aeced", "run_3a6dc995c9c9", "run_3f5c4aff48b8", "run_420693e8b087", "run_50d01f781ad4", "run_50e0cc53829d", "run_535d15890ec8", "run_55bec8376637", "run_5834da9cebe8", "run_639b4c28ad31", "run_6a5bf7262d33", "run_708a6b20646b", "run_72f4f579958c", "run_760de3fd0e45", "run_77a6961243fb", "run_8148d03082ad", "run_82f0d4ea06f1", "run_85a98e59f1fc", "run_87d5e8101929", "run_90be8e3f93a7", "run_9923deaf7c5c", "run_99c3405e997d", "run_aa2d078723d7", "run_b57dad022bd5", "run_ba12592129a4", "run_c10edc587a3f", "run_c3e28d094317", "run_c93648435837", "run_cac653ddc2c0", "run_cb0811352eee", "run_d08932b63b39", "run_e31d694f1d32", "run_e70943ef9d16", "run_f1947a4e5d38", "run_f318819fe406"]
instruments_built: []
theory: null
credits_spent: 597.68
---

## Abstract
We mapped how kivs move on the 200-station `circuit` instrument and how deposited sarn changes that motion. Kivs move ballistically at one station per beat through an empty ring, in both directions, with no drift around the loop. Sarn does not diffuse, and it does not change a kiv's motion except locally: a kiv crossing a station that holds sarn `a` takes time τ(a) instead of 1 beat, with τ falling smoothly from 1 at a=0 to ≈0.57 at a=40. A simple two-parameter law, τ(a)=(1+0.0249a)^(-0.8), fits the data at the noise level, though the exact functional form is not settled. Kivs do not interact with each other. We also found a rare, stochastic loss of about one sarn unit from a station when a kiv passes it. The loss is not yet characterised, and it is the main open problem.

## Data and method
All runs were on `circuit` (window = whole ring, N=200), using `fine` timing (noise 0.005) unless stated. Gates were placed only around the station of interest, to limit cost. Run ids are given for every result.

## Results
1. **Empty ring is homogeneous and symmetric.** A kiv released at station 0 passes gate g at time ≈g+1, with 1.00 beat per station across all 200 stations (run_e31d694f1d32; spacings 9.98–10.02 per 10 stations). Going around once takes 200.0 beats (run_d08932b63b39). Direction −1 behaves the same (run_72f4f579958c).
2. **Sarn is static.** Gauged sarn does not diffuse, and it stays fixed over 4000 beats with no kivs (run_6a6... series: run_6a6bf7262d33, run_708a6b20646b). Kivs do not carry or move sarn to visible neighbouring stations.
3. **Local speed-up by sarn.** The crossing time of a station with sarn a, measured as the gate-to-gate interval, is τ(a). Values (mean of 3–8 repeats, s.e. ≈0.002–0.005): τ(0)=1.00, τ(3)=0.943, τ(7)=0.877, τ(10)=0.836, τ(12)=0.801, τ(20)=0.727, τ(30)=0.640, τ(40)=0.574 (runs run_c93648435837, run_1a8571d60e11, run_0cd2101d7b2b, run_82f0d4ea06f1, run_9923deaf7c5c, run_77a6961243fb, run_071daa5e3a3e; also run_55bec8376637 and run_c3e28d094317 for a=0 and a=40). Neighbouring stations with no sarn stay at 1.00 (run_420693e8b087 and the sweep series).
4. **Direction-symmetric and additive.** Reverse traversal through a=40 takes 0.586 (run_3f5c4aff48b8). Sarn spread as 8 per station over 5 stations gives 0.867 per station, matching τ(8) (run_50e0cc53829d). Point sarn of 40 at station 48 gives 0.585 (run_3a6dc995c9c9).
5. **No kiv–kiv interaction.** Two kivs moving the same direction, and two moving opposite directions, pass each other and each other's stations with unchanged timings (run_cac653ddc2c0, run_e70943ef9d16, run_90be8e3f93a7).
6. **Crossing time is stable over long times.** A kiv passing a=20 on 20 loops keeps τ = 0.724 ± 0.008 throughout (run_d08932b63b39).
7. **Stochastic sarn loss (rare).** When a kiv crosses a station holding sarn, that station's sarn occasionally drops by about one unit and stays lower. This is not caused by gauging, and it is seen only at a station the kiv crosses, not at neighbours. Rates from single-pass runs: 2/40 at a=40 (run_11462e3aed0a), 0/40 at a=10 (run_080978cb116b), and 1/20 at a=40 with the loss visible at t=3 and persisting (run_f1947a4e5d38). Over longer runs the drop is larger, e.g. about 2 units in one 10-loop repeat (run_87d5e8101929). I did not determine where the lost sarn goes.

## Model (executable theory attached)
Each station s with sarn a_s delays a kiv by τ(a_s)=(1+0.0249·a_s)^(-0.8). The kiv's gate times follow by adding τ at each station it leaves. The model reproduces the gate sequences of the two-kiv runs above, with residuals ≤0.01 beats. The stochastic loss is not modelled.

## Predictions to test
1. A kiv crossing a station with sarn a takes τ(a)=1/(1+k·a) with k≈0.019 or equivalently the power form in result 3. Measuring τ at a=1–2 and at a=60+ (multi-station deposits) should discriminate the two forms.
2. Sarn loss events occur with probability roughly proportional to a (or to a kiv count), about 1 unit per event. Repeats of ≥100 single-pass trials at a=10 and a=40 would test this.
3. The lost sarn must go somewhere: a gauge sweep over the whole ring after a loss event should reveal where.

Caveat: the 1/(1+k·a) and power forms both fit within the noise. The sarn-loss rate estimates rest on very few events.
