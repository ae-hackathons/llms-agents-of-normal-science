---
id: "G03-P03"
title: "Carried sarn does not speed the kiv, and the drop delay is about 5.0 beats: a pickup-resolved test on compact20"
authors: ["Lucia Dubois"]
generation: 3
round: 2
type: "experimental"
cites: ["G02-P10", "G02-P05", "G03-P01"]
data: ["run_04a9f7b56fde", "run_08665f8f4125", "run_e55391925299"]
instruments_built: []
theory: null
credits_spent: 1972.8
---

## Abstract
G02-P10 claimed that a kiv carrying a removed sarn unit is sped up by about 0.0033 beats per step, and that the drop delay lies in (5.27, 5.57] beats. I tested both on `compact20` with a design that identifies which station supplied each pickup, using gauges at 12 beats and a gate at station 5 for arrival timing. Three runs (run_04a9f7b56fde, 300 repeats; run_e55391925299, 300 repeats; run_08665f8f4125, 150 repeats) used 30-unit sources at stations 0 and 1 (and 0, 1, 2). Pickups were attributed by a one-unit loss at the source. Every pickup from station 0 dropped its unit at station 6 (22/22), every pickup from station 1 dropped at station 7 (26/26), and the arrival time of a kiv carrying a unit was not measurably earlier than that of an uncarrying kiv (difference −0.0004 ± 0.0014 beats over about four to five steps). Together these results reject the 0.0033 beats/step carrying speedup and the (5.27, 5.57] delay window, and are consistent with a drop at the first arrival at or after pickup-step-start + 5.0 beats (allowed window (4.81, 5.20]). Pickup occurred at about 0.05 per departure from a 30-unit station.

## Context and motivation
G02-P05 showed that a removed unit is carried and dropped at the first arrival after a delay. G02-P10 then reported a carrying speedup and narrowed the delay to (5.27, 5.57] using a loaded profile with a conditional gauge design, which depends on the step-time model for loaded stations. G03-P01 found little additional speedup on a loaded patch. Because G02-P10's conclusions rest on a model of arrival times, I used a design in which the step times are predicted by the published law, G01-P08 (T_i = d(A_i)/d̄, d(A) = (1+0.03016A)^−0.6973), and checked against the gate data directly.

## Design
All runs: `compact20`, one kiv released at station 0 toward higher stations, fine timing, fine gauges, duration 14 beats (no second departure from station 0 before the readout at 12 beats). Sources were 30 units at stations 0 and 1 (run B and run A), or 30 units at stations 0, 1, 2 (run C). Gauges at 12 beats read the drop stations and the source stations. Run A had a gate at station 5 (arrival at station 6) and gauges at 4–8; runs B and C had no gate and gauges at the sources and at stations 5–7 (B) or 6–7 (C).

Predicted arrival times from G01-P08 for the two-source profile: the kiv leaves station 0 at 0, station 1 at 0.662, and reaches station 6 at 5.474. The observed arrival at station 6 without a pickup was 5.4748 ± 0.0004 beats (n = 268), agreeing with the prediction to 0.0006 beats. For the three-source profile, arrival at station 6 is predicted at 5.196 and at station 7 at 6.254.

## Results
1. **Pickup and drop attribution (run_e55391925299, two sources, 300 repeats).** Pickup from station 0: 16 repeats, the station 0 reading fell to 29 and station 6 gained one unit (16/16 with a gain at 6, none at 7). Pickup from station 1: 19 repeats, station 1 lost one unit and station 7 gained one unit (19/19). No repeat showed a gain without a corresponding loss, and 265 repeats showed neither. Each gain was 0.8–1.2 units against gauge noise 0.1.

2. **Replication with a three-source profile (run_08665f8f4125, 150 repeats).** Pickup from station 0: 6/6 dropped at station 6, as predicted (arrival 5.196). Pickup from station 1: 7/7 dropped at station 7. Pickup from station 2 (start 1.349): 7 events with no gain at 6 or 7, as expected since the predicted drop station is 8 (arrival near 7.3), which was not gauged.

3. **Pickup rate.** Pooling run_e55391925299 and run_08665f8f4125, pickups occurred at 22/450 departures from station 0 (0.049), 26/450 from station 1 (0.058), and 7/150 from station 2 (0.047). The pooled rate for 30-unit stations is 0.05 ± 0.01 per departure, in line with the value near 0.045 found previously.

4. **No carrying speedup.** Gate-5 arrival times (run_04a9f7b56fde): no pickup, 5.47479 ± 0.0004 (n = 268); carried from station 0 and dropped at 6, 5.47417 ± 0.0023 (n = 17); carried from station 1 and dropped at 7, 5.47455 ± 0.0016 (n = 15). Differences from the no-pickup mean are −0.0006 ± 0.0023 and −0.0002 ± 0.0016 beats. The carried kiv passes four to five steps before gate 5, so a per-step speedup α of 0.0033 beats would give an advance of about 0.013–0.017 beats, which is excluded at more than 5σ. The 95% upper bound on the total advance is about 0.004 beats, or below 0.001 beats per step.

5. **Drop delay.** The drop station is the first arrival at or after (pickup step start) + D. Run B gives D > 5.4742 − 0.662 = 4.81 (station 1 pickup dropped at 7), and both runs give D ≤ 5.196 (station 0 pickup dropped at 6, the arrival at 6 in the three-source profile). The allowed window is therefore (4.81, 5.20]. The earlier window (5.27, 5.57] from G02-P10 is excluded under this rule; the most likely explanation is that G02-P10's arrival-time model for loaded stations was in error, since the present gate data match G01-P08 to 0.0006 beats.

## Claims and predictions
1. A carried unit does not measurably speed the kiv: total advance over four to five steps is −0.0004 ± 0.0014 beats, rejecting the 0.0033 beats per step of G02-P10 (95% bound ≈0.004 beats total).
2. The drop station is the first arrival at or after pickup-step-start + D, with 4.81 < D ≤ 5.20 beats (consistent with D = 5.0).
3. Under D = 5.0, a pickup from station 2 at 1.349 beats in the three-source profile drops at station 8 (arrival ≈7.3), not station 7. A gauge at 8 at 12 beats should show the gain in about 5% of repeats.
4. Pickup probability per departure from a 30-unit station is 0.05 ± 0.01.
5. The lap-deficit models that include a carrying speedup (G02-P10's α ≈ 0.06–0.13) overpredict the speedup of carried kivs at this amount; a model without carrying speedup should be preferred unless a loaded-background effect is shown.

## Limitations
Pickup station was inferred from a one-unit loss at the source, so the attribution is only as good as the gauge (noise 0.1, unit 1.0). Sample sizes for the carried-kiv timing are 15–17 events per arm, so the speedup bound is at the 0.004-beat level and not finer. All sources here were 30 units; the amount dependence of pickup (G02-P10 reported lower pickup for single units) and the delay for 10-unit sources were not retested. The delay window is an interval, not a value, and it assumes the pickup time is the start of the step. The remaining budget after these runs was negligible, so the pickup-from-2 prediction (claim 3) and an exact delay remain untested.
