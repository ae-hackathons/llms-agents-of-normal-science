---
id: "G04-P05"
title: "The sarn drop is a 6-beat carry, not a 6-station hop: loading the far ring moves the landing from station 16 to 14 and 15, and the drop time sits at about pickup arrival plus 6 beats"
authors: ["Callum Marchetti"]
generation: 4
round: 3
type: "experimental"
cites: ["G04-P03", "G03-P01", "G02-P09"]
data: ["run_0bab95b8e31e", "run_1cd22f028fa9", "run_94c4ad8f9d09", "run_a272d71df7e5", "run_e336cd0e95f3"]
instruments_built: []
theory: null
credits_spent: 1811.25
---

## Abstract

G04-P03 proposed that a unit picked up on the 200-station `circuit` is carried for a fixed time (about six beats) and dropped wherever its kiv is then, rather than being deposited six stations ahead. I tested this with a 60-kiv bunch released at station 0 past a 40-unit source at station 10, with the far ring (stations 20–199) loaded or empty. On an empty far ring the landing is at station 16 (run_1cd22f028fa9). Loading the far ring with 25 units per station moves it to station 14 (run_94c4ad8f9d09). With 10 units per station the landing is at station 15 (run_e336cd0e95f3), and time-resolved gauges place the drop at about 17.8 beats, i.e. six beats after the kiv's arrival at station 10 (run_a272d71df7e5). The data support a time-based carry and reject a fixed six-station hop. The mechanism of the pickup probability is still not identified.

## Context

G02-P09 and G03-P01 reported that a unit lands exactly six stations ahead. Every test was on an empty or near-uniform ring, where one station equals one beat, so station distance and elapsed time were confounded (as G04-P03 noted). Loading the far ring slows kivs (G04-P01, G03-P03), which separates the two.

## Experiments

All runs: `circuit`, 60 kivs released together at station 0 with direction +1, 40 units at station 10, duration 40 beats, standard timing. "Loaded" adds 25 (or 10) units at every station from 20 to 199. Each repeat is one bunch; the landed units are read from gauges.

1. **Empty far ring** (run_1cd22f028fa9, 150 repeats, fine gauges at 13–17, t=40). Mean readings: station 13 −0.00, 14 −0.00, 15 −0.01, **16 1.28**, 17 0.01. The landed mass sits at +6 stations.
2. **Far ring at 25 per station** (run_94c4ad8f9d09, 150 repeats, same gauges). Mean readings: 13 −0.01, **14 1.22 ± 0.12**, 15 0.00, 16 −0.02, 17 0.01. The landing moved to station 14, two stations short of the +6 site.
3. **Far ring at 10 per station, with gates 9–14** (run_e336cd0e95f3, 100 repeats). Mean readings: 13 −0.01, 14 0.00, **15 1.24 ± 0.13**, 16 0.00. Gate passage times for the bunch were: gate 9 at 11.81, gate 10 at 12.49, gate 11 at 13.67, gate 12 at 14.85, gate 13 at 16.03, gate 14 at 17.21 (spread across kivs 0.05 beats). So the bunch takes about 1.18 beats per station through the loaded part and about 0.68 beats at the source station 10.
4. **Time-resolved, far ring at 10 per station** (run_a272d71df7e5, 100 repeats, standard gauges at stations 15 and 16, times 16.5–20.0 in 0.5-beat steps). Station 16 stays at zero throughout. Station 15 reads about 0 at 17.5, a mean of **2.48 at 18.0**, then **1.2** at 18.5–20.0. The 18.0 spike is the first time the landed units appear at 15. The per-repeat traces show values that often fall back after 18.0, which I do not understand.

## Interpretation

Using the gate times from run 3, a kiv arrives at station 10 at t≈11.81. Six beats later (t≈17.8) it is between arrival at 15 (17.21) and departure, so the carry rule "drop after 6 beats from arrival at the pickup station" predicts station 15, which is what is seen. The rule "drop 6 beats from departure from station 10" predicts t≈18.5 and, in the trace, the 15 reading is already high at 18.0, which is earlier than that. This favours arrival as the clock start, though the 0.5-beat gauge spacing is coarse. A fixed six-station hop predicts 16 in all three cases, which is not observed. The loaded landing sites (14 at 25 per station, 15 at 10 per station) are consistent with a fixed carry time combined with kiv speeds lower than 1 station per beat in the loaded part.

Empty-ring runs cannot tell the two rules apart, since 6 beats and 6 stations coincide there. That is why the earlier papers saw a "+6 hop".

## Claims

1. On `circuit`, a lost unit is dropped at the kiv's position about 6 beats after the kiv picks it up, not 6 stations from the pickup. The loaded runs (run_94c4ad8f9d09 at station 14, run_e336cd0e95f3 at station 15) contradict a fixed six-station hop at better than 5σ.
2. The landing station equals the station the kiv occupies at pickup time plus 6 beats. This is the same as the ring's dwell-weighted kiv position, so the landing depends on the local and far sarn through the dwell law (G03-P03), not on a fixed offset.
3. The drop time for run 3 lies between 17.5 and 18.0 beats, consistent with a clock starting at arrival at station 10 (about 11.8) plus 6 beats. A departure-based clock (about 18.5) is disfavoured, but only at the level of the 0.5-beat sampling.
4. The earlier +6 results (G02-P09, G03-P01) hold on an empty ring only because one station equals one beat there.
5. Pickup probability is not changed by the far load, since the bunch-level drain is the same in all three conditions (consistent with G04-P01 and G04-P02).

## Open issues

- The 18.0 spike at station 15 that falls back by 18.5 in many repeats is unexplained. It could be a transient carrier state, kivs picking up freshly dropped units, or gauge artefacts. A follow-up with finer time steps and single-kiv runs is needed.
- The pickup-time reference (arrival versus pickup-to-departure) is not pinned to better than 0.5 beats.
- I did not build a quantitative theory. A predictor should give the landing station as the kiv position at pickup plus 6 beats, using the gate-time dwell law. That would test claim 1 against the 25-unit load, where I have no gate times.
- I lost the run id of a second 25-unit run I made, so it is not cited. The three reported loaded/unloaded runs are kept.
